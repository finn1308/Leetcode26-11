class Solution:
    def reverseWords(self, s: str) -> str:
        tu = s.split()
        tu = tu[::-1]
        results = " ".join(tu)
        return results

""" Đầu vào là s
tách chuỗi s thành các từ riêng 
lưu các từ vào danh sách 
Ghép các từ thành một chuỗi mới 
Giữ lại 1 dâu cách
Trả về chuỗi kết quả """

""" "  hello world. " -> ["hello", "world"] -> ["world", "hello"]-> ghép từ -> world hello """
