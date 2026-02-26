"""Tests for the SQLAlchemy User and Note models."""

from website import db
from website.models import User, Note


def test_user_and_note_models(app):
    # Create a user and a note, then assert they are persisted
    with app.app_context():
        user = User(email='u@example.com', first_name='U', password='pw')
        db.session.add(user)
        db.session.commit()

        assert User.query.filter_by(email='u@example.com').first() is not None

        note = Note(data='hello', user_id=user.id)
        db.session.add(note)
        db.session.commit()

        saved = Note.query.filter_by(data='hello').first()
        assert saved is not None
        assert saved.user_id == user.id
