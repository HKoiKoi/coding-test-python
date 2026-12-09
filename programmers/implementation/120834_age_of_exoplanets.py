"""
문제: 외계행성의 나이
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120834
유형: 구현 ⋅ 시뮬레이션
소요 시간: 4분
결과: 성공
접근 방법: 아스키 코드 사용
시간복잡도: O(log N)
"""


# 1. 정답을 담을 배열을 빈 배열로 초기화한다.
# 2. age를 문자열로 형변환하여 하나씩 순회한다.
# 3. a의 아스키 코드를 더한 뒤 다시 문자로 변환하여 정답 배열에 추가한다.
# 4. 문자열로 형변환하여 반환한다.
def solution(age):
    answer = []

    for ch in str(age):
        answer.append(chr(int(ch) + ord("a")))

    return "".join(answer)
