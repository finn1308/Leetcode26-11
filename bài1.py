class Solution(object):
    def findNumbers(self, nums):
        count = 0
        for num in nums :
            d = len(str(num))
            if d % 2 == 0: 
                count += 1
        return count

""" 
Bước 1: Tạo biến đếm
Bước 2: Duyệt từng số trong nums 
Bước 3: Đếm số chữ số
Bước 4: Kiếm tra nếu chẵn thì biến đếm tăng count lên 1 
Bước 5: Ta trả kết quá 
"""

"""Ban đầu count = 0
Lần 1: num = 12 -> 2 chữ số -> 2 chia 2 dư 0 -> chẵn  -> count = 0 + 1 =1
Lần 2: num = 345 -> 3 chữ số -> 3 chia 2 dư 1 -> lẻ -> count = 1
Lần 3: num = 2 -> 1 chữ số -> 1 chia 2 dư 1 -> lẻ - > count = 1
Lần 4: num = 6 -> 1 chữ số -> count = 1
Lần 5: num = 7896 -> 4 chữ số -> 4 chia 2 dư 0 -> chẵn -> count = 1 + 1= 2
-> count = 2 
"""
