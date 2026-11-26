class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        tong = 0 

        for i in nums: 
            if nums.count(i) == 1:
                tong += i 

        return tong
    
"""
sum = 0 
for lấy số lần lượt trong nums 
Kiểm tra xem xuất hiện bao nhiêu lần
Rằng buộc điều kiện xuất hiện 1 lần - > đem đi cộng
Sau kiếm tra danh sách -> Trả về sum """

"""
Lần 1: x = 1 | 1 lần | nhận 1|
Lần 2: x = 2 | 2 lần | không nhận |
Lần 3 : x = 3 | 1 lần | nhận 3|
Lần 4: x = 2 | 2 lần | Không nhận |
-> Tổng = 4 = 3 + 1 """
