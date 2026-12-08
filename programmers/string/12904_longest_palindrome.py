"""
문제: 가장 긴 팰린드롬
링크: https://school.programmers.co.kr/learn/courses/30/lessons/12904
유형: 문자열
소요 시간: 17분
결과: 성공
접근 방법: 모든 부분 문자열(시작 i, 끝 j)을 만들어 뒤집은 것과 같은지 확인하고, 팰린드롬 중 가장 긴 길이를 갱신. 길이 1은 항상 팰린드롬이므로 정답을 1로 초기화
시간복잡도: O(N^3) (N = s의 길이)
"""


# 1. 정답 정수를 1로 초기화한다.
# 2. s의 길이보다 하나 적게 순회한다.
# 3. 위 숫자보다 1 큰 수부터 s의 길이만큼 순회한다.
# 4. 만약 위 두 숫자로 자른 문자열과 뒤집은 문자열이 같은지 확인한다.
# 5. 만약 정답 정수보다 길이가 크다면 정답 정수를 해당 문자열의 크기로 변경한다.
# 6. 정답 정수를 반환한다.
def solution(s):
    answer = 1

    for i in range(len(s) - 1):
        for j in range(i + 1, len(s)):
            if s[i:j + 1] == s[i:j + 1][::-1]:
                if answer < len(s[i:j + 1]):
                    answer = len(s[i:j + 1])

    return answer
