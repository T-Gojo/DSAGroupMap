# Create a function that identifies and prints whether an input string is happy or unhappy.

# Background: A string is happy if every three consecutive characters are distinct.

# Example happy strings: “abcdefg”, “qwerty”, “abcabcabcabc”

# Example unhappy strings: “aaaaaaaa”, “cbc”, “hello”


def is_happy_string(s):
    # if len(s) < 3:
    #     print("Happy")
    #     return

    for i in range(len(s) - 2):
        a = s[i]
        b = s[i + 1]
        c = s[i + 2]
        if a == b or b == c or c == a:
            print("Unhappy")
            return

    print("Happy")


string = "cbc"
is_happy_string(string)