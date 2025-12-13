class Solution:
    def longestWord(self, words: list[str]) -> str:
        words.sort()  # Sort lexicographically
        built = set([""])  # Start with empty string as a "buildable" word
        longest = ""
        
        for word in words:
            if word[:-1] in built:  # Can we build this word from previous?
                built.add(word)
                if len(word) > len(longest):
                    longest = word
        
        return longest
