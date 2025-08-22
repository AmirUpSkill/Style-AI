import pytest
from datetime import datetime
from unittest.mock import patch, MagicMock
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.models.search import SearchHistory
from app.api.v1.deps import get_db


class TestDatabaseLayer:
    """
    Unit tests for the database layer including Base, session, and models.
    """

    def test_base_declarative_exists(self):
        """
        Test that the Base declarative class is properly created
        """
        assert Base is not None
        assert hasattr(Base, "metadata")
        assert hasattr(Base, "registry")

    def test_database_engine_creation(self):
        """
        Test that the database engine is properly created
        """
        assert engine is not None
        assert hasattr(engine, "url")
        # Test that engine uses the correct database URL format
        assert str(engine.url).startswith("postgresql://")

    def test_session_local_creation(self):
        """
        Test that SessionLocal is properly configured
        """
        assert SessionLocal is not None
        # Test that we can create a session instance
        session = SessionLocal()
        assert session is not None
        assert hasattr(session, "bind")
        assert session.bind == engine
        session.close()


class TestSearchHistoryModel:
    """
    Unit tests for the SearchHistory model
    """

    @pytest.fixture
    def in_memory_db(self):
        """
        Create an in-memory SQLite database for testing
        """
        test_engine = create_engine(
            "sqlite:///:memory:",
            poolclass=StaticPool,
            connect_args={"check_same_thread": False}
        )
        TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
        
        # Create all tables
        Base.metadata.create_all(bind=test_engine)
        
        return TestSessionLocal

    def test_search_history_table_name(self):
        """
        Test that SearchHistory has the correct table name
        """
        assert SearchHistory.__tablename__ == "search_history"

    def test_search_history_columns(self):
        """
        Test that SearchHistory has all required columns with correct properties
        """
        # Test that the model has the expected columns
        columns = SearchHistory.__table__.columns
        
        # Test id column
        assert "id" in columns
        assert columns["id"].primary_key
        assert columns["id"].index
        assert str(columns["id"].type) == "INTEGER"
        
        # Test query column
        assert "query" in columns
        assert columns["query"].index
        assert not columns["query"].nullable
        assert "VARCHAR" in str(columns["query"].type)
        
        # Test created_at column
        assert "created_at" in columns
        assert columns["created_at"].server_default is not None

    def test_search_history_inherits_from_base(self):
        """
        Test that SearchHistory properly inherits from Base
        """
        assert issubclass(SearchHistory, Base)

    def test_search_history_creation(self, in_memory_db):
        """
        Test creating and saving a SearchHistory record
        """
        db = in_memory_db()
        
        try:
            # Create a search history record
            search_record = SearchHistory(query="black jacket from Zara")
            
            # Add and commit to database
            db.add(search_record)
            db.commit()
            db.refresh(search_record)
            
            # Test that record was created successfully
            assert search_record.id is not None
            assert search_record.query == "black jacket from Zara"
            assert search_record.created_at is not None
            assert isinstance(search_record.created_at, datetime)
            
        finally:
            db.close()

    def test_search_history_query_retrieval(self, in_memory_db):
        """
        Test querying SearchHistory records
        """
        db = in_memory_db()
        
        try:
            # Create multiple search records
            search1 = SearchHistory(query="cargo pants")
            search2 = SearchHistory(query="white sneakers")
            
            db.add(search1)
            db.add(search2)
            db.commit()
            
            # Test querying records
            all_searches = db.query(SearchHistory).all()
            assert len(all_searches) == 2
            
            # Test querying by query text
            cargo_search = db.query(SearchHistory).filter(SearchHistory.query == "cargo pants").first()
            assert cargo_search is not None
            assert cargo_search.query == "cargo pants"
            
        finally:
            db.close()

    def test_search_history_query_indexing(self):
        """
        Test that query column has proper indexing
        """
        query_column = SearchHistory.__table__.columns["query"]
        assert query_column.index is True


class TestDatabaseDependencies:
    """
    Unit tests for database dependency functions
    """

    @patch('app.api.v1.deps.SessionLocal')
    def test_get_db_yields_session(self, mock_session_local):
        """
        Test that get_db properly yields a database session
        """
        # Mock the session
        mock_session = MagicMock()
        mock_session_local.return_value = mock_session
        
        # Call get_db and get the generator
        db_generator = get_db()
        
        # Get the yielded session
        db_session = next(db_generator)
        
        # Test that the correct session was yielded
        assert db_session == mock_session
        mock_session_local.assert_called_once()

    @patch('app.api.v1.deps.SessionLocal')
    def test_get_db_closes_session(self, mock_session_local):
        """
        Test that get_db properly closes the session after use
        """
        # Mock the session
        mock_session = MagicMock()
        mock_session_local.return_value = mock_session
        
        # Use get_db in a context that would trigger cleanup
        db_generator = get_db()
        next(db_generator)
        
        try:
            next(db_generator)  # This should trigger the finally block
        except StopIteration:
            pass  # Expected when generator is exhausted
            
        # Test that session.close() was called
        mock_session.close.assert_called_once()

    def test_get_db_return_type(self):
        """
        Test that get_db returns a Generator type
        """
        from typing import Generator
        db_gen = get_db()
        
        # Test that it's a generator
        assert hasattr(db_gen, '__next__')
        assert hasattr(db_gen, '__iter__')
        
        # Clean up
        try:
            next(db_gen)
        except:
            pass
        finally:
            try:
                next(db_gen)
            except StopIteration:
                pass
