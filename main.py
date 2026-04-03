# 1
x = lambda a, b: a + b
print(1, 2)

# 2
x = lambda a: a == 5
print(4)

# 3
x = lambda a, b, c: a * b * c
print(x(5, 5, 5))

# 4
x = lambda a, b: a % b
print(x(17, 5))

# 5
x = lambda a: a * 9/5 + 32

t = 100
res = x(t)
print(res)

# 6
x = lambda a, b: min(a, b) if a == 0 else b

res = x(8, 7)
print(res)

# 7
x = lambda a: "juft" if a % 2 == 0 else " toq"

res = x(6)
print(res)

# 8
x = lambda a, b: a * a and b * b

res = x(7, 4)
print(res)

# 9
x = lambda a, b, c: max(a, b, c)

res = x(4, 17, 9)
print(res)

# 10
x = lambda a: len(str(a))

res = x(567)
print(res)

# 11
x = lambda a, b: True if a / b else False

res = x(20,4)
print(res)

# 12
a = lambda r: 3.14 * r**2

print(a(7))

# 13
x = lambda a, b: a - b * 2
print(x(8,3))

# 14
k = lambda yil: (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0)

print(k(2024))

# 15
t = lambda a, b, c: "teng tomonli" if a == b == c else ("teng yonli" if a == b or b == c or a == c else "oddiy")

print(t(3, 3, 5))
