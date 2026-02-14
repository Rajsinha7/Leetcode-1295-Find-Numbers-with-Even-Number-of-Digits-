# code 

arr  = [1,2,33,444,555,6780]
count = 0

for num in arr:          
    if len(str(num)) % 2 == 0:   
        count += 1

print(count)


# Algorithm
-Initialize a variable count = 0.
-Traverse the array using a loop.
-For each element in the array:
-Convert the number into a string.
-Calculate the length of the string to get the number of digits.
-If the digit count is even, increment count.
-After traversing the entire array, print the value of count.
