'''
'''
#5.1 -->Digit sum

def digit_sum(n):
    if n == 0 :
        return 0
    sum = 0
    sum = sum + (n%10 +digit_sum(n//10))
    return sum
      
   
print(digit_sum(12345))

#5.2 -->reverse String
def perform_operation(i, n, s):
    if i >= n // 2:
        return

    s[i], s[n - i - 1] = s[n - i - 1], s[i]

    perform_operation(i + 1, n, s)


def reverse_str(s):
    chars = list(s)
    n = len(chars)

    perform_operation(0, n, chars)

    return ''.join(chars)


print(reverse_str("Drive ready"))

