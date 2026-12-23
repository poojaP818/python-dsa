numbers = [4, 7, 2, 7, 5]

unique_numbers = list(set(numbers))
unique_numbers.sort()

second_largest = unique_numbers[-2]

print("Second largest distinct number:", second_largest)