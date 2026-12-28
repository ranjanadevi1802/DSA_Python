class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result = []
        if not digits:
            return result
        digit_map = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
        self.generate(digits, "", digit_map, result)
        return result
    def generate(self, digits, current, digit_map, result):
        if len(current) == len(digits):
            result.append(current)
            return
        for ch in digit_map[int(digits[len(current)])]:
            self.generate(digits, current+ch, digit_map, result)