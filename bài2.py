class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_sentences = 0
        for sentence in sentences:
            tu = sentence.count(" ") + 1
            if tu > max_sentences:
                max_sentences = tu
        return max_sentences

#Khởi tạo biến max_sentences
#Sentence lấy lần lượt trong sentences
#Kiếm tra lần lượt các câu
#Trả về biến 

""" Alice and bob love leetcode -> alice | and | bob | love| leetcode -> 5 tu"""
""" I think so too -> I | think | so | too -> 4 tu"""
""" This is great thanks very much ! -> This | is | great| thanks| very| much -> 6 tu """

