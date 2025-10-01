def sum(num1, num2):
    answer = num1 + num2
    return answer

print(sum(2, 3))

def minus(num1, num2):
    answer = num1 - num2
    return answer

print(minus(2, 3))

def multiply(num1, num2):
    answer = num1 * num2
    return answer

print(multiply(3, 4))
times = lambda x,y:x*y
print(times(3,4))

def div(num1, num2):
    return divmod(num1, num2)[0]

print(div(10, 5))

def mod(num1, num2):
    answer = divmod(num1, num2)[1]
    return answer

print(mod(3, 2))

def div1000(num1, num2):
    return int(num1 / num2 * 1000)

print(div1000(7, 3))

def equely(num1, num2):
    return 1 if num1 == num2 else -1

print(equely(11, 11))

from fractions import Fraction

def fraction(numer1, denom1, numer2, denom2):
    result = Fraction(numer1, denom1) + Fraction(numer2, denom2)
    return [result.numerator, result.denominator]

print(fraction(1,2,3,4))

def twice(numbers):
    return [num * 2 for num in numbers]

print(twice([1, 2, 3, 4, 5]))