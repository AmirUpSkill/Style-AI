import pytest
import os
from unittest.mock import patch
from app.core.config import Settings, settings


class TestCoreConfiguration:
    """
    Unit tests for the core configuration layer.
    Tests environment variable loading and validation.
    """

    def test_settings_loads_from_env_file(self):
        """
        Test that settings correctly loads values from .env file
        """
        # Test that our global settings instance has loaded the values
        assert settings.PROJECT_NAME is not None
        assert settings.API_V1_STR is not None
        assert settings.FIRECRAWL_API_KEY is not None
        assert settings.DATABASE_URL is not None

    def test_project_name_default(self):
        """
        Test that PROJECT_NAME has the expected default or loaded value
        """
        assert "Style AI" in settings.PROJECT_NAME

    def test_api_version_string(self):
        """
        Test that API_V1_STR is properly formatted
        """
        assert settings.API_V1_STR.startswith("/api/v1") or settings.API_V1_STR.startswith("api/v1")

    def test_firecrawl_api_key_format(self):
        """
        Test that FIRECRAWL_API_KEY has the expected format
        """
        assert settings.FIRECRAWL_API_KEY.startswith("fc-")
        assert len(settings.FIRECRAWL_API_KEY) > 10  # Basic length check

    def test_database_url_format(self):
        """
        Test that DATABASE_URL has the expected PostgreSQL format
        """
        assert settings.DATABASE_URL.startswith("postgresql://")
        assert "neondb" in settings.DATABASE_URL  # Neon DB specific check

    @patch.dict(os.environ, {
        "PROJECT_NAME": "Test Project",
        "API_V1_STR": "/api/v2",
        "FIRECRAWL_API_KEY": "fc-test-key-12345",
        "DATABASE_URL": "postgresql://test:test@localhost:5432/testdb"
    })
    def test_settings_with_mock_environment(self):
        """
        Test that settings can be overridden with environment variables
        """
        # Create a new Settings instance to test environment override
        test_settings = Settings()
        
        assert test_settings.PROJECT_NAME == "Test Project"
        assert test_settings.API_V1_STR == "/api/v2"
        assert test_settings.FIRECRAWL_API_KEY == "fc-test-key-12345"
        assert test_settings.DATABASE_URL == "postgresql://test:test@localhost:5432/testdb"

    def test_settings_are_strings(self):
        """
        Test that all configuration values are properly typed as strings
        """
        assert isinstance(settings.PROJECT_NAME, str)
        assert isinstance(settings.API_V1_STR, str)
        assert isinstance(settings.FIRECRAWL_API_KEY, str)
        assert isinstance(settings.DATABASE_URL, str)

    def test_required_fields_not_empty(self):
        """
        Test that required fields are not empty strings
        """
        assert len(settings.PROJECT_NAME.strip()) > 0
        assert len(settings.API_V1_STR.strip()) > 0
        assert len(settings.FIRECRAWL_API_KEY.strip()) > 0
        assert len(settings.DATABASE_URL.strip()) > 0
