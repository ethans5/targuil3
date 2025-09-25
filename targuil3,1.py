import sys
sys.setrecursionlimit(2000)
#q1
def build_tuple(n):
    if n <= 0:
        return ()
    return build_tuple(n-1) + (n,)
def build_tuple2(n,acc=()):
    if n == 0:
        return acc
    return build_tuple2((n-1) ,(n,)+acc)
#q2
def sum_tuple(t):
    if not t:
        return 0
    return t[0] + sum_tuple(t[1:])
def sum_tuple2(t,acc=0):
    if not t:
        return acc
    return sum_tuple2(t[1:], acc + t[0])
#q3
def gcd(a, b):
    if b == 0:
        return abs(a)
    else:
        g=gcd(b, a % b)
        return g
def gcd_tail(a,b):
    if b==0:
        return abs(a)
    return gcd_tail(b,a%b)
def lcm(a,b):
    if a==0 or b==0:
        return 0
    g=gcd(a,b)
    return abs(a*b)//g
def lcm2(a,b):
    if a==0 or b==0:
        return 0
    g=gcd_tail(a,b)
    return abs(a*b)//g
#q4
def is_palindrome1(num):
    if num < 0:
        return False
    s = str(num)
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome1(int(s[1:-1]))
def is_palindrome2(num):
    if num < 0:
        return False

    def reverse_number(n, acc=0):
        if n == 0:
            return acc
        return reverse_number(n // 10, acc * 10 + n % 10)

    return num == reverse_number(num)
#q5
def sorted_zip(l1):
    sorted_list = [sorted(sublist) for sublist in l1]
    def helper(lst1):
        if any(len(sublist) == 0 for sublist in lst1):
            return []
        first_elements = tuple(sublist[0] for sublist in lst1)
        rest=helper([sublist[1:] for sublist in lst1])
        return [first_elements] + rest
    return helper(sorted_list)
def sorted_zip_tail(l1):
    sorted_list = [sorted(sublist) for sublist in l1]
    def helper(lst1, acc):
        if any(len(sublist) == 0 for sublist in lst1):
            return acc
        first_elements = tuple(sublist[0] for sublist in lst1)
        return helper([sublist[1:] for sublist in lst1], acc + [first_elements])
    return helper(sorted_list, [])



# tuple1 = build_tuple(1000)
# tuple2 = build_tuple2(1000)
# print(sum_tuple(tuple1))
# print(sum_tuple2(tuple2))
# print(lcm(6,4))
# print(lcm2(6,4))
# print(is_palindrome2(123454321))
# print(sorted_zip([[3,1,2],[5,6,4],['a','b','c']]))
# print(sorted_zip_tail([[3,1,2],[5,6,4],['a','b','c']]))
