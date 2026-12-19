class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        checker = 0
        counter = 0
        if len(words) == 1 and words[0] == s:
            return True
        # elif len(words) != 1 and words[0] == s:
        #     return False
        elif s == words[0]:
            return True
        else:
            while counter < len(words)+1:
                if ''.join(words[0:counter]) == s:
                    checker = 1

                if checker == 0:
                    counter += 1
                    continue

                else: 
                    return True

            return False
