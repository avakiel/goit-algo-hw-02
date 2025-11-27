from collections import deque


def is_palindrome(text: str) -> bool:
    filtered = ''.join(ch.lower() for ch in text if not ch.isspace())
    chars = deque(filtered)

    while len(chars) > 1:
        if chars.popleft() != chars.pop():
            return False
    return True


def main():
    user_input = input("Enter text: ")
    if is_palindrome(user_input):
        print("Input is a palindrome.")
    else:
        print("Input is not a palindrome.")


if __name__ == "__main__":
    main()
