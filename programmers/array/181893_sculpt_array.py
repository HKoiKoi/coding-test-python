"""
문제: 배열 조각하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181893
유형: 배열
소요 시간: 10분
결과: 성공
접근 방법: 배열을 바로 자르는 것이 아니라 인덱스만 연산해 마지막에 잘라낸다.
시간복잡도: O(N)
"""


# 1. 잘라낼 인덱스들을 각각 0, arr의 길이로 둔다.
# 2. query를 순회한다.
# 3. 인덱스가 짝수이면 뒤 인덱스를 앞 인덱스 + query[i] + 1로 변경한다.
# 4. 인덱스가 홀수이면 앞 인덱스를 앞 인덱스 + query[i]로 변경한다.
# 5. arr의 앞 인덱스부터 뒤 인덱스 - 1까지 잘라 반환한다.
def solution(arr, query):
    s = 0
    e = len(arr)

    for i in range(len(query)):
        if i % 2 == 0:
            e = s + query[i] + 1
        else:
            s = s + query[i]

    return arr[s:e]
