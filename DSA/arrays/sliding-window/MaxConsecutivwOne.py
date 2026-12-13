nums = [0,1,1,0,1,1,1,1,0]


def CountOnes(nums):
    max_count = 0
    cur_count = 0

    for num in nums:
        if num == 1:
            cur_count+=1
        else:
            max_count = max(max_count , cur_count)
            cur_count=0

    return  max(max_count , cur_count)
print(CountOnes(nums))