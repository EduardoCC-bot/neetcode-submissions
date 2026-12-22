class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ""
        for s in strs:
            encode += str(len(s)) + "#" + s
        return encode

    def decode(self, s: str) -> List[str]:
        l = ""
        res = []
        i = 0
        while i < len(s):
            while s[i] != "#":
                l += s[i]
                i += 1
            l = int(l)
            i += 1
            res.append(s[i:i + l])
            i += l
            l = ""
        return res