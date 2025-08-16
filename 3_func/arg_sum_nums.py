#가변 인자 함수를 활용한 합계 구하기

def sum_nums(*nums):
    result = 0
    for num in nums:
        result += num
    return result

print(sum_nums(10, 20, 30))


