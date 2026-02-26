"""Tests for authentication routes: sign-up, login, and logout."""

from website import db
from website.models import User
from werkzeug.security import generate_password_hash


def test_signup_and_login(client, app):
    # Sign up a new user via the endpoint
    resp = client.post('/sign-up', data={
        'email': 'tester@example.com',
        'firstName': 'Test',
        'password1': 'password123',
        'password2': 'password123',
    }, follow_redirects=True)

    # Ensure user exists in DB
    with app.app_context():
        user = User.query.filter_by(email='tester@example.com').first()
        assert user is not None

    # Logout (should be allowed)
    resp = client.get('/logout', follow_redirects=True)
    assert resp.status_code in (200, 302)

    # Create another user directly for login test
    with app.app_context():
        u = User(
            email='login@example.com',
            first_name='L',
            password=generate_password_hash('pw', method='pbkdf2:sha256'),
        )
        db.session.add(u)
        db.session.commit()

    # Attempt login via endpoint
    resp = client.post('/login', data={'email': 'login@example.com', 'password': 'pw'}, follow_redirects=True)
    assert resp.status_code == 200
