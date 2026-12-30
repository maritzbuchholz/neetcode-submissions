class Solution:
    def isValid(self, s: str) -> bool:
        track = []
        for i in s:
            if i == "[":
               track.append("[")
            elif i == "{":
                track.append("{")
            elif i == "(":
                track.append("(")
            elif i == "]":
                if track and track[-1] == "[":
                    track.pop()
                else:
                    return False
            elif i == "}":
                if track and track[-1] == "{":
                    track.pop()
                else:
                    return False
            elif i == ")":
                if track and track[-1] == "(":
                    track.pop()
                else:
                    return False
        if len(track) == 0:
            return True
        else:
            return False