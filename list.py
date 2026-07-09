#creating and printing a list
nums = [25,12,36,95,14]
print(nums)

#Access list elements
nums = [25,12,36,95,14]
print("First Number is:", nums[0])
print("second Number is:", nums[1])

#Fetching the elements
print(nums[2:4])

#Fetching the elements through negative numbers
print(nums[-1])
print(nums[-5])

#list in list
names = ['navin','kiran','john']
print(names)
values =[9.5,'navin',25]
mil = [nums,names]
print(mil)

#Adding an element
nums.append(45)
print(nums)

#Remove an element
nums.remove(14)
print(nums)

#insert an element
nums.insert(2,77)
print(nums)

#pop an element
nums.pop(1)
print(nums)

#length of a list
print("Length of list:", len(nums))

#Extend of list
nums.extend([29,12,14,36])
print(nums)

#Sort a list
nums.sort()
print(nums)

#finding the smallest number
print("Smallest number is:", min(nums))

#finding the largest number
print("Largest number is:", max(nums))

#sum of numbers in a list
print("Sum:", sum(nums))