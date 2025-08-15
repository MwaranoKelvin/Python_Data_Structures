#Creating an empty list
my_list = []

#Appending elements
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
 
# Insert 15 at the second position
my_list.insert(1, 15)

#Extending the list
my_list.extend([50, 60, 70])
print("Before popping:", my_list)  # [10, 15, 20, 30, 40, 50, 60, 70]

# Removing the last element from the list
my_list.pop()
#Displaying the elements in the list after popping
print("\n After popping, the List has values: ", my_list)

#sorting the list in an ascending order
my_list.sort()

# Finding and printing the index of a value in the list
index_of_30 = my_list.index(30)
print("\n Index of 30 is: ", index_of_30)


