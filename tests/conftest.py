"""Shared pytest fixtures for the Flask notes application tests."""

import pytest

from website import create_app, db


@pytest.fixture
def app():
    """Create a Flask app configured for testing with an in-memory DB."""
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'SECRET_KEY': 'test-secret',
    })

    # Create tables and yield the app for tests
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def runner(app):
    return app.test_cli_runner()
