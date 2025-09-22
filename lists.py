# lists []
# Elements/ items can be of any type


# Lists are mutable
if __name__ == "__main__":
    numbers = [1,35,67,23]
    numbers[2] = 25
    print(numbers)
    
# The in operator
cheese = ["peperoni", "meat", "mushrooms"]
if "meat" in cheese:
    print("True")

# Traversing a list
for item in cheese:
    print(item)

# + operator
a = [1,2,3]
b =[7,8,9]
c = a + b
print(c)

# * operator
d = b * 3
print(d)

# slices operator
t = ["a", "b", "c", "d", "e", "f"]
print(t[2:4])
print(t[:5])
print(t[2:])
print(t[:])

# A slice operator on the left side of an assignment can update  multiple elements
t[2:4] = [1,3,7]
print(t)

# Add a new element to the end of a list
t.append(9)
print(t)

t.append(a)
print(t)

t.extend(b)
print(t)

# sort arrange the list from low to high
x = ["a", "p", "c", "h"]
x.sort()
print(x)

# Add up all the numbers in a list

def sum_list(num_list):
    num_list = [1,5,8]    
    total = 0
    for num in num_list:
        total += num
    return total 
print(sum_list)