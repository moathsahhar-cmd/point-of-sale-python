"""
Point of Sale (POS) - Console App (No Framework)
Use cases: Login, Process Sale
"""

from ui.login_ui import LoginUI
from ui.sale_ui import SaleUI
from data.db import init_db, seed_data
from controllers.auth_controller import AuthController
from controllers.sale_controller import SaleController

def main():
    init_db()
    seed_data()

    auth = AuthController()
    login_ui = LoginUI(auth)

    user = login_ui.run()
    if not user:
        print("Goodbye.")
        return

    sale_controller = SaleController()
    sale_ui = SaleUI(sale_controller, user)
    sale_ui.run()

if __name__ == "__main__":
    main()
