# Proxy module to the real backend app
try:
    from backend.app.main import app  # type: ignore
except Exception as e:
    # Provide a helpful error if backend is not installed yet
    raise RuntimeError(
        "Failed to import backend.app.main. Ensure the backend virtualenv is created and dependencies are installed."
    ) from e
