class Solution:
    def encode(self, strs: List[str]) -> str:
        # 每个字符串编码为 "长度#内容"，例如 ["0"] -> "1#0"
        result = ""
        for item in strs:
            length = len(item)
            result += str(length) + "#" + item
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = s.index("#", i)          # 找到长度后面的 '#'
            length = int(s[i:j])
            result.append(s[j + 1:j + 1 + length])
            i = j + 1 + length
        return result