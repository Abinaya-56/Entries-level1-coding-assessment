sentence = input("")
list1 = []
count = 0

for i in sentence:
    list1.append(i)

for i in range(len(list1)):
    for j in range(i + 1, len(list1)):
        if list1[i] == list1[j]:
            count += 1   
            word = list1[i]
        
print(word, ":", count)
