class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False 

        count_ransomNote ={}
        count_magazine={}
        
        for char in ransomNote: 
            count_ransomNote[char] =count_ransomNote.get(char,0)+1
        for char in magazine:
            count_magazine[char] = count_magazine.get(char,0)+1
    

        for char, needed in count_ransomNote.items():
            if count_magazine.get(char, 0) < needed:
                return False
        return True
            
