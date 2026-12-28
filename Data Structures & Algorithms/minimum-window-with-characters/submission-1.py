class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for char in t:
            need[char] = need.get(char, 0) + 1
        have = {}
        left = 0
        best = float("inf")
        best_start = 0    # start of best window
        best_end = 0    # end of best window

        def is_valid():
            for letter in need:                        # each letter t requires
                if have.get(letter, 0) < need[letter]: # not enough of it?
                    return False
            return True                                # nothing was short

        for right in range(len(s)):
            char = s[right]
            have[char] = have.get(char, 0) + 1

            while is_valid():
                if right - left + 1 < best:
                    best = right - left + 1          # length of this window
                    best_start = left
                    best_end = right
                # shrink from the left
                have[s[left]] -= 1
                left += 1

        if best == float("inf"):
            return ""
        return s[best_start:best_end + 1]