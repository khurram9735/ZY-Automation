n = 7
my_array = []

a = 0
b = 1

for i in range(n):
    my_array.append(a)

    temp = a  # Store current `a`
    a = b  # Move `b` into `a`
    b = temp + b  # Update `b` to next Fibonacci number

print(my_array)