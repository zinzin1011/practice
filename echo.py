def main():
    # 사용자가 !quit을 입력할 때까지 반복해서 입력을 받습니다.
    while True:
        # 사용자로부터 입력을 받습니다.
        user_input = input()

        # !quit을 입력하면 프로그램을 종료합니다.
        if user_input == "!quit":
            break

        # 입력한 내용을 화면에 출력합니다.
        print(user_input)

# 이 파일이 직접 실행될 때만 main() 함수를 호출합니다.
if __name__ == "__main__":
    main()