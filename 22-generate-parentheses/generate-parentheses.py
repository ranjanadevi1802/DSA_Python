class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        self.generate(res, 0, 0, "", n)
        return res
    def generate(self, res, open_count, close_count, pair, n):
        if len(pair) == n*2:
            res.append(pair)
            return
        if open_count < n:
            self.generate(res, open_count+1, close_count, pair + "(", n)
        if open_count > close_count:
            self.generate(res, open_count, close_count+1, pair + ")", n)