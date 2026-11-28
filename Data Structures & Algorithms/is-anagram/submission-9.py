class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts= {}
        if len(s) != len(t):
            return False

        for num in s:
            if num not in counts:
                counts[num] = 1

            else:
                counts[num] +=1


        for num in t:
            if num not in counts or counts[num] ==0:
                return False

            counts[num] -=1

        return True


            


        


        
 