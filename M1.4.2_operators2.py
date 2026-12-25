amount=int(input("please enter the amount you want to withdraw"))
hundreds= amount//100
fifty= (amount % 100)//50
tens= (((amount%100)%50)//10)
five=((((amount%100)%50)%10)//5)
two=(((((amount%100)%50)%10)%5)//2)
ones=((((((amount%100)%50)%10)%5)%2)//1)
print("notes of hundred dollars",hundreds)
print("notes of fifty dollars",fifty)
print("notes of ten dollars",tens)
print("notes of five dollars",five)
print("notes of two dollars",two)
print("notes of one dollars",ones)