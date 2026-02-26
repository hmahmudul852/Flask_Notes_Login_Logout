"""Application entrypoint for the Flask notes app.

This module creates the Flask application via the factory and
starts the built-in development server when run directly.
"""

from website import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
