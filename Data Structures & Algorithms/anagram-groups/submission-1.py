class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for word in strs: #iterate over each word in list
            alpha = [0] * 26 #creates array of unique chars
            for i in word: #iterates over each char in word
                alpha[ord(i) - ord('a')] += 1 #counts unique char frequency
            anagrams[tuple(alpha)].append(word) #adds words to appropriate anagram to dict 
        return list(anagrams.values())