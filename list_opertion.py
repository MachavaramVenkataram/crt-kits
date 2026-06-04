a = [1, 2, 35, 6, 8, 6, 5, 8, 99, 0, 66]

print("Original list:", a)
print()

# append(5)
a.append(5)
print("append(5):", a)

# insert(2, 85)
a.insert(2, 85)
print("insert(2, 85):", a)

# remove(2)
a.remove(2)
print("remove(2):", a)

# pop()
a.pop()
print("pop():", a)

# pop(index_of_0)
a.pop(a.index(0))
print("pop(index_of_0):", a)

# index(85)
print("index(85):", a.index(85))

# count(2)
print("count(2):", a.count(2))

# sort()
print("sort():", sorted(a))

# reverse()
print("reverse():", a[::-1])

# slicing
print("slicing a[2:5]:", a[2:5])

# append(sum(list))
a.append(sum(a))
print("append(sum):", a)

# append(max(list))
a.append(max(a))
print("append(max):", a)

# length
print("length:", len(a))
