n=int(input("enter a number:"))
product = 1
sum_digits = 0
while n>0:
    digit = n%10
    product=product*digit
    sum_digits=sum_digits+digit
    n=n//10
    result=product-sum_digits

    print("product=",product)
    print("sum=",sum_digits)
    print("result=",result)