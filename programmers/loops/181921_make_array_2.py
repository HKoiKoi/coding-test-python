"""
문제: 배열 만들기 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181921
유형: 반복문
소요 시간: 15분 초과
결과: 풀이 참고
접근 방법: set을 사용하여 부분 칩합을 체크한다.
시간복잡도: O(N)
"""


# 1. 시작은 5의 배수여야 하기에 시작 부분을 5에서 l을 빼고 5로 나눈 나머지를 l에 더한다.
# 2. l부터 r까지 순회한다.
# 3. 해당 값을 문자열로 형변환해서 셋으로 만든다.
# 4. 해당 셋이 0이나 5, 0과 5로 이루어진 부분 집합인지 확인하고 부분 집합이면 정답 배열에 해당 숫자를 추가한다.
# 5. 정답 배열을 반환한다.
def solution(l, r):
    l = l if l % 5 == 0 else l + (5 - l % 5)
    answer = [num for num in range(l, r + 1) if set(str(num)) <= {"0", "5"}]

    return answer if answer else [-1]
