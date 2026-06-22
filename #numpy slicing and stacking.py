#numpy slicing and stacking

import numpy as np

a=np.array([6,7,8,9,10])
print(a[0:2])
print(a[2])
print(a[-1])
print(a[-2:])

b = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])
print(b[1,2])
print(b[2,0])
print(b[-1,-1])
print(b[-1,0:2])
print(b[:,1:3])

print('\n')
print("customers")
print("Stacking")

#customer id, name
c = np.array([
    [101,'John'],
    [102,'Jane'],
    [103,'Doe']
])

#customer id, purchase amount and purchase date
d = np.array([
    [101, 250.5, '2023-01-15'],
    [102, 300.0, '2023-01-16'],
    [103, 150.75, '2023-01-17']
])

print(np.hstack((c,d)))

print("Adding into the array")

#adding more customers into c array
e = np.array([
    [104,'Alice'],
    [105,'Bob'],
    [106,'Charlie']
])
print(np.vstack((c,e)))

#reverse function
print("Reverse function")
transcations = np.array([
    [101, 'John', 250.5, '2023-01-15'],
    [102, 'Jane', 300.0, '2023-01-16'],
    [103, 'Doe', 150.75, '2023-01-17'],
    [104, 'Alice', 200.0, '2023-01-18'],
    [105, 'Bob', 350.0, '2023-01-19'],
    [106, 'Charlie', 400.0, '2023-01-20']
])
print(np.hsplit(transcations, [1, 3])) #to split only the purchase date
print(np.vsplit(transcations, [3])) #to split only the first 3 rows
#hsplit is horizontal split and vsplit is vertical split

print("\n")

#monthly sales
print("Monthly Sales")
monthly_sales = np.array([30, 33, 35, 28, 42])
result=monthly_sales < 32
print(result)
print(monthly_sales[result])
print(monthly_sales.max()) #returns the maximum value in the array
print(monthly_sales.min()) #returns the minimum value in the array
print(np.argmax(monthly_sales)) #returns the index of the maximum value in the array
print(np.argmin(monthly_sales)) #returns the index of the minimum value in the array

#in the transactions table how can u get the person who spend the most
print("Person who spent the most in transactions:")
max_index = np.argmax(transcations[:, 2])  # Find the index of the maximum purchase amount
print(transcations[max_index, 1])  # Print the name of the person who spent the most
t_index= np.argmax(transcations[:, 2].astype(float))  # Convert purchase amounts to float and find the index of the maximum
print(t_index)  # Print the index of the maximum purchase amount
print(transcations[t_index])  # Print the entire row of the transaction with the maximum purchase amount

print(transcations[:,0]) #to get the customer id column