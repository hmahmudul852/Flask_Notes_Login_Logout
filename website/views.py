"""View routes for displaying, creating, and deleting notes."""

from flask import Blueprint, render_template, request, flash, jsonify
from flask_login import login_required, current_user
from .models import Note
from . import db
import json

views = Blueprint('views', __name__)


@views.route('/', methods=['GET', 'POST'])
@login_required
def home():
    """Render the home page and handle note creation submissions."""
    if request.method == 'POST':
        # Safely read the posted note (default to empty string)
        note = request.form.get('note', '')

        if not note or len(note) < 1:
            flash('Note is too short!', category='error')
        else:
            # Create and persist the note associated with current_user
            new_note = Note(data=note, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            flash('Note added!', category='success')

    return render_template("home.html", user=current_user)


@views.route('/delete-note', methods=['POST'])
@login_required
def delete_note():
    """Delete a note via POSTed JSON payload from the frontend.

    Expected JSON: {"noteId": <int>}.
    Only the owner of the note (current_user) may delete it.
    """
    if not request.data:
        return jsonify({'error': 'No data provided'}), 400

    try:
        payload = json.loads(request.data)
    except Exception:
        return jsonify({'error': 'Invalid JSON'}), 400

    note_id = payload.get('noteId')
    if note_id is None:
        return jsonify({'error': 'Missing noteId'}), 400

    note = Note.query.get(note_id)
    if note and note.user_id == current_user.id:
        db.session.delete(note)
        db.session.commit()

    return jsonify({})
