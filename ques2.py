sentence = input("")
list1 = []


for i in sentence:
    list1.append(i)



if list1 == list(reversed(list1)):
    print("Palindrome")
else:
    print("Not a palindrome")
    