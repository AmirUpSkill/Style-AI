from typing import List
from urllib.parse import urlparse

from firecrawl import Firecrawl 
from pydantic import HttpUrl, ValidationError 

from app.schemas.search import ProductItem

class SearchServiceError(Exception):
    """Raised when the search service cannot fulfil the request."""
    pass

class FirecrawlService:
    """
    Service responsible for product search via the FireCrawl API.
    It is designed with dependency injection to stay testable.
    """

    def __init__(self, client: Firecrawl) -> None:
        self._client = client

    def search(self, query: str, limit: int = 10) -> List[ProductItem]:
        """
        Search for fashion products and return strongly-typed results.

        :param query: free-text search query
        :param limit: maximum number of results to return
        :return: list of validated ProductItem objects
        :raises SearchServiceError: if the upstream call or transformation fails
        """
        try:
            raw = self._client.search(
                query=query,
                limit=limit,
                sources=["web", "images"],
                scrape_options={"formats": ["markdown"]},
            )

            web_results = raw.get("data", {}).get("web", [])
            images = raw.get("data", {}).get("images", [])

            items: List[ProductItem] = []
            for page in web_results:
                # pick a matching image – simple MVP heuristic
                image_url_str = self._pick_image(page, images)

                items.append(
                    ProductItem(
                        title=page.get("title", "No title"),
                        url=page["url"],
                        description=page.get("description", ""),
                        imageUrl=HttpUrl(image_url_str),
                        source=urlparse(page["url"]).netloc,
                    )
                )
            return items

        except ValidationError as ve:
            # Pydantic validation failed – malformed upstream data
            raise SearchServiceError("Invalid data shape from FireCrawl") from ve
        except Exception as exc:
            # Anything else: network, auth, etc.
            raise SearchServiceError("Failed to fetch search results") from exc

    # ------------------------------------------------------------------ #
    # Internal helpers
    # ------------------------------------------------------------------ #
    @staticmethod
    def _pick_image(page: dict, images: list[dict]) -> str:
        """Return the first image whose source domain matches the page domain."""
        page_domain = urlparse(page["url"]).netloc
        for img in images:
            if urlparse(img.get("imageUrl", "")).netloc == page_domain:
                return img["imageUrl"]
        # fallback placeholder
        return "https://via.placeholder.com/400"