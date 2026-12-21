class Solution(object):

  def kSmallestPairs(self, nums1, nums2, k):
    """
        :type nums1: List[int]
        :type nums2: List[int]
        :type k: int
        :rtype: List[List[int]]
        """
    if not nums1 or not nums2 or k <= 0:
      return []

    heap = []

    def push(item):
      heap.append(item)
      idx = len(heap) - 1
      while idx > 0:
        parent = (idx - 1) // 2
        if heap[idx][0] < heap[parent][0]:
          heap[idx], heap[parent] = heap[parent], heap[idx]
          idx = parent
        else:
          break

    def pop():
      if len(heap) == 1:
        return heap.pop()
      top = heap[0]
      heap[0] = heap.pop()
      idx = 0
      n = len(heap)
      while True:
        smallest = idx
        left = 2 * idx + 1
        right = 2 * idx + 2
        if left < n and heap[left][0] < heap[smallest][0]:
          smallest = left
        if right < n and heap[right][0] < heap[smallest][0]:
          smallest = right
        if smallest != idx:
          heap[idx], heap[smallest] = heap[smallest], heap[idx]
          idx = smallest
        else:
          break
      return top

    # Seed the min-heap with the first element of nums2 paired with up to k elements of nums1
    for i in range(min(k, len(nums1))):
      push((nums1[i] + nums2[0], i, 0))

    result = []
    while heap and len(result) < k:
      total, i, j = pop()
      result.append([nums1[i], nums2[j]])

      # Push the next pair from the same row in nums1
      if j + 1 < len(nums2):
        push((nums1[i] + nums2[j + 1], i, j + 1))

    return result
