import random
numbers = []
for _ in range(20):
    n=random.randint(1, 100)
    numbers.append(n)

manual_max = manual_min = numbers[0]
total = 0
for x in numbers:
    if x > manual_max:
        manual_max = x
    if x < manual_min:
        manual_min = x
    total += x
manual_average = total / len(numbers)

builtin_results = [max(numbers), min(numbers), sum(numbers) / len(numbers)]
manual_results = [manual_max, manual_min, manual_average]
print("Numbers:", numbers)
print("Manual max/min/average:", manual_results)
print("Built-in max/min/average:", builtin_results)     
