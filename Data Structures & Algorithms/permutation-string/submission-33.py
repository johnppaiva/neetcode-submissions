class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        countS1 = [0] * 26
        countS2 = [0] * 26

        for i in range(len(s1)):
            countS1[ord('a') - ord(s1[i])] += 1
            countS2[ord('a') - ord(s2[i])] += 1
        
        matches = 0

        for i in range(len(countS1)):
            if countS1[i] == countS2[i]:
                matches += 1
        
        l = 0
        for r in range(len(s1),len(s2)):
            if matches == 26:
                return True

            index = ord('a') - ord(s2[r])
            countS2[index] += 1

            if countS1[index] == countS2[index]:
                matches += 1
            elif countS1[index] + 1  == countS2[index]:
                matches -= 1
            
            index = ord('a') - ord(s2[l])
            countS2[index] -= 1
            if countS1[index] - 1 == countS2[index]:
                matches -= 1
            elif countS1[index] == countS2[index]:
                matches += 1
            l += 1
        return matches == 26

            

            



