
numbers = [7, 3, 5, 1, 4, 2, 0]
n = len(numbers)
print("정렬 전:", numbers)

for i in range(n-1):
    min_index = i
    for j in range(i+1,n):
        if numbers[j]<numbers[min_index]:
            min_index = j

    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

    # 반복문 돌려야해. 몇번?
    # 리스트를 탐색하며 가장 작은 수의 위치 기억
    # 가장 첫자리 부터 자리를 교환

    print(i + 1, "회차:", numbers)

print("정렬 후:", numbers)
