selling=float(input("enter the price of the object"))
cost=float(input("enter tje value of the object"))
loss_or_gain=round(selling-cost,2)
if selling>cost:
    print(loss_or_gain)
    print("the trade is valid")
elif selling == cost:
    print(loss_or_gain)
    print("no loss, no gain")
else:
    print(loss_or_gain,)
    print("trade is invalid")