class Solution(object):
    def findCenter(self, edges):
        # The center node must be present in both the first and second edge.
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        return edges[0][1]
