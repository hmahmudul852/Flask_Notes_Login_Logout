"""Database models for users and their notes."""

from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func


class Note(db.Model):
    """A single note belonging to a user."""
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.String(10000))
    date = db.Column(db.DateTime(timezone=True), default=func.now())
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self) -> str:
        return f"<Note id={self.id} user_id={self.user_id} len={len(self.data or '')}>"


class User(db.Model, UserMixin):
    """Application user with login credentials and related notes."""
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))
    first_name = db.Column(db.String(150))
    notes = db.relationship('Note')

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email}>"
