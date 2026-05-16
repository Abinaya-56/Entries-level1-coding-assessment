arr = []
print("enter array elements: ")
while True:
    num = list(map(int, input().split()))
    if num == -1:
        break
    arr.append(num)
sec_larg = list(set(arr))
sec_larg.sort(reverse=True)
print("Second largest element:", sec_larg[1])
 