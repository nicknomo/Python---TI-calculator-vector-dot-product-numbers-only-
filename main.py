
# Get dimensions
n = int(input("Dimensions: "))

# Get vectors
a = []
b = []
print("Vector A:")
for i in range(n):
    a.append(float(input()))
print("Vector B:")
for i in range(n):
    b.append(float(input()))

# Calculate
total = 0
for i in range(n):
    total += a[i] * b[i]

print("Result: " + str(total))
