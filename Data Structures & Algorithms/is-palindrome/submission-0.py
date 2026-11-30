class Solution:
    def isPalindrome(self, s: str) -> bool:
        #update string so that we can check for palindrome
        newS = "".join(char for char in s if char.isalnum())
        newS = newS.lower()

        #check palindrome: left and right pointer match
        left = 0
        right = len(newS) - 1

        #example: racecar
        #edge case: empty string
        if not newS:
            return True
        
        while left < right:
            if newS[left] == newS[right]:
                left += 1
                right -= 1
            else:
                return False
        return True

