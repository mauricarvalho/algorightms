from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Build frequency map
        freq = {num: nums.count(num) for num in set(nums)}

        # Step 2: Convert dict into list of (num, freq) pairs
        items = list(freq.items())  # [(num, freq), (num, freq), ...]

        # Step 3: Build MaxHeap from that list
        heap = MaxHeap(items, len(items))

        # Step 4: Pop k times to get top k frequent
        result = []
        for _ in range(k):
            num, _ = heap.pop()
            result.append(num)
        return result


class MaxHeap:
    def __init__(self, items, size):
        self.nums = items  # [(num, freq), ...]
        self.size = size
        self.heapify()

    def heapify(self):
        last_leaf = self.size // 2 - 1
        for i in range(last_leaf, -1, -1):
            self.heapify_down(i)
    
    def heapify_down(self, index):
        left_index = 2 * index + 1
        right_index = 2 * index + 2

        if left_index >= len(self.nums):
            return

        # compare using frequencies (second element)
        v_parent = self.nums[index][1]
        v_left = self.nums[left_index][1]

        # case: both children exist
        if right_index < len(self.nums):
            v_right = self.nums[right_index][1]
            if v_left > v_right:
                if v_left > v_parent:
                    self.nums[index], self.nums[left_index] = self.nums[left_index], self.nums[index]
                    self.heapify_down(left_index)
            else:
                if v_right > v_parent:
                    self.nums[index], self.nums[right_index] = self.nums[right_index], self.nums[index]
                    self.heapify_down(right_index)
        else:
            # only left child exists
            if v_left > v_parent:
                self.nums[index], self.nums[left_index] = self.nums[left_index], self.nums[index]
                self.heapify_down(left_index)
                
    def heapify_up(self, index):
        if index == 0:
            return
        parent = (index - 1) // 2
        if self.nums[index][1] > self.nums[parent][1]:
            self.nums[parent], self.nums[index] = self.nums[index], self.nums[parent]
            self.heapify_up(parent)
    
    def insert(self, value):
        self.nums.append(value)
        self.heapify_up(len(self.nums) - 1)

    def pop(self):
        if not self.nums:
            return None
        removed = self.nums[0]
        last = self.nums.pop()
        if self.nums:
            self.nums[0] = last
            self.heapify_down(0)
        return removed
