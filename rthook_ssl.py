"""Runtime hook: point Python's SSL at certifi's CA bundle."""
import os
import sys

if getattr(sys, 'frozen', False):
    try:
        import certifi
        os.environ.setdefault('SSL_CERT_FILE', certifi.where())
    except ImportError:
        pass
