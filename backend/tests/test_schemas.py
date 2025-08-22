import pytest
from pydantic import ValidationError, HttpUrl
from typing import List

from app.schemas.search import SearchRequest, ProductItem, SearchResponse


class TestSearchRequest:
    """
    Unit tests for the SearchRequest schema
    """

    def test_search_request_valid_data(self):
        """
        Test that SearchRequest accepts valid data
        """
        # Test with valid query string
        request_data = {"query": "black jacket from Zara"}
        search_request = SearchRequest(**request_data)
        
        assert search_request.query == "black jacket from Zara"
        assert isinstance(search_request.query, str)

    def test_search_request_empty_query(self):
        """
        Test that SearchRequest accepts empty query string
        """
        request_data = {"query": ""}
        search_request = SearchRequest(**request_data)
        
        assert search_request.query == ""

    def test_search_request_whitespace_query(self):
        """
        Test that SearchRequest handles whitespace in query
        """
        request_data = {"query": "   cargo pants   "}
        search_request = SearchRequest(**request_data)
        
        assert search_request.query == "   cargo pants   "

    def test_search_request_missing_query(self):
        """
        Test that SearchRequest raises ValidationError when query is missing
        """
        request_data = {}
        
        with pytest.raises(ValidationError) as exc_info:
            SearchRequest(**request_data)
        
        # Check that the error is about missing 'query' field
        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["loc"] == ("query",)
        assert errors[0]["type"] == "missing"

    def test_search_request_none_query(self):
        """
        Test that SearchRequest raises ValidationError when query is None
        """
        request_data = {"query": None}
        
        with pytest.raises(ValidationError) as exc_info:
            SearchRequest(**request_data)
        
        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["loc"] == ("query",)

    def test_search_request_non_string_query(self):
        """
        Test that SearchRequest raises ValidationError for non-string query
        """
        request_data = {"query": 123}
        
        with pytest.raises(ValidationError) as exc_info:
            SearchRequest(**request_data)
        
        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["loc"] == ("query",)
        assert errors[0]["type"] == "string_type"

    def test_search_request_serialization(self):
        """
        Test that SearchRequest can be serialized to dict and JSON
        """
        search_request = SearchRequest(query="white sneakers")
        
        # Test dict serialization
        as_dict = search_request.model_dump()
        expected_dict = {"query": "white sneakers"}
        assert as_dict == expected_dict
        
        # Test JSON serialization
        as_json = search_request.model_dump_json()
        assert '"query":"white sneakers"' in as_json

    def test_search_request_special_characters(self):
        """
        Test that SearchRequest handles special characters in query
        """
        special_query = "black jacket @#$%^&*()_+{}|:<>?[];',./`~"
        request_data = {"query": special_query}
        search_request = SearchRequest(**request_data)
        
        assert search_request.query == special_query


class TestProductItem:
    """
    Unit tests for the ProductItem schema
    """

    @pytest.fixture
    def valid_product_data(self):
        """
        Fixture providing valid product item data
        """
        return {
            "title": "Black Leather Jacket",
            "url": "https://www.example.com/product/123",
            "description": "A stylish black leather jacket perfect for any occasion.",
            "imageUrl": "https://www.example.com/images/jacket.jpg",
            "source": "example.com"
        }

    def test_product_item_valid_data(self, valid_product_data):
        """
        Test that ProductItem accepts valid data
        """
        product = ProductItem(**valid_product_data)
        
        assert product.title == "Black Leather Jacket"
        assert str(product.url) == "https://www.example.com/product/123"
        assert product.description == "A stylish black leather jacket perfect for any occasion."
        assert str(product.imageUrl) == "https://www.example.com/images/jacket.jpg"
        assert product.source == "example.com"

    def test_product_item_url_validation(self, valid_product_data):
        """
        Test that ProductItem validates URL format
        """
        # Test invalid URL
        invalid_data = valid_product_data.copy()
        invalid_data["url"] = "not-a-valid-url"
        
        with pytest.raises(ValidationError) as exc_info:
            ProductItem(**invalid_data)
        
        errors = exc_info.value.errors()
        assert any(error["loc"] == ("url",) for error in errors)

    def test_product_item_image_url_validation(self, valid_product_data):
        """
        Test that ProductItem validates imageUrl format
        """
        # Test invalid imageUrl
        invalid_data = valid_product_data.copy()
        invalid_data["imageUrl"] = "invalid-image-url"
        
        with pytest.raises(ValidationError) as exc_info:
            ProductItem(**invalid_data)
        
        errors = exc_info.value.errors()
        assert any(error["loc"] == ("imageUrl",) for error in errors)

    def test_product_item_missing_fields(self):
        """
        Test that ProductItem raises ValidationError for missing required fields
        """
        incomplete_data = {"title": "Test Product"}
        
        with pytest.raises(ValidationError) as exc_info:
            ProductItem(**incomplete_data)
        
        errors = exc_info.value.errors()
        required_fields = ["url", "description", "imageUrl", "source"]
        
        error_fields = [error["loc"][0] for error in errors if error["type"] == "missing"]
        for field in required_fields:
            assert field in error_fields

    def test_product_item_empty_strings(self, valid_product_data):
        """
        Test that ProductItem handles empty strings
        """
        data_with_empty_strings = valid_product_data.copy()
        data_with_empty_strings["title"] = ""
        data_with_empty_strings["description"] = ""
        data_with_empty_strings["source"] = ""
        
        product = ProductItem(**data_with_empty_strings)
        
        assert product.title == ""
        assert product.description == ""
        assert product.source == ""

    def test_product_item_different_url_schemes(self, valid_product_data):
        """
        Test that ProductItem accepts different valid URL schemes
        """
        # Only HTTP and HTTPS are valid schemes for HttpUrl in Pydantic
        schemes_to_test = ["http://", "https://"]
        
        for scheme in schemes_to_test:
            data = valid_product_data.copy()
            data["url"] = f"{scheme}example.com/product"
            data["imageUrl"] = f"{scheme}example.com/image.jpg"
            
            product = ProductItem(**data)
            assert str(product.url).startswith(scheme)
            assert str(product.imageUrl).startswith(scheme)

    def test_product_item_invalid_url_schemes(self, valid_product_data):
        """
        Test that ProductItem rejects invalid URL schemes
        """
        invalid_schemes = ["ftp://", "file://", "mailto:"]
        
        for scheme in invalid_schemes:
            data = valid_product_data.copy()
            data["url"] = f"{scheme}example.com/product"
            
            with pytest.raises(ValidationError) as exc_info:
                ProductItem(**data)
            
            errors = exc_info.value.errors()
            assert any("url_scheme" in error["type"] for error in errors)

    def test_product_item_serialization(self, valid_product_data):
        """
        Test that ProductItem can be serialized correctly
        """
        product = ProductItem(**valid_product_data)
        
        # Test dict serialization
        as_dict = product.model_dump()
        assert as_dict["title"] == valid_product_data["title"]
        # HttpUrl objects are serialized as strings in model_dump()
        assert str(as_dict["url"]) == valid_product_data["url"]
        assert as_dict["description"] == valid_product_data["description"]
        assert str(as_dict["imageUrl"]) == valid_product_data["imageUrl"]
        assert as_dict["source"] == valid_product_data["source"]
        
        # Test JSON serialization
        as_json = product.model_dump_json()
        assert valid_product_data["title"] in as_json
        assert valid_product_data["source"] in as_json
        assert valid_product_data["url"] in as_json
        assert valid_product_data["imageUrl"] in as_json


class TestSearchResponse:
    """
    Unit tests for the SearchResponse schema
    """

    @pytest.fixture
    def sample_products(self):
        """
        Fixture providing sample product items
        """
        return [
            {
                "title": "Black Jacket",
                "url": "https://shop1.com/jacket1",
                "description": "Stylish black jacket",
                "imageUrl": "https://shop1.com/images/jacket1.jpg",
                "source": "shop1.com"
            },
            {
                "title": "White Sneakers",
                "url": "https://shop2.com/sneakers1",
                "description": "Comfortable white sneakers",
                "imageUrl": "https://shop2.com/images/sneakers1.jpg",
                "source": "shop2.com"
            }
        ]

    def test_search_response_valid_data(self, sample_products):
        """
        Test that SearchResponse accepts valid data
        """
        response_data = {
            "success": True,
            "items": sample_products
        }
        
        response = SearchResponse(**response_data)
        
        assert response.success is True
        assert len(response.items) == 2
        assert isinstance(response.items[0], ProductItem)
        assert isinstance(response.items[1], ProductItem)
        assert response.items[0].title == "Black Jacket"
        assert response.items[1].title == "White Sneakers"

    def test_search_response_default_success(self, sample_products):
        """
        Test that SearchResponse has default success value of True
        """
        response_data = {"items": sample_products}
        
        response = SearchResponse(**response_data)
        
        assert response.success is True  # Should default to True

    def test_search_response_explicit_success_false(self, sample_products):
        """
        Test that SearchResponse can be set to success=False
        """
        response_data = {
            "success": False,
            "items": sample_products
        }
        
        response = SearchResponse(**response_data)
        
        assert response.success is False

    def test_search_response_empty_items(self):
        """
        Test that SearchResponse accepts empty items list
        """
        response_data = {
            "success": True,
            "items": []
        }
        
        response = SearchResponse(**response_data)
        
        assert response.success is True
        assert len(response.items) == 0
        assert response.items == []

    def test_search_response_missing_items(self):
        """
        Test that SearchResponse raises ValidationError when items is missing
        """
        response_data = {"success": True}
        
        with pytest.raises(ValidationError) as exc_info:
            SearchResponse(**response_data)
        
        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["loc"] == ("items",)
        assert errors[0]["type"] == "missing"

    def test_search_response_invalid_items(self):
        """
        Test that SearchResponse raises ValidationError for invalid items
        """
        response_data = {
            "success": True,
            "items": [
                {
                    "title": "Valid Product",
                    "url": "https://example.com/product",
                    "description": "Valid description",
                    "imageUrl": "https://example.com/image.jpg",
                    "source": "example.com"
                },
                {
                    "title": "Invalid Product",
                    "url": "not-a-url",  # Invalid URL
                    "description": "Invalid product",
                    "imageUrl": "also-not-a-url",  # Invalid URL
                    "source": "example.com"
                }
            ]
        }
        
        with pytest.raises(ValidationError) as exc_info:
            SearchResponse(**response_data)
        
        errors = exc_info.value.errors()
        # Should have validation errors for the invalid URLs in the second item
        assert len(errors) >= 2
        assert any("url" in str(error["loc"]) for error in errors)

    def test_search_response_serialization(self, sample_products):
        """
        Test that SearchResponse can be serialized correctly
        """
        response = SearchResponse(success=True, items=sample_products)
        
        # Test dict serialization
        as_dict = response.model_dump()
        assert as_dict["success"] is True
        assert len(as_dict["items"]) == 2
        assert as_dict["items"][0]["title"] == "Black Jacket"
        
        # Test JSON serialization
        as_json = response.model_dump_json()
        assert '"success":true' in as_json
        assert '"title":"Black Jacket"' in as_json

    def test_search_response_large_items_list(self):
        """
        Test that SearchResponse can handle a large number of items
        """
        large_items_list = []
        for i in range(100):
            large_items_list.append({
                "title": f"Product {i}",
                "url": f"https://shop.com/product{i}",
                "description": f"Description for product {i}",
                "imageUrl": f"https://shop.com/images/product{i}.jpg",
                "source": "shop.com"
            })
        
        response_data = {
            "success": True,
            "items": large_items_list
        }
        
        response = SearchResponse(**response_data)
        
        assert response.success is True
        assert len(response.items) == 100
        assert response.items[0].title == "Product 0"
        assert response.items[99].title == "Product 99"


class TestSchemasIntegration:
    """
    Integration tests for schemas working together
    """

    def test_complete_api_flow_schemas(self):
        """
        Test the complete flow of request -> response schemas
        """
        # Create a search request
        request = SearchRequest(query="black leather jacket")
        
        # Simulate processing and create response
        response_data = {
            "success": True,
            "items": [
                {
                    "title": "Premium Black Leather Jacket",
                    "url": "https://fashion.com/jacket123",
                    "description": "High-quality black leather jacket with modern styling",
                    "imageUrl": "https://fashion.com/images/jacket123.jpg",
                    "source": "fashion.com"
                }
            ]
        }
        
        response = SearchResponse(**response_data)
        
        # Verify the complete flow
        assert request.query == "black leather jacket"
        assert response.success is True
        assert len(response.items) == 1
        assert response.items[0].title == "Premium Black Leather Jacket"

    def test_schemas_json_round_trip(self):
        """
        Test that schemas can be serialized to JSON and back
        """
        # Create request
        original_request = SearchRequest(query="test query")
        request_json = original_request.model_dump_json()
        reconstructed_request = SearchRequest.model_validate_json(request_json)
        
        assert reconstructed_request.query == original_request.query
        
        # Create response
        original_response = SearchResponse(
            success=True,
            items=[
                ProductItem(
                    title="Test Product",
                    url="https://test.com/product",
                    description="Test description",
                    imageUrl="https://test.com/image.jpg",
                    source="test.com"
                )
            ]
        )
        
        response_json = original_response.model_dump_json()
        reconstructed_response = SearchResponse.model_validate_json(response_json)
        
        assert reconstructed_response.success == original_response.success
        assert len(reconstructed_response.items) == len(original_response.items)
        assert reconstructed_response.items[0].title == original_response.items[0].title
