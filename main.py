"""Entry point for the Flask login system.

Run with ``python main.py``. Set ``FLASK_DEBUG=1`` to enable debug mode for
local development; it is off by default.
"""
import os

from website import create_app

app = create_app()


def _debug_enabled():
    """Return True only when FLASK_DEBUG is set to a truthy value."""
    return os.environ.get('FLASK_DEBUG', '').strip().lower() in ('1', 'true', 'yes', 'on')


if __name__ == '__main__':
    app.run(debug=_debug_enabled())
