with open('day3.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines() if line]
    
# largest two digit number substring from text

# find largest digit.


total = 0

for line in lines:
    # print(line)
    
    old_biggest_idx = -1
    biggest_idx = -1

    final_list = []
    
    for digit in range(11, -1, -1):

        biggest = -1
        old_biggest_idx = biggest_idx
        
        # print(line[old_biggest_idx + 1:len(line)-digit])
        for i,n in enumerate(line[old_biggest_idx + 1:len(line)-digit]):
            
            if int(n) > biggest:
                biggest = int(n)
                biggest_idx = old_biggest_idx + 1 + i
            if n == '9':
                break

        final_list.append(str(biggest))
        
    total += int(''.join(final_list))
    # print(int(''.join(final_list)))

print()
print(total)

    
