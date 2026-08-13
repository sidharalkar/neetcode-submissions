class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list) 
        # count of characters:words with the same characters and count
        
        for word in strs:
            count = 26*[0] #account for a-z
            
            for char in word:
                count[ord(char) - ord("a")] += 1 #count of ascii value is incremented

            hashmap[tuple(count)].append(word) 
            #append all words to the particular count as values
        
        return list(hashmap.values()) 


        