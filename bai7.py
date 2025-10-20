# Bài 7.1:	Tính tổng Chữ số 
N = int(input("Nhâp vào một số nguyên dương: "))
tong = 0
while N > 0:
    so = N % 10
    tong += so
    N = N // 10
print("Tổng các chữ số là:", tong)
# Bài 7.2:	Đăng nhập Giới hạn 
mat_khau = 'Python123'
so_lan = 0
while so_lan < 3:
    nhap = input("Nhập mật khẩu: ")
    if nhap == mat_khau:
        print("Đăng nhập thành công!")
        break
    else:
        so_lan += 1
        print("Mật khẩu không đúng. Bạn còn", 3 - so_lan, "lần thử.")
#Bài 7.3.	In số Chẵn         
for i in range(1, 11):
    if i % 5 == 0:
        continue
    print(i)