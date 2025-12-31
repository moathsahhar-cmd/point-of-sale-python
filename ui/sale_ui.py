from controllers.sale_controller import SaleController
from models.user import User

TAX_RATE = 0.0  # set to 0.16 if needed

class SaleUI:
    def __init__(self, controller: SaleController, user: User):
        self.controller = controller
        self.user = user
        self.cart: list[dict] = []

    def run(self):
        while True:
            print("="*48)
            print(" POS Main Menu ")
            print("="*48)
            print("1) Process Sale")
            if self.user.role == "manager":
                print("2) Manage Products")
                print("3) Exit")
            else:
                print("2) Exit")
            choice = input("Choose: ").strip()

            if choice == "1":
                self.process_sale()
            elif choice == "2" and self.user.role == "manager":
                self.manage_products()
            else:
                print("Goodbye.")
                return

    def process_sale(self):
        self.cart = []
        print("\n--- New Sale ---")
        while True:
            code = input("Scan product code (or 'done'): ").strip().upper()
            if code == "DONE":
                break
            prod = self.controller.get_product(code)
            if not prod:
                print("Product not found.\n")
                continue
            try:
                qty = int(input("Quantity: ").strip())
            except ValueError:
                print("Invalid quantity.\n")
                continue
            if qty <= 0:
                print("Quantity must be positive.\n")
                continue
            if prod.stock < qty:
                print(f"Not enough stock. Available: {prod.stock}\n")
                continue

            # update stock immediately (simple approach for demo)
            if not self.controller.update_stock(code, -qty):
                print("Could not update stock.\n")
                continue

            line_total = prod.price * qty
            self.cart.append({"code": code, "name": prod.name, "qty": qty, "unit_price": prod.price, "line_total": line_total})
            print(f"Added: {prod.name} x{qty} -> {line_total:.2f}\n")

        if not self.cart:
            print("Sale cancelled (no items).\n")
            return

        subtotal = sum(x["line_total"] for x in self.cart)
        tax = subtotal * TAX_RATE
        total = subtotal + tax

        print("\n--- Totals ---")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Tax:      {tax:.2f}")
        print(f"Total:    {total:.2f}")

        while True:
            try:
                paid = float(input("Paid amount: ").strip())
            except ValueError:
                print("Invalid amount.\n")
                continue
            if paid < total:
                print("Paid amount is not enough.\n")
                continue
            change = paid - total
            sale_id = self.controller.save_sale(self.user.username, self.cart, total, paid, change)
            self.print_receipt(sale_id, subtotal, tax, total, paid, change)
            print("Sale completed.\n")
            return

    def print_receipt(self, sale_id: int, subtotal: float, tax: float, total: float, paid: float, change: float):
        print("\n" + "="*48)
        print(f" RECEIPT - Sale #{sale_id}")
        print("="*48)
        for line in self.cart:
            print(f"{line['code']} {line['name']:<18} x{line['qty']:<3} {line['line_total']:.2f}")
        print("-"*48)
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Tax:      {tax:.2f}")
        print(f"TOTAL:    {total:.2f}")
        print(f"Paid:     {paid:.2f}")
        print(f"Change:   {change:.2f}")
        print("="*48 + "\n")

    def manage_products(self):
        print("\n--- Manage Products (Manager Only) ---")
        code = input("Product code: ").strip().upper()
        name = input("Product name: ").strip()
        try:
            price = float(input("Price: ").strip())
            stock = int(input("Stock: ").strip())
        except ValueError:
            print("Invalid input.\n")
            return
        self.controller.add_or_update_product(code, name, price, stock)
        print("Saved.\n")
