"""
문제: 문자열 나누기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/140108
유형: 문자열
소요 시간: 30분 초과 → 11분(1일) → 6분(3일) → 5분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: x와 x가 아닌 수의 개수의 차이로 정답을 작성한다.
시간복잡도: O(N)
"""


# 1. 정답 정수, x의 개수, x가 아닌 글자의 개수를 0으로, x를 빈 문자열로 초기화한다.
# 2. s의 문자를 하나씩 순회한다.
# 3. 만약 x의 개수, x가 아닌 글자의 개수가 동일하다면 정답을 1 증가하고 x를 현재 문자로 변경한다.
# 4. 만약 x와 현재 문자와 같다면 x의 개수를 1 증가하고 같지 않다면 x가 아닌 글자의 개수를 1 증가한다.
# 5. 순회하고 나온 정답 정수를 반환한다.
def solution(s):
    answer = 0
    cnt_x = 0
    cnt_not_x = 0
    x = ""

    for ch in s:
        if cnt_x == cnt_not_x:
            cnt_x = 1
            cnt_not_x = 0
            x = ch
            answer += 1
            continue

        if x == ch:
            cnt_x += 1
        else:
            cnt_not_x += 1

    return answer
