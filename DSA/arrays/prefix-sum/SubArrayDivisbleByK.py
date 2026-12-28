nums = [4, 5, 0, -2, -3, 1]
k = 5

def SubArrayDivisibleK(nums , k):
    remainder_map = {0 : 1}
    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num
        remainder =prefix_sum % k

        if remainder < 0 :
            remainder +=k

        if remainder in remainder_map:
            count += remainder_map[remainder]

        remainder_map[remainder] = remainder_map.get(remainder , 0)+1

    return  count

print(SubArrayDivisibleK(nums , k ))
