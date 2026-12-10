# 학생용 뼈대: 두 pass를 해당 동작을 하는 코드로 바꾸세요.
# 준비된 while 안쪽 코드를 읽고, 수의 이동과 key 삽입을 완성하세요.
# 현재 상태에서는 정렬되지 않는 것이 정상입니다.

numbers = [7, 3, 5, 1, 4, 2, 0]
n = len(numbers)
print("정렬 전:", numbers)

for i in range(1, n):
    key = numbers[i]
    position = i

    while position > 0:
        if numbers[position - 1] > key:
            numbers[position]= numbers[position - 1]
            position -=1
        
        else:
            # 왼쪽 수가 key 이하이면 반복을 끝냅니다.
            break

    # 2. key를 알맞은 position 위치에 넣으세요.
    numbers[position] = key
    print(i, "회차:", numbers)

print("정렬 후:", numbers)
