list1=[77,66,99]  #Similar data type -> Integer

print(list1)
print(type(list1))


print("-----")

list2=["Darrshan",12, 42.54, True]   #Different Data type
print(list2)
print(type(list2))

print("-----")

#Proof -> List are mutable 
list2[0]="Azaan"
print(list2)

print("-----")

#Proof-> List are ordered 
print(list2[2])