"""wap which will keep addig a stream of nos
 inputted by the user. The adding stops as soon as user presses q key on the keyboard"""

sum = 0
items = []
while(True):
    item = input("Enter the item name or (press q to quit): \n")
    if(item!="q"):
        price = int(input("Enter the price  of item:₹"))
        sum = sum + (price)
        items.append((item,price))
        print(f"{item} is added. Order total so far: ₹{sum}")

    else:
        print("\n----SINGH KIRANA STORE----")
        for name,price in items:
            print(name,": ₹",price)
        
        print(f"Your Bill Total is : ₹{sum}. Thanks for shopping with us")
        break