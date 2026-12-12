#control statement 
#if,if else,if-elif-else

age=16
if age>=18:
    print("eligible to vote")
else:
    print(" not eligible to vote")

    
    marks=65
    if marks>=90:
        print("A+")
    elif marks>=80:
        print("A")
    elif marks>=70:
        print("B")
    elif marks>=60:
        print("C")
    elif marks>=50:
        print("D")
    else:
        print("FAIL")


        # to find even or odd from list 
    nums=[1,2,3,4,5,6,7,8,9,10]
    for i in range(len(nums)):
      if nums[i]%2==0:
            print(nums[i],"is even")
      else:
             print(nums[i],"is odd")    


    name="bob"
    n=len(name)
    rev=""

    for i in range(n-1,-1,-1):
        rev=rev+name[i]

        print(rev)

        if(name==rev):
            print(name, "is palindrom")
        else:
            print(name, "is not palindrom")

