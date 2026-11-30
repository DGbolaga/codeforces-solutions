c = int(input())
for _ in range(c):
    n, end = list(map(int, input().split()))

    arr = list(map(int, input().split()))
    arr.append(end)

    ans = arr[0]
    prev = arr[0]
    for i, val in enumerate(arr):
        if i != len(arr)-1:
            ans = max(ans, val - prev)
        else:
            ans = max(ans, (val - prev)*2)

        prev = val

    print(ans)
    