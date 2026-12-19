amount=int(input("Enter amount:"))
if amount<1000:
    discount=amount*0.05
    print ("discount",discount)
elif amount<5000:
     discount=amount*0.15
     print ("discount",discount)      
print ("Net payable:",amount-discount)       