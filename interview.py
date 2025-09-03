my_list = [1,2,3,4,5]
print(my_list)
my_tuple = (1,2,3,4,5)
print(my_tuple)
print(type(my_list))
print(type(my_tuple))
my_list.append("Banana")
print(my_list)
my_list.append("Apple")
print(my_list)
print(len(my_list))
print(len(my_tuple))

'''
O/P

[1, 2, 3, 4, 5]
(1, 2, 3, 4, 5)
<class 'list'>
<class 'tuple'>
[1, 2, 3, 4, 5, 'Banana']
[1, 2, 3, 4, 5, 'Banana', 'Apple']
7
5

'''