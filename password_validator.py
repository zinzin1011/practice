import re


def is_valid_password(password: str) -> bool:
    # 소문자, 대문자, 숫자, 기호 각각 1개 이상 포함
    pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).+$"
    return re.fullmatch(pattern, password) is not None


if __name__ == "__main__":
    while True:
        password = input("비밀번호를 입력하세요: ")

        if password == "!quit":
            print("프로그램을 종료합니다.")
            break

        if is_valid_password(password):
            print("유효합니다.")
        else:
            print("유효하지 않습니다.")
