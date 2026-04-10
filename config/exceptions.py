from django.utils.encoding import force_str
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        return Response(
            {
                'status': 'error',
                'code': status.HTTP_500_INTERNAL_SERVER_ERROR,
                'message': 'Internal server error',
                'errors': force_str(exc),
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    data = response.data
    message = None
    errors = data

    if isinstance(data, dict):
        if 'detail' in data:
            message = force_str(data.get('detail'))
            errors = {k: v for k, v in data.items() if k != 'detail'}
            if not errors:
                errors = message

    if message is None:
        if response.status_code == status.HTTP_400_BAD_REQUEST:
            message = 'Invalid request data'
        elif response.status_code == status.HTTP_401_UNAUTHORIZED:
            message = 'Authentication credentials were not provided or are invalid'
        elif response.status_code == status.HTTP_403_FORBIDDEN:
            message = 'Permission denied'
        elif response.status_code == status.HTTP_404_NOT_FOUND:
            message = 'Resource not found'
        else:
            message = response.status_text

    response.data = {
        'status': 'error',
        'code': response.status_code,
        'message': message,
        'errors': errors,
    }
    return response
