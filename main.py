class Solution:
    def smallestSubsequence(self, s: str) -> str:
        n = len(s)
        ultimo = {}

        for i, c in enumerate(s):
            ultimo[c] = i

        resultado = []

        for i, c in enumerate(s):
            if c in res: continue
            
            while resultado and c < resultado[-1] and i < ultimo[resultado[-1]]: resultado.pop()
            resultado.append(c)
        
        return "".join(resultado)
