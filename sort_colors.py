from collections import deque
def sortColors(nums: list[int]) -> None:
    write = 0 # position to put the next ball

    for color in (0, 1):
        for scan in range(write, len(nums)):
            # whenever we see a ball of the color to be put
            if nums[scan] == color:
                nums[write], nums[scan] = nums[scan], nums[write]
                write += 1

# this uses O(n) time and O(n) space
def sortColors_v1(nums: list[int]) -> None:
    """
    Do not return anything, modify nums in-place instead.
    """
    # idea: scan through from left to right, maintain a deque of positions with non-red balls
    # whenever a red ball is seen, put it in that position
    positions = deque([])
    # put red balls
    for scanner in range(len(nums)):
        if nums[scanner] != 0:
            positions.append(scanner)
        if nums[scanner] == 0 and bool(positions):
            i = positions.popleft()
            nums[scanner] = nums[i]
            nums[i] = 0
            positions.append(scanner)
            # print("swapped: ", nums)
            # swap the red ball with the first non-red ball!

    positions = deque([])
    # put white balls
    for scanner in range(len(nums)):
        if nums[scanner] == 0:
            continue
        if nums[scanner] == 2:
            positions.append(scanner)
        if nums[scanner] == 1 and bool(positions):
            i = positions.popleft()
            nums[scanner] = 2
            nums[i] = 1
            positions.append(scanner)
            # swap the white ball with the first blue ball!
    return None

nums = [2,0,2,1,1,0]
sortColors(nums)
print(nums)