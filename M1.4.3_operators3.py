math=float(input("enter your total marks for math"))
eng=float(input("enter your total marks for eng"))
sci=float(input("enter your total marks for sci"))
mother_tounge=float(input("enter your total marks for MT"))
hist=float(input("enter your total marks for history"))
Tm=math+eng+sci+mother_tounge+hist
print("total marks:",Tm)
tp=((Tm/500)*100)
print("total percentage of total marks is",round(tp,1),"%")