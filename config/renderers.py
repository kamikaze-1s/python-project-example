from rest_framework.renderers import JSONRenderer


class CustomJSONRenderer(JSONRenderer):
    charset = 'utf-8'

    def render(self, data, accepted_media_type=None, renderer_context=None):
        response = renderer_context.get('response') if renderer_context else None

        if data is None:
            if response is not None and response.status_code == 204:
                return super().render(data, accepted_media_type, renderer_context)

        if isinstance(data, dict) and ('status' in data and ('data' in data or 'errors' in data)):
            return super().render(data, accepted_media_type, renderer_context)

        status_code = response.status_code if response is not None else 200

        if response is not None and 400 <= status_code < 600:
            message = None
            errors = data

            if isinstance(data, dict):
                message = data.get('detail')
                if message is not None:
                    errors = {k: v for k, v in data.items() if k != 'detail'}
                    if not errors:
                        errors = message

            if message is None:
                message = 'Request failed'

            payload = {
                'status': 'error',
                'code': status_code,
                'message': message,
                'errors': errors,
            }
            return super().render(payload, accepted_media_type, renderer_context)

        payload = {
            'status': 'success',
            'code': status_code,
            'message': 'Request succeeded',
            'data': data,
        }
        return super().render(payload, accepted_media_type, renderer_context)
