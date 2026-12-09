class Solution:
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:
        #((y_1 - y_0)(x_i - x_0) = (y_i - y_0)(x_1 - x_0))
        n=len(coordinates)
        p1=coordinates[0]
        p2=coordinates[-1]
        pi=coordinates[n//2]
        if (p2[1]-p1[1])*(pi[0]-p1[0])== (pi[1]-p1[1])*(p2[0]-p1[0]):
            return True
        return False
