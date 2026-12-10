numbers = [7, 3, 5, 1, 4, 2, 0]
n = len(numbers)
print("정렬 전:", numbers)

for i in range(n-1):
    for j in range(n-1-i):
        if numbers[j] > numbers[j+1]:
            temp = numbers[j]
            numbers[j]=numbers[j+1]
            numbers[j+1]= temp

    print(i+1, "회차: ", numbers)

print("정렬 후:", numbers)
