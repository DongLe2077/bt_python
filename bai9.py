#Bài 9.1.	Hàm có Giá trị Trả về
n = input("Nhập một số : ")
def kiem_tra_so_nguyen_to(n):
    if n <= 1:  
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
if kiem_tra_so_nguyen_to(int(n)):
    print(n, "là số nguyên tố.")
else:
    print(n, "không phải là số nguyên tố.")
#Bài 9.2.	Phạm vi Biến và Tham số Mặc định
PI = 3.14159
def tinh_chu_vi(ban_kinh, pi=PI):
    return 2 * pi * ban_kinh    
print("Chu vi hình tròn bán kính 5 là:", tinh_chu_vi(5))
#Bài 9.3. Docstring 

    