n = int(input("Введіть трицифрове число: "))
first = n // 100
second = (n // 10) % 10
last = n % 10
sum_first_last = first + last
if sum_first_last > second:
    print(">")
elif sum_first_last < second:
    print("<")
else:
    print("=")