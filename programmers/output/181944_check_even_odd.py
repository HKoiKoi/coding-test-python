"""
문제: 홀짝 구분하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181944
유형: 출력
소요 시간: 1분
결과: 성공
접근 방법: 삼항 연산자와 f-string을 사용한다.
시간복잡도: O(1)
"""

a = int(input())

print(f"{a} is even" if a % 2 == 0 else f"{a} is odd")
