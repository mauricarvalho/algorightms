class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = MaxHeap(nums, len(nums))
        
        #related to exercise, not direclty to heapfy
        for _ in range(k):
            value = heap.pop()
        return value



class MaxHeap:
    def __init__(self, nums, size):
        self.nums = nums
        self.size = size
        print(self.nums)
        self.heapify()
    
    # last known leaf, because index i has children at positions 2i + 1 (left) and 2i + 2 (right).
    # Any node beyond index n/2 - 1 (where n is the array size) will be a leaf (it has no children).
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
            if v_left > v_right:
                if v_left > v_parent:
                    self.nums[index] = v_left
                    self.nums[left_index] = v_parent
                    self.heapify_down(left_index)
            else:
                if v_right > v_parent:
                    self.nums[index] = v_right
                    self.nums[right_index] = v_parent
                    self.heapify_down(right_index)
        else:
            v_right = None
            if v_left > v_parent:
                self.nums[index] = v_left
                self.nums[left_index] = v_parent
                self.heapify_down(left_index)
                
    def heapify_up(self, index):
        if index == 0:
            return
        parent = (index - 1) // 2
        if(self.nums[index] > self.nums[parent]):
            tmp_p = self.nums[parent]
            self.nums[parent] = self.nums[index]
            self.nums[index] = tmp_p
            self.heapify_up(parent)
    
    def insert(self, value):
        self.nums.append(value)
        self.heapify_up(len(self.nums) - 1)

    def pop(self):
        removed = self.nums[0]
        last = self.nums[len(self.nums) - 1]
        self.nums.pop()
        self.nums[0] = last
        self.heapify_down(0)
        return removed

    def peek(self):
        return self.nums[0]