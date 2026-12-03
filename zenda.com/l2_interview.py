# // [0,1,1,1,0,0,1,1,1,1,1,0]
# // Find the index of 0 before the longest continuous 1s
# [0,1,1,1,0,0,1,1,1,1],
nums = [0,1,1,1,0,0,1,1,1,1,1,0]
max_len = 0
current_len = 0
zero_idx = -1

for i in range(len(nums)):
    if nums[i] == 1:
        current_len += 1
        if current_len > max_len:
            max_len = current_len
            zero_idx = i - current_len
        
    else : 
        current_len = 0
print(zero_idx)