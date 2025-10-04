# Empty dictionary
d = {}
print(type(d))
marks = {
    'Saad' : 34,
    'Hamza' : 87,
    'Tayyab' : 99,
    # 'list'  : [34,45,'asdf']
    'key' : 'value'
}
# print(marks)
# print(marks.items())
# print(marks.keys())
# print(marks.values)
# marks.update({'Saad': 99})
# print(marks.get('hamid')) # gives none
# print(marks['Saad']) # gives error
# print(marks)
# print(marks.pop('Saad'))
# print(marks)
print(marks.popitem())
print(marks)