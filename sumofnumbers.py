def sum_recursive(n):
    if n == 1:
        return 1
    return n + sum_recursive(n - 1)

result = sum_recursive(10)
print("Sum of first 10 numbers:", result)
