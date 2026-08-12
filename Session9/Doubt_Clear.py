list=[]
tup=()

print(type(list))
print(type(tup))

list1=["Azaan","Suhail",24,True,70.45]  #? Mutable -> We can change the content

tup1=("Azaan","Suhail",24,True,70.45)   #~ Immutable --> We cannot change the elements, if we change will show the error message

print(list1)
print(tup1)

print("----------")

list1[0]="Darrshan"   # modified list
print(list1)

tup1[0]="Darrshan"
print(tup1)
