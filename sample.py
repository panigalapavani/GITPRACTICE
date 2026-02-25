num = int(input("Enter a number: "))
temp = num
sum = 0
digits = len(str(num))

while temp > 0:
    digit = temp % 10
    sum = sum + digit ** digits
    temp = temp // 10

if sum == num:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
fruits = ['apple', 'banana', 'orange', 'mango', 'grapes']

for word in fruits:
    reverse_word = ""
    
    for ch in word:
        reverse_word = ch + reverse_word
    
    print(reverse_word)
