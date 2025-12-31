from controllers.auth_controller import AuthController

class LoginUI:
    def __init__(self, auth: AuthController):
        self.auth = auth

    def run(self):
        print("="*48)
        print(" Point of Sale (POS) - Login ")
        print("="*48)
        for attempt in range(3):
            u = input("Username: ").strip()
            p = input("Password: ").strip()
            user = self.auth.login(u, p)
            if user:
                print(f"\nLogin successful. Welcome {user.username} ({user.role}).\n")
                return user
            print("Invalid credentials. Try again.\n")
        print("Too many attempts.")
        return None
