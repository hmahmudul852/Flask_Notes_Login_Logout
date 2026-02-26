"""Tests for the main note views (home page and delete-note endpoint)."""

import json
from website import db
from website.models import User, Note
from werkzeug.security import generate_password_hash


def test_add_and_delete_note_flow(client, app):
    # Create user and login
    with app.app_context():
        user = User(
            email='note@example.com',
            first_name='N',
            password=generate_password_hash('pw', method='pbkdf2:sha256'),
        )
        db.session.add(user)
        db.session.commit()
        uid = user.id

    # Login via endpoint
    rv = client.post('/login', data={'email': 'note@example.com', 'password': 'pw'}, follow_redirects=True)
    assert rv.status_code == 200

    # Add a note via home POST
    rv = client.post('/', data={'note': 'test note'}, follow_redirects=True)
    assert rv.status_code == 200

    with app.app_context():
        note = Note.query.filter_by(data='test note').first()
        assert note is not None
        assert note.user_id == uid
        nid = note.id

    # Delete the note via JSON POST
    rv = client.post('/delete-note', data=json.dumps({'noteId': nid}), content_type='application/json')
    assert rv.status_code in (200, 201)

    with app.app_context():
        assert Note.query.get(nid) is None
