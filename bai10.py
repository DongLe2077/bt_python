danh_sach_san_pham = []

def them_san_pham():
    while True:
        ten = input("Nhập tên sản phẩm (hoặc 'thoát' để dừng): ")
        if ten.lower() == 'thoát':
            break
        gia = float(input(f"Nhập giá {ten}: "))
        danh_sach_san_pham.append({'ten': ten, 'gia': gia})
        print(f"Sản phẩm '{ten}' với giá {gia} đã được thêm.")

def tinh_tong():
    print("\n=== HÓA ĐƠN CHI TIẾT ===")
    tong = 0
    stt = 1
    for san_pham in danh_sach_san_pham:
        print(f"{stt}. {san_pham['ten']}: {san_pham['gia']:,.0f} VNĐ")
        tong += san_pham['gia']
        stt += 1
    print("=" * 30)
    print(f"Tổng tiền: {tong:,.0f} VNĐ")
    if tong > 500000:
        tong *= 0.9  
        print(f"Tổng tiền sau khi giảm giá 10%: {tong:,.0f} VNĐ")
    print("=" * 30)

them_san_pham()
tinh_tong()

