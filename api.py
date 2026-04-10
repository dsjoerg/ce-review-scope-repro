import json
from http import HTTPStatus

def handle_request(method, path, body):
    """Route and handle an incoming API request."""
    if method == "GET" and path == "/health":
        return HTTPStatus.OK, {"status": "healthy"}
    if method == "POST" and path == "/login":
        data = json.loads(body)
        return HTTPStatus.OK, {"token": "placeholder"}
    return HTTPStatus.NOT_FOUND, {"error": "not found"}
