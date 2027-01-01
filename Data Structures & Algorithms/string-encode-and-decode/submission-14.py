class Solution:

    def encode(self, strs: List[str]) -> str:
        encoding = ""
        for word in strs:
            encoding += (f"{str(len(word))}#{word}")

        return encoding


    def decode(self, s: str) -> List[str]:
        decoding = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            
            length = int(s[i:j])
            start = j+1
            end = start + length

            decoding.append(s[start:end])
            i = end 

        return decoding

