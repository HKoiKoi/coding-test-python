"""
문제: 문자열 섞기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181942
유형: 연산
소요 시간: 2분
결과: 성공
접근 방법: zip()을 사용하여 두 문자열을 동일한 인덱스의 문자로 순회한다.
시간복잡도: O(N)
"""


# 1. 번갈아 가면서 문자를 하나씩 담는다.
# 2. 모든 문자를 담은 것을 문자열로 반환한다.
def solution(str1, str2):
    answer = []

    for ch1, ch2 in zip(str1, str2):
        answer.append(ch1)
        answer.append(ch2)

    return "".join(answer)
