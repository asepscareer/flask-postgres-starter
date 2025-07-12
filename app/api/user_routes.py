from flask import Blueprint, request
from marshmallow import ValidationError
from app.services.user_service import UserService
from app.schemas.user_schema import user_schema, users_schema
from app.utils.response import success_response, error_response

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/', methods=['GET'])
def get_users():
    """
    Get all users
    Ini adalah endpoint untuk mengambil semua data user.
    ---
    tags:
      - User
    responses:
      200:
        description: A list of users
        schema:
          type: array
          items:
            $ref: '#/definitions/User'
    """
    users = UserService.get_all_users()
    return success_response(data=users_schema.dump(users))

@user_bp.route('/', methods=['POST'])
def create_user():
    """
    Create a new user
    Endpoint untuk membuat user baru.
    ---
    tags:
      - User
    parameters:
      - in: header
        name: X-Request-ID
        type: string
        required: true
        description: Custom request ID for tracking.
      - in: body
        name: body
        required: true
        schema:
          id: User
          required:
            - username
            - email
          properties:
            username:
              type: string
              description: The user's username.
            email:
              type: string
              description: The user's email address.
    responses:
      201:
        description: User created successfully
      400:
        description: Invalid input
    """
    # Contoh membaca custom header
    request_id = request.headers.get('X-Request-ID')
    if not request_id:
        return error_response('X-Request-ID header is missing', 400)

    json_data = request.get_json()
    if not json_data:
        return error_response('No input data provided', 400)

    try:
        # Validasi input menggunakan Marshmallow
        data = user_schema.load(json_data)
        new_user = UserService.create_user(data)
        return success_response(data=user_schema.dump(new_user), status_code=201, message="User created successfully")
    except ValidationError as err:
        return error_response(err.messages, 400)
    except ValueError as err:
        return error_response(str(err), 400)

@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id: int):
    """
    Get a single user by ID
    ---
    tags:
      - User
    parameters:
      - in: path
        name: user_id
        type: integer
        required: true
    responses:
      200:
        description: User data
      404:
        description: User not found
    """
    user = UserService.get_user_by_id(user_id)
    if not user:
        return error_response('User not found', 404)
    return success_response(data=user_schema.dump(user))