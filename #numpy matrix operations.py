#numpy matrix operations

import numpy as np

#sales data for 3 products over 2 quarters

q1 = np.array([
    [200, 220, 250], #product 1
    [150, 180, 210], #product 2
    [300, 330, 360]  #product 3
])

q2 = np.array([
    [209, 231, 259], #product 1
    [155, 192, 222], #product 2
    [310, 341, 375]  #product 3
])
print(q1+q2)
print(q2-q1)
print((q2-q1)*100/q1)

prices = np.array([
    [10, 12, 15],
    [8, 9, 10],
    [15, 16, 17]
])
q1_revenue =  q1*prices
print("Q1 Revenue:")
print(q1_revenue)
q2_revenue = q2*prices
print("Q2 Revenue:")
print(q2_revenue)
total_revenue = q1_revenue + q2_revenue
print("Total Revenue:") 
print(total_revenue)
q1_discount = q1_revenue * 0.2
print("Q1 Discount:")
print(q1_discount)
q2_discount = q2_revenue * 0.15
print("Q2 Discount:")
print(q2_discount)
total_discount = q1_discount + q2_discount
print("Total Discount:")
print(total_discount)

net_revenue_q1 = q1_revenue - q1_discount
print("Net Revenue Q1:")
print(net_revenue_q1)
net_revenue_q2 = q2_revenue - q2_discount
print("Net Revenue Q2:")
print(net_revenue_q2)

#total revenue in quarter 1 across all regions and products
print("Total Discount Q1:")
print(np.sum(net_revenue_q1))
print("Total Discount Q2:")
print(np.sum(net_revenue_q2))


#houses
features = np.array([
    [2000, 3], #house 1
    [1800, 2], #house 2
])

print("Houses")

weights = np.array([150, 50000])

print(np.dot(features, weights ))

c = np.array([1,2,3])
d = np.array([4,5,6])
print(np.cross(c,d))