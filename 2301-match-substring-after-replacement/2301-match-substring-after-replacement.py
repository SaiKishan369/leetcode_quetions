class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        graph = {}

        # Build mapping dictionary
        for old, new in mappings:
            if old not in graph:
                graph[old] = set()
            graph[old].add(new)

        n = len(s)
        m = len(sub)

        # Check every possible window
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                original = sub[j]
                target = s[i + j]

                if original == target:
                    continue

                if target not in graph.get(original, set()):
                    match = False
                    break

            if match:
                return True

        return False