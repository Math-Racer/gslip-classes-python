stock={'marker':8,'notebook':12,'ruler':5,'folder':4}
print(stock.keys())
print(stock.values())
stock.update({'marker':10,'eraser':6})
print(stock.get('stapler',0))
print('Removed:',stock.pop('ruler'))
del stock['folder']
total=0
count=0
for item,qty in stock.items():
    print(item,qty)
    total+=qty
    if qty<10:
        count+=1
print('Total quantity:',total)
print('Items below 10:',count)
