product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {product['product_id']} | "
                      f"Tên: {product['product_name']} | "
                      f"Giá: {product['price']} | "
                      f"Tồn kho: {product['quantity']} | "
                      f"Đã bán: {product['sold']} | "
                      f"Trạng thái: {status}")
                
    elif choice == "2":
        raw_id = input("Nhập mã sản phẩm khách muốn mua: ")
        clean_id = raw_id.strip().upper()
        
        target_product = None
        for product in product_list:
            if product["product_id"] == clean_id:
                target_product = product
                break
        
        if target_product is None:
            print("Không tìm thấy sản phẩm cần bán")
            continue
            
        raw_quantity = input("Nhập số lượng khách mua: ").strip()
        
        if not raw_quantity.isdigit():
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        buy_quantity = int(raw_quantity)
        if buy_quantity <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        if buy_quantity > target_product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue
            
        target_product["quantity"] -= buy_quantity
        target_product["sold"] += buy_quantity
        total_payment = buy_quantity * target_product["price"]
        print(f"Bán hàng thành công! Số tiền khách cần thanh toán: {total_payment}")
        
    elif choice == "3":
        raw_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        clean_id = raw_id.strip().upper()
        
        target_product = None
        for product in product_list:
            if product["product_id"] == clean_id:
                target_product = product
                break
                
        if target_product is None:
            print("Không tìm thấy sản phẩm cần Nhập kho")
            continue
            
        raw_quantity = input("Nhập số lượng nhập thêm: ").strip()
        
        if not raw_quantity.isdigit():
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        import_quantity = int(raw_quantity)
        if import_quantity <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        target_product["quantity"] += import_quantity
        print("Nhập thêm hàng vào kho thành công!")
        
    elif choice == "4":
        total_revenue = 0
        total_sold_units = 0
        max_sold_value = -1
        best_seller_name = ""
        report_details = []
        
        for index, product in enumerate(product_list, start=1):
            product_revenue = product["price"] * product["sold"]
            total_revenue += product_revenue
            total_sold_units += product["sold"]
            
            detail_line = f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {product_revenue}"
            report_details.append(detail_line)
            
            if product["sold"] > max_sold_value:
                max_sold_value = product["sold"]
                best_seller_name = product["product_name"]
                
        if total_sold_units == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for line in report_details:
                print(line)
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller_name}")
            
    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')