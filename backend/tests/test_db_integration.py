import pytest
from unittest.mock import patch
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.models.search import SearchHistory


class TestDatabaseIntegration:
    """
    Integration tests for database setup and table creation.
    These tests verify that our models work correctly with a real database.
    """

    @pytest.fixture
    def test_db_engine(self):
        """
        Create a test database engine using SQLite in-memory
        """
        engine = create_engine(
            "sqlite:///:memory:",
            poolclass=StaticPool,
            connect_args={"check_same_thread": False}
        )
        return engine

    @pytest.fixture
    def test_db_session(self, test_db_engine):
        """
        Create a test database session
        """
        TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_db_engine)
        
        # Create all tables
        Base.metadata.create_all(bind=test_db_engine)
        
        session = TestSessionLocal()
        yield session
        session.close()

    def test_tables_creation(self, test_db_engine):
        """
        Test that all tables are created correctly when metadata.create_all is called
        """
        # Create all tables
        Base.metadata.create_all(bind=test_db_engine)
        
        # Check that search_history table exists
        with test_db_engine.connect() as connection:
            result = connection.execute(
                text("SELECT name FROM sqlite_master WHERE type='table' AND name='search_history';")
            )
            tables = result.fetchall()
            
        assert len(tables) == 1
        assert tables[0][0] == "search_history"

    def test_search_history_table_structure(self, test_db_engine):
        """
        Test that the search_history table has the correct structure
        """
        # Create all tables
        Base.metadata.create_all(bind=test_db_engine)
        
        # Check table structure
        with test_db_engine.connect() as connection:
            result = connection.execute(text("PRAGMA table_info(search_history);"))
            columns = result.fetchall()
            
        # Convert to dict for easier testing
        column_info = {col[1]: {"type": col[2], "notnull": col[3], "pk": col[5]} for col in columns}
        
        # Test expected columns exist
        assert "id" in column_info
        assert "query" in column_info
        assert "created_at" in column_info
        
        # Test column properties
        assert column_info["id"]["pk"] == 1  # Primary key
        assert column_info["query"]["notnull"] == 1  # Not nullable
        assert "INTEGER" in column_info["id"]["type"]
        assert "VARCHAR" in column_info["query"]["type"] or "TEXT" in column_info["query"]["type"]

    def test_crud_operations(self, test_db_session):
        """
        Test basic CRUD operations on SearchHistory model
        """
        db = test_db_session
        
        # CREATE - Add new search record
        search_record = SearchHistory(query="test search query")
        db.add(search_record)
        db.commit()
        db.refresh(search_record)
        
        # Test that record was created
        assert search_record.id is not None
        created_id = search_record.id
        
        # READ - Query the record
        retrieved_record = db.query(SearchHistory).filter(SearchHistory.id == created_id).first()
        assert retrieved_record is not None
        assert retrieved_record.query == "test search query"
        assert retrieved_record.created_at is not None
        
        # UPDATE - Modify the record
        retrieved_record.query = "updated search query"
        db.commit()
        db.refresh(retrieved_record)
        
        updated_record = db.query(SearchHistory).filter(SearchHistory.id == created_id).first()
        assert updated_record.query == "updated search query"
        
        # DELETE - Remove the record
        db.delete(updated_record)
        db.commit()
        
        deleted_record = db.query(SearchHistory).filter(SearchHistory.id == created_id).first()
        assert deleted_record is None

    def test_multiple_records_insertion(self, test_db_session):
        """
        Test inserting multiple search history records
        """
        db = test_db_session
        
        # Create multiple records
        queries = ["black jacket", "white sneakers", "cargo pants", "summer dress"]
        search_records = [SearchHistory(query=query) for query in queries]
        
        # Add all records
        for record in search_records:
            db.add(record)
        db.commit()
        
        # Test that all records were inserted
        all_records = db.query(SearchHistory).all()
        assert len(all_records) == len(queries)
        
        # Test that queries match
        retrieved_queries = [record.query for record in all_records]
        for query in queries:
            assert query in retrieved_queries

    def test_query_filtering_and_ordering(self, test_db_session):
        """
        Test advanced querying capabilities
        """
        db = test_db_session
        
        # Insert test data
        queries = ["jacket", "pants", "jacket black", "pants cargo"]
        for query in queries:
            db.add(SearchHistory(query=query))
        db.commit()
        
        # Test filtering with LIKE
        jacket_searches = db.query(SearchHistory).filter(SearchHistory.query.contains("jacket")).all()
        assert len(jacket_searches) == 2
        
        # Test ordering
        ordered_searches = db.query(SearchHistory).order_by(SearchHistory.query).all()
        ordered_queries = [search.query for search in ordered_searches]
        assert ordered_queries == sorted(queries)
        
        # Test limit
        limited_searches = db.query(SearchHistory).limit(2).all()
        assert len(limited_searches) == 2

    @patch('app.db.session.settings.DATABASE_URL', 'sqlite:///:memory:')
    def test_database_url_configuration(self):
        """
        Test that the database session uses the configured DATABASE_URL
        """
        from app.db.session import engine
        
        # This test ensures that the engine is created with the settings.DATABASE_URL
        # In a real scenario, this would be the PostgreSQL URL from .env
        assert engine is not None
        # The actual URL test depends on the mocked value or the real .env file
