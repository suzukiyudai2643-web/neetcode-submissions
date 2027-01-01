class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for w in strs:
            encoded += str(len(w)) + "#" + w
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = i
            l = ""
            while s[j] != "#":
                l += s[j]
                j += 1
            le = int(l)
            decoded.append(s[j+1:j+1+le])
            i += le + j+1-i
        return decoded
