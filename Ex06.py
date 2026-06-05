'''

1. Muc dich (Purpose):
   - Xay dung he thong quan ly kho hang va tinh tien ban hang (POS).
   - Tu dong giam so luong san pham tren kho khi ban hang.
   - Tu dong tang so luong san pham khi nhap kho.
   - Tinh tong tien, giam gia va tra thoi cho khach hang.

2. Cau truc du lieu (Data Structure):
   - inventory: List chua cac dictionary san pham.
     * product_id: Ma san pham (str)
     * name: Ten san pham (str)
     * price: Don gia (float)
     * stock: So luong ton kho (int)
   - cart: List chua cac dictionary giua hang (dict).
     * product_id: Ma san pham
     * quantity: So luong da cho vao gio
     * total_price: Tong tien cua san pham trong gio

3. Cac ham chinh (Key Functions):
   - find_product_by_id(): Tim san pham theo ma trong kho.
   - add_to_cart(): Them san pham vao gio hang, kiem tra ton kho.
   - view_cart(): Hien thi gio hang hien tai.
   - process_checkout(): Xac nhan mua hang, giam kho, tinh tong tien.
   - add_stock(): Them hang vao kho.
   - validate_input(): Kiem tra nhap lieu (so nguyen, so duong).
   - main(): Menu chinh dieu khieu chuong trinh.

4. Xu ly loi (Error Handling):
   - Nhap sai dinh dang (khong phai so).
   - Nhap so luong am hoac 0.
   - San pham khong ton tai.
   - Hang het (stock = 0).
   - Gio hang trong khi thuc hien than toan.

5. Clean Code Principles:
   - Mo-duc (Modularity): Moi chuc nang mot ham rieng.
   - Separation of Concerns: Tach roi logic tinh tien, logic kho, va logic hien thi.
   - DRY (Don't Repeat Yourself): Dung chung ham tim san pham, ham validate.
'''

inventory = [
    {"product_id": "P001", "name": "Iphone 15", "price": 25000000, "stock": 10},
    {"product_id": "P002", "name": "Samsung S24", "price": 22000000, "stock": 5},
    {"product_id": "P003", "name": "Ong nghe Airpods", "price": 3500000, "stock": 20},
    {"product_id": "P004", "name": "May tinh Tien", "price": 15000000, "stock": 0} # Hang het
]

cart = []

def find_product_by_id(product_id):

    for product in inventory:
        if product["product_id"] == product_id:
            return product
    return None

def validate_positive_number(input_str, error_msg="Vui long nhap so duong hop le: "):

    try:
        val = int(input_str)
        if val > 0:
            return val
        else:
            print(error_msg)
            return None
    except ValueError:
        print("Nhap khong hop le, vui long nhap so nguyen.")
        return None

def add_to_cart():

    print("\n--- THEM SAN PHAM VAO GIO ---")
    pid = input("Nhap ma san pham: ").strip().upper()
    
    product = find_product_by_id(pid)
    if not product:
        print("Khong tim thay san pham voi ma: {}".format(pid))
        return

    if product["stock"] <= 0:
        print("San pham da het hang tren kho!")
        return

    # Nhap so luong
    while True:
        qty_input = input("Nhap so luong can mua: ").strip()
        qty = validate_positive_number(qty_input)
        if qty is not None:
            break
    
    # Kiem tra kho du khong
    if qty > product["stock"]:
        print("So luong khong du! Kho hien co: {}".format(product["stock"]))
        return

    # Kiem tra da co trong gio hang chua
    existing_item = None
    for item in cart:
        if item["product_id"] == pid:
            existing_item = item
            break
    
    if existing_item:
        # Tang so luong trong gio
        new_qty = existing_item["quantity"] + qty
        if new_qty > product["stock"]:
            print("So luong trong gio + so luong moi > so luong kho. Khong the them!")
            return
        existing_item["quantity"] = new_qty
        existing_item["total_price"] = new_qty * product["price"]
        print("Da tang so luong san pham trong gio.")
    else:
        # Them moi
        new_item = {
            "product_id": pid,
            "name": product["name"],
            "quantity": qty,
            "price": product["price"],
            "total_price": qty * product["price"]
        }
        cart.append(new_item)
        print("Da them {} san pham {} vao gio.".format(qty, product["name"]))

def view_cart():
    print("\n--- GIO HANG ---")
    if not cart:
        print("Gio hang dang trong.")
        return

    total_amount = 0
    print("{:<10} {:<20} {:>10} {:>15} {:>15}".format("Ma", "Ten", "SL", "Don Gia", "Thanh Tien"))
    print("-" * 70)
    
    for item in cart:
        print("{:<10} {:<20} {:>10} {:>15,} {:>15,}".format(
            item["product_id"], 
            item["name"], 
            item["quantity"], 
            item["price"], 
            item["total_price"]
        ))
        total_amount += item["total_price"]

    print("-" * 70)
    print("TONG TIEN: {:>56,} VND".format(total_amount))

def process_checkout():

    print("\n--- THANH TOAN ---")
    if not cart:
        print("Gio hang rong, khong the thanh toan.")
        return

    # Hien thi tong tien
    total_amount = sum(item["total_price"] for item in cart)
    print("Tong tien can thanh toan: {:,} VND".format(total_amount))
    
    confirm = input("Ban co chon nhan thong? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Da huy giao dich.")
        return

    # Giam kho va xoa gio
    for item in cart:
        pid = item["product_id"]
        qty = item["quantity"]
        
        # Tim san pham trong kho
        product = find_product_by_id(pid)
        if product:
            product["stock"] -= qty
            print("Da giam {} dong san pham {} khoi kho.".format(qty, product["name"]))

    # Xoa toan bo gio hang
    cart.clear()
    print("Da thanh toan thanh cong! Cam on ban.")

def add_stock():

    print("\n--- NHAP KHO ---")
    pid = input("Nhap ma san pham: ").strip().upper()
    
    product = find_product_by_id(pid)
    if not product:
        print("Khong tim thay san pham.")
        return

    while True:
        qty_input = input("Nhap so luong can them: ").strip()
        qty = validate_positive_number(qty_input)
        if qty is not None:
            break

    product["stock"] += qty
    print("Da tang {} don vi cho san pham {}. Tong con: {}".format(qty, product["name"], product["stock"]))

def view_inventory():
    print("\n--- DANH SACH KHO HANG ---")
    if not inventory:
        print("Kho dang trong.")
        return

    print("{:<10} {:<20} {:>10} {:>15}".format("Ma", "Ten", "Ton Kho", "Don Gia"))
    print("-" * 60)
    for p in inventory:
        print("{:<10} {:<20} {:>10} {:>15,}".format(
            p["product_id"], p["name"], p["stock"], p["price"]
        ))

def main():
    while True:
        print("\n===== HE THONG QUAN LY KHO & BAN HANG =====")
        print("1. Hien thi kho hang")
        print("2. Them san pham vao gio hang")
        print("3. Xem gio hang")
        print("4. Thanh toan va hoa don")
        print("5. Nhap kho (Quan ly)")
        print("6. Thoat chuong trinh")
        print("-------------------------------------------")
        
        choice = input("Chon chuc nang (1-6): ").strip()
        
        if choice == '1':
            view_inventory()
        elif choice == '2':
            add_to_cart()
        elif choice == '3':
            view_cart()
        elif choice == '4':
            process_checkout()
        elif choice == '5':
            add_stock()
        elif choice == '6':
            print("Cam on ban da su dung he thong. Tạm biệt!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap lai!")

if __name__ == "__main__":
    main()