"""
문제: 배열 만들기 5
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181912
유형: 문자열
소요 시간: 4분
결과: 성공
접근 방법: 정수 문자열을 s부터 s + l까지 잘라내면 s부터 시작해 l 만큼 부분 문자열을 얻을 수 있다.
시간복잡도: O(N * M)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. intStrs를 순회한다.
# 3. 각 문자열에서 s부터 l 만큼 부분 문자열을 잘라내 정수로 변환한다.
# 4. k보다 큰 값을 정답 배열에 담는다.
# 5. 정답 배열을 반환한다.
def solution(intStrs, k, s, l):
    answer = []

    for int_str in intStrs:
        number = int(int_str[s:s + l])

        if number > k:
            answer.append(number)

    return answer
