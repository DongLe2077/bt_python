# Bài 6.1:	Phân loại Tam giác 
a = float(input("Nhập độ dài a: "))
b = float(input("Nhập độ dài b: "))
c = float(input("Nhập độ dài c: "))

if a + b > c and b + c > a and a + c > b:
    print("Ba cạnh a, b, c là ba cạnh của một tam giác.")
    
    if a == b == c:
        print("Tam giác đều.")
    elif a == b or b == c or a == c:
        if (a**2 + b**2 == c**2) or (b**2 + c**2 == a**2) or (a**2 + c**2 == b**2):
            print("Tam giác vuông cân.")
        else:
            print("Tam giác cân.")
    elif (a**2 + b**2 == c**2) or (b**2 + c**2 == a**2) or (a**2 + c**2 == b**2):
        print("Tam giác vuông.")
    else:
        print("Tam giác thường.")
# Bài 6.2:	Năm nhuận        
nam = int(input("Nhập vào năm bất kỳ: "))
if nam % 4 == 0 and nam % 100 != 0 or nam % 400 == 0:
    print(nam, "là năm nhuận.")
else:
    print(nam, "không phải là năm nhuận.")      
# Bài 6.3: Xử lý Lựa chọn Menu       
chon = input("Nhập lựa chọn của bạn (A/E/D): ")
match chon:
    case 'A':
        print("Thêm mới")
    case 'E':
        print("Chỉnh sửa")
    case 'D':
        print("Xóa bỏ")
    case _:
        print("Lựa chọn không hợp lệ")