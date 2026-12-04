class Solution:

    def encode(self, strs: List[str]) -> str:
        new_string = ""

        for i in strs:
            new_string += (i + "あ")
        return new_string

    def decode(self, s: str) -> List[str]:
        
        new_list = []

        n = ""

        for i in s:
            if i == "あ":
                new_list.append(n)
                n = ""
                continue
            n += i

        return new_list