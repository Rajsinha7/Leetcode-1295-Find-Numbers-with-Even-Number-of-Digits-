# Leetcode-1295:
Time Complexity (TC)

Let n be the number of elements in the array.
For each element, we convert it to a string and calculate its length.
If d is the number of digits in a number, this operation takes O(d) time.

-  Time Complexity:
O(n × d)
Since d (number of digits) is very small (max ~10 for int),
it is effectively O(n).

- Space Complexity (SC)
We are using only:
One integer variable count
Temporary string created during conversion
so, Space Complexity:
O(1)

