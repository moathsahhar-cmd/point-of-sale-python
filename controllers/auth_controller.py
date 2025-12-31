from data.db import get_conn
from data.security import verify_password
from models.user import User

class AuthController:
    def login(self, username: str, password: str) -> User | None:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id, username, pw_hash, role FROM users WHERE username=?", (username,))
        row = cur.fetchone()
        conn.close()
        if not row:
            return None
        uid, uname, pw_hash, role = row
        if verify_password(password, pw_hash):
            return User(id=uid, username=uname, role=role)
        return None
