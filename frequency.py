# Initialize dictionary
test_dict = {'Codingal': 2, 'Is': 2, 'best': 2, 'for': 2, 'Coding': 1}

# printing original dictionary
print("The original dictionary : " + str(test_dict))

# Take input from user
K = int(input("Enter the value you want the frequency of: "))

# Using loop
res = 0
for key in test_dict:
    if test_dict[key] == K:
        res = res + 1

# printing result
print("Frequency of K is : " + str(res))
