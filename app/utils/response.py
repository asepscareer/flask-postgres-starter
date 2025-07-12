from flask import jsonify, Response

def success_response(data: dict = None, status_code: int = 200, message: str = 'Success') -> Response:
    response = {
        'status': 'success',
        'message': message,
        'data': data
    }
    return jsonify(response), status_code

def error_response(message: str, status_code: int = 400) -> Response:
    response = {
        'status': 'error',
        'message': message,
    }
    return jsonify(response), status_code