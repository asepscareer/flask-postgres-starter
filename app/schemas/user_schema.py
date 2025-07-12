from app.core.extensions import ma
from app.models.user_model import User

class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = User
        load_instance = True
        include_fk = True
        exclude = ("created_at",)

user_schema = UserSchema()
users_schema = UserSchema(many=True)