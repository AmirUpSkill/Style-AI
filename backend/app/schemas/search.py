from pydantic import BaseModel , HttpUrl 

# --- Request Schemas --- 
class SearchRequest(BaseModel):
    """
        Represents the body of a search request from the user  .
    """
    query: str 
# --- Response Schemas --- 
class ProductItem(BaseModel):
    """
        Represents a single product item in the search results .
    """
    title: str 
    url: HttpUrl 
    description: str 
    imageUrl: HttpUrl 
    source: str 
# --- Search Response --- 
class SearchResponse(BaseModel):
    """
        Represents the successful response need it 
    """
    success: bool = True 
    items: list[ProductItem]