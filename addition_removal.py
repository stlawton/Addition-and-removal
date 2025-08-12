my_list = []
item = 1
while True:
    print(f"The list is now {my_list}")
    operation = input("a(d)d, (r)emove or e(x)it: ")
    if operation == "d":
        my_list.append(item)
        item += 1
    elif operation == "r":
        item -= 1
        my_list.remove(item)
    elif operation == "x":
        break
    
print("Bye!")
