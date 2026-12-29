class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for w in strs:
            res.append(str(len(w)))
            res.append('#')
            for char in w:
                res.append(char)

        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        num = 0
        index = 0
        while index < len(s):
            if s[index].isdigit():
                num = num * 10 + int(s[index])
                index += 1
            elif s[index] == '#':
                res.append(s[index + 1 : index + 1 + num])
                index += num + 1
                num = 0
                continue


        return res
                
            
            