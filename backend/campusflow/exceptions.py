from rest_framework.views import exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        return response

    # Normalize error response shape
    detail = response.data
    normalized = {
        "error": {
            "status_code": response.status_code,
            "detail": detail,
        }
    }
    response.data = normalized
    return response
