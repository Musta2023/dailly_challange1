number=int(input("Enter a number: "))
length=int(input("Enter the length : "))
multiples=[i*number for i in range(1,length+1)]
print("multiples of",number,"in length", length,"are",multiples)
