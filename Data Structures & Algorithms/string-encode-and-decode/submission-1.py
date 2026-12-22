class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for word in strs:
            string += str(len(word)) + "#" + word
        return string

    def decode(self, s: str) -> List[str]:
        # ["hello", "world"]
        # "5#hello5#world"
        # i|
        # j |            
        deList = []
        i = 0

        while i < len(s):
            j = s.find('#', i)

            size = int(s[i:j])

            deList.append(s[j + 1:j + size + 1])
            i = size + j + 1

        return deList





