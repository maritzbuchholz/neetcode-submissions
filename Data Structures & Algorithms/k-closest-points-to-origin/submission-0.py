class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        bucket = []
        for i in range(len(points)):
            distance = math.sqrt((0 - points[i][0])**2 + (0 - points[i][1])**2)
            bucket.append([distance, i])
        bucket.sort()
        return [points[i] for _, i in bucket[:k]]