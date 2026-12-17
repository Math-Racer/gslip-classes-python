fees={'Python':2500,'C++':2000,'SQL':1800}
for course,fee in fees.items():
    print(course,fee)
print(fees.keys())
print(fees.values())
print(fees.get('Java','Not offered'))
fees.update({'Python':2700,'Git':1200})
removed=fees.pop('SQL')
print(removed)
del fees['C++']
for course,fee in fees.items():
    print(course,fee)
