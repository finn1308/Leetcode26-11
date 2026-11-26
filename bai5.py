class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        num = len(nums)
        a = [0] * num
        dg = 0
        am = 1
        for x in nums:
            if x > 0:
                a[dg] = x
                dg += 2 
            else:
                a[am] = x 
                am += 2
        return a

"""Đọc danh sách từ trái phải 
tạo 1 ds khác có vị trí  = ds bđ 
ds 0,2,4,6 -> lq + 
ds 1,3,5,7,9 -> lq - 
bd dương từ 0
bd am tu 1
rằng buộc so > 0 -> duong
so < 0 -> âm
vi tri t/u + 2
kiem tra ds -> trả về """

"""vi du 1 
lần 1 3 số dương đưa vào vị trí 0 -> [3,_,_...]
lần 2 1 số dương đưa ra vị trí 2 -> [3,_,1,_ .... ]
lần 3 -2 số âm đưa ra vị trí 1 -> [3,-2,1,....]
...."""

