"""
문제: 2의 영역
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181894
유형: 배열
소요 시간: 6분
결과: 성공
접근 방법: 2가 나온 인덱스를 뽑아 길이를 구해 분기한다.
시간복잡도: O(N)
"""


# 1. 2의 인덱스를 저장할 배열을 만든다.
# 2. arr을 순회하며 2의 인덱스를 저장한다.
# 3. 만약 2의 인덱스를 저장한 배열이 비어있다면 [-1]을 반환한다.
# 4. 만약 2의 인덱스를 저장한 배열의 길이가 1이라면 [2]를 반환한다.
# 5. 만약 그렇지 않다면 처음 2가 나온 인덱스부터 마지막 2가 나온 인덱스까지 잘라 반환한다.
def solution(arr):
    index_of_two = [i for i, num in enumerate(arr) if num == 2]

    if len(index_of_two) == 0:
        return [-1]
    elif len(index_of_two) == 1:
        return [2]
    else:
        return arr[index_of_two[0]:index_of_two[-1] + 1]
