def solution(s):
    answer = True
    count = 0

    for j in s:
        if j == "(":
            count += 1
        elif j == ")":
            count -= 1

        if count < 0 :
            answer = False

    if count != 0:
        answer = False
        
    return answer 

print(solution("()()"))    # True
print(solution("(())()"))  # True
print(solution(")()("))    # False
print(solution("(()("))    # False
print(solution("("))       # False
print(solution(")"))       # False
print(solution("()"))      # True
print(solution("(()())"))  # True
print(solution("())(()"))  # False