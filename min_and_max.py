a=int(input("enter a value: "))
b=int(input("enter b value: "))
c=int(input("enter c value: "))

# maximum number
if a>b and a>c :
    maximum=a
elif b>a and b>c:
    maximum=b
else:
   maximum=c
 
 #minimum number
if a<b and a<c:
    minimum=a
elif b<a and b<c:
    minimum=b
else:
    minimum=c

print("maximum number is :",maximum )
print("minimum number is :",minimum )
