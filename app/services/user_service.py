from app.models.user_model import User
from app.core.extensions import db

class UserService:
    @staticmethod
    def get_all_users():
        return User.query.all()

    @staticmethod
    def get_user_by_id(user_id: int):
        return User.query.get(user_id)

    @staticmethod
    def create_user(data: dict):
        # Contoh logika bisnis: cek apakah email sudah ada
        if User.query.filter_by(email=data['email']).first():
            raise ValueError(f"User with email {data['email']} already exists.")
        
        if User.query.filter_by(username=data['username']).first():
            raise ValueError(f"User with username {data['username']} already exists.")

        new_user = User(username=data['username'], email=data['email'])
        db.session.add(new_user)
        db.session.commit()
        return new_user