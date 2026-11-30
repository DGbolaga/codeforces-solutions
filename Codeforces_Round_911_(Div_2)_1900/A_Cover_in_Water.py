c = int(input())
for _ in range(c):
    n = int(input())
    arr = input()

    # if consecutive . is more than 3. return 2
    # else, return the sum of them.
    total_count = 0
    isFound = False
    dot_count = 0
    for i in range(n):
        val = arr[i]

        if val == ".":
            dot_count += 1
        else:
            if dot_count <= 2:
                total_count += dot_count
            else:
                isFound = True 

            dot_count = 0

    if arr[-1] == '.':
        if dot_count <= 2:
            total_count += dot_count
        else:
            isFound = True 

    print(2 if isFound else total_count)


            
