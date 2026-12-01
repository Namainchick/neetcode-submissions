class Solution:
    def simplifyPath(self, path: str) -> str:
        result = []

        n = len(path)
        i = 0
        prev = "/"
        dots = 0

        cur = []
        for char in path + "/":
            print(result, char)

            if char == "/":
                if prev == "." and len(cur) == dots:
                    if dots == 2:
                        if result:
                            result.pop()
                        cur = []
                    elif dots == 1:
                        cur = []

                if cur: 
                    result.append("/" + "".join(cur))

                dots = 0
                cur = []

            elif char == ".":
                dots += 1
                cur.append(char)

            else:
                cur.append(char)

            prev = char


        if not result:
            return "/"

        return "".join(result)
