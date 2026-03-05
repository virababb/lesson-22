# 1) Create a tuple `tuplex` containing different data types (string, boolean, float, integer)

tuplex = ("banana", True, 23.8, 975)
# and print the tuple.

print(tuplex)
# 2) Create another tuple `tuplex` containing only integer values and print it.

tuplex = (34, 85, 209)
print(tuplex)
# 3) Demonstrate tuple immutability:

tupley = (62, 0, "hello")
# a) Tuples cannot be modified directly (cannot add/change elements in the same tuple).

# b) Use the `+` operator to merge tuples and create a new tuple.

tuplez = tuplex + tupley
print(tuplez)
# c) Add a single element (9) using `(9,)` and store the new tuple back in `tuplex`.

tuple9 = tuplez + (9,)
print(tuple9)
# d) Print the updated tuple.

# 4) Create a tuple `tuple1` and count occurrences of a specific value:
tuple1 = (54, 456.345, 54, 5423, 645)
# a) Use `tuple1.count(50)` to count how many times 50 appears.

print(tuple1.count(54))
# b) Print the count.

# 5) Create a tuple `tuplex` with multiple integers to demonstrate slicing.
tuple2 = (1,2,3,4,5,6,7,8,9)
print(tuple2[2:7])
# 6) Slice a portion of the tuple using indexing:

# a) Use `tuplex[3:5]` to get elements from index 3 up to index 4 (stop index is excluded).

# b) Store it in `_slice` and print it.

# 7) Slice from the beginning when the start index is not provided:

# a) Use `tuplex[:6]` to get elements from index 0 up to index 5.

# b) Store it in `_slice` and print it.

