class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for word in strs:
            string += str(len(word)) + "#" + word
        return string

    def decode(self, s: str) -> List[str]:
        # ["hello", "world"]
        # "5#hello5#world"
        #         |

        # 

        sizeS = ""
        size = 0
        deList = []

        index = 0
        while index < len(s):

            if s[index] == '#':
                size = int(sizeS)
                index += 1
                deList.append(s[index:size + index])
                index += size

                if index >= len(s):
                    return deList

                sizeS = ""
                size = 0

            sizeS += str(s[index])

            index += 1

        return deList
            




