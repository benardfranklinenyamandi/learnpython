print('Hello World')
print('Frankline is my name and am into' , 'coding')

#data types
#integer
my_integer = 5
print('Integer:', my_integer)
#float
my_float = 5.6
print('Float:',my_float)
#string
my_name = 'Frank'
print('Name:',my_name)
#Boolean a true or flase type
my_boolean = True
print('Boolean:',my_boolean)
#set inordered collection
my_set ={8.5,6,'Frankline'}
print('Set:',my_set)
#Dictionary
my_dictionary = {'Name': 'Frankline Benard' , 'Age': 18}
print('Dictionary:',my_dictionary)

#Tuple immutable order collection
my_tuple  = ('apple', 4.5,18)
print('Tuple:',my_tuple)

#range used in loops
my_range =range(5)
print('Range:',my_range)
#list an ordered collection
my_list = ['Frank', 62 , 6.5]
print('List:',my_list)

#None is special value that rep the absence of a value
my_none = None
print('None:',my_none)


print(type(my_none))

#isinstance() check the value and tell you the type of data
isinstance('Frank', str)

#use of in to check word in the string
my_last = 'Nyamandi will be the best'
print('be' in my_last)
print(len(my_last))

#concatenation and interpolation
first_name = 'Frankline'
second_name = 'Nyamandi'
full_name = first_name + ' ' + second_name
print(full_name)

#interpolation
my_name = 'Nyamandi'
my_age = 18
name_age = f'{my_name} is me and am {my_age} years old'
print(name_age)

#slicing