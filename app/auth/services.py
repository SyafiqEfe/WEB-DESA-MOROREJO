from typing import Optional

from werkzeug.security import check_password_hash

from app.models.user import User
from app.extensions import db


class AuthService:
    @staticmethod
    def authenticate(username: str, password: str) -> Optional[User]:
        user = User.query.filter_by(username=username, active=True).first()

        if user and check_password_hash(user.password_hash, password):
            return user

        return None
