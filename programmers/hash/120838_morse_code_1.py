"""
문제: 모스부호 (1)
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120838
유형: 해시
소요 시간: 5분
결과: 성공
접근 방법: split을() 사용해 공백을 기준으로 문자열을 나눴다.
시간복잡도: O(N)
"""


def solution(letter):
    morse = {
        '.-': 'a', '-...': 'b', '-.-.': 'c', '-..': 'd', '.': 'e', '..-.': 'f',
        '--.': 'g', '....': 'h', '..': 'i', '.---': 'j', '-.-': 'k', '.-..': 'l',
        '--': 'm', '-.': 'n', '---': 'o', '.--.': 'p', '--.-': 'q', '.-.': 'r',
        '...': 's', '-': 't', '..-': 'u', '...-': 'v', '.--': 'w', '-..-': 'x',
        '-.--': 'y', '--..': 'z'
    }
    morse_array = letter.split(" ")

    answer = [morse[ch] for ch in morse_array]

    return "".join(answer)
