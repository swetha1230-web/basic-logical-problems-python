#1Q)Write a Python program to check whether each number in a list is even or odd
nums=[1,2,3,4,5,6,7,8,9,10]
for i in range(len(nums)):
      if nums[i]%2==0:
            print(nums[i],"is even")
      else:
             print(nums[i],"is odd") 

#2Q)Write a Python program to print whether each number in a list is positive or negative
num=[-1,1,3,-4,-5,9,0,3,1,-9,-5,5,4,3]
for i in range(len(num)):
      if num[i]>0:
            print(num[i], "is positive")
      elif num[i]<0:
            print(num[i], "is negative")
      else:
            print(num[i], "is zero")

#3. Write a Python program to check whether each number is divisible by 5 or not.
nums1=[20,23,25,48,40,89,60,34]
for i in range(len(nums1)):
      if nums1[i]%5==0:
            print(nums1[i],"is divisible by 5")
      else:
             print(nums1[i],"is not divisible by 5") 

#4. Write a Python program to print numbers greater than 10 from a list.
nums2=[1,2,89,90,6,7,56,43,5,4,34]            
for i in range(len(nums2)):
      if nums2[i]>10:
            print(nums2[i], "is greater than 10 ")

#5. Write a Python program to check whether each number is greater than, less than, or equal to 50.
nums3=[1,2,89,90,6,7,56,43,5,4,34,50]            
for i in range(len(nums3)):
      if nums3[i]>50:
            print(nums3[i], "is greater than 50 ")
      elif nums3[i]<50:
            print(nums3[i], "is less than 50 ")
      else:
            print(nums3[i], "is equal to 50 ")
#6. Write a Python program to find the square of each number in a list.
nums4= [1, 2, 3, 4, 5]

for i in range(len(nums4)):
    square = nums4[i] * nums4[i]
    print("Square of", nums4[i], "is", square)

#7. Write a Python program to find the cube of each number in a list.
nums4= [1, 2, 3, 4, 5]

for i in range(len(nums4)):
    cube = nums4[i] * nums4[i] * nums4[i]
    print("cube of", nums4[i], "is", cube)

# 8. Write a Python program to print each character in a string.
name="swetha"

for i in range(len(name)):
    print(name[i])

# 9. Write a Python program to check whether each character in a string is a vowel or consonant.
name = "swetha"

for i in range(len(name)):
    if name[i] == 'a' or name[i] == 'e' or name[i] == 'i' or name[i] == 'o' or name[i] == 'u':
        print(name[i], "is a vowel")
    else:
        print(name[i], "is a consonant")

# 10. Write a Python program to count how many even numbers are present in a list.
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

count = 0

for i in range(len(nums)):
    if nums[i] % 2 == 0:
        count = count + 1

print("Total even numbers:", count)

# 11. Write a Python program to find the sum of all numbers in a list.
nums = [10,20,30,40,50]

total = 0

for i in range(len(nums)):
    total = total + nums[i]

print("Sum:", total)

# 12. Write a Python program to find the largest number in a list.
nums = [10,25,5,40,15]

largest = nums[0]

for i in range(len(nums)):
    if nums[i] > largest:
        largest = nums[i]

print("Largest number:", largest)
# 13. Write a Python program to find the smallest number in a list.
nums = [10,25,5,40,15]

smallest = nums[0]

for i in range(len(nums)):
    if nums[i] < smallest:
        smallest = nums[i]

print("Smallest number:", smallest)
# 14. Write a Python program to count positive and negative numbers in a list.
nums = [10,-5,20,-3,0,15,-8]

positive = 0
negative = 0

for i in range(len(nums)):
    if nums[i] > 0:
        positive = positive + 1
    elif nums[i] < 0:
        negative = negative + 1

print("Positive:", positive)
print("Negative:", negative)
# 15. Write a Python program to calculate the sum of even numbers in a list.
nums = [1,2,3,4,5,6,7,8]

total = 0

for i in range(len(nums)):
    if nums[i] % 2 == 0:
        total = total + nums[i]

print("Sum of even numbers:", total)
# 16. Write a Python program to calculate the sum of odd numbers in a list.
nums = [1,2,3,4,5,6,7,8]

total = 0

for i in range(len(nums)):
    if nums[i] % 2 != 0:
        total = total + nums[i]

print("Sum of odd numbers:", total)
# 17. Write a Python program to print the multiplication table of a given number using a single for loop.
num = 5

for i in range(1,11):
    print(num, "x", i, "=", num * i)
# 18. Write a Python program to reverse a string using a single for loop.
name = "madam"

rev = ""

for i in range(len(name)-1,-1,-1):
    rev = rev + name[i]

if name == rev:
    print(name, "is palindrome")
else:
    print(name, "is not palindrome")
# 19. Write a Python program to check whether a string is a palindrome.
name = "madam"

rev = ""

for i in range(len(name)-1,-1,-1):
    rev = rev + name[i]

if name == rev:
    print(name, "is palindrome")
else:
    print(name, "is not palindrome")

# 20. Write a Python program to count the number of vowels in a string.
name = "education"

count = 0

for i in range(len(name)):
    if name[i] == 'a' or name[i] == 'e' or name[i] == 'i' or name[i] == 'o' or name[i] == 'u':
        count = count + 1

print("Total vowels:", count)

# 21. Write a Python program to count the number of odd and even numbers in a list.
nums = [1,2,3,4,5,6,7,8,9,10]

even = 0
odd = 0

for i in range(len(nums)):
    if nums[i] % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even numbers:", even)
print("Odd numbers:", odd)

# 22. Write a Python program to find the sum of digits of a given number using a string and a single for loop.
num = 12345

total = 0

for i in range(len(str(num))):
    total = total + int(str(num)[i])

print("Sum of digits:", total)
# 23. Write a Python program to check whether each number is divisible by both 3 and 5.
nums = [15,30,10,9,45,20]

for i in range(len(nums)):
    if nums[i] % 3 == 0 and nums[i] % 5 == 0:
        print(nums[i], "is divisible by both 3 and 5")
    else:
        print(nums[i], "is not divisible by both")
      