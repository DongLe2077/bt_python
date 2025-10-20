#Bài 8.1: Lặp với range
for i in range(100 , 1, -1):
 if i % 2 == 1:
  print(i)
#Bài 8.2: Duyệt List  
danh_sach = ['Apple', 'Banana', 'Cherry', 'Date']
for index in range(len(danh_sach)):
    print(f"Chỉ mục: {index}, Giá trị: {danh_sach[index]}")
#Bài 8.3: Duyệt Dictionary
hoc_luc = {'A':'Giỏi','B':'Khá','C':'Trung bình','D':'Yếu'}
for duyet in hoc_luc:
    print(f"Mã: {duyet}, Học lực: {hoc_luc[duyet]}")