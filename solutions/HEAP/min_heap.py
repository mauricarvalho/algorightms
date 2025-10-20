from typing import List

class Solution:
    def findKthMinimum(self, nums: List[int], k: int) -> int:
        # Build a MinHeap with all elements
        heap = MinHeap(nums, len(nums))
        
        # Pop k times to get the Kth smallest element
        for _ in range(k):
            value = heap.pop()
        return value


class MinHeap:
    def __init__(self, nums, size):
        self.nums = nums
        self.size = size
        print("Before heapify:", self.nums)
        self.heapify()
        print("After heapify:", self.nums)
    
    def heapify(self):
        last_leaf = self.size // 2 - 1
        for i in range(last_leaf, -1, -1):
            self.heapify_down(i)
    
    def heapify_down(self, index):
        left_index = 2 * index + 1
        right_index = 2 * index + 2

        if left_index >= len(self.nums):
            return

        v_parent = self.nums[index]
        v_left = self.nums[left_index]

        if right_index < len(self.nums):
            v_right = self.nums[right_index]
            # Choose the smaller child
            if v_left < v_right:
                if v_left < v_parent:
                    self.nums[index], self.nums[left_index] = self.nums[left_index], self.nums[index]
                    self.heapify_down(left_index)
            else:
                if v_right < v_parent:
                    self.nums[index], self.nums[right_index] = self.nums[right_index], self.nums[index]
                    self.heapify_down(right_index)
        else:
            # Only left child exists
            if v_left < v_parent:
                self.nums[index], self.nums[left_index] = self.nums[left_index], self.nums[index]
                self.heapify_down(left_index)
                
    def heapify_up(self, index):
        if index == 0:
            return
        parent = (index - 1) // 2
        if self.nums[index] < self.nums[parent]:
            self.nums[parent], self.nums[index] = self.nums[index], self.nums[parent]
            self.heapify_up(parent)
    
    def insert(self, value):
        self.nums.append(value)
        self.heapify_up(len(self.nums) - 1)

    def pop(self):
        removed = self.nums[0]
        last = self.nums[-1]
        self.nums.pop()
        if len(self.nums) > 0:
            self.nums[0] = last
            self.heapify_down(0)
        return removed

    def peek(self):
        return self.nums[0]
