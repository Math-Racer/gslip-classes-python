clinic={'name':'Green Clinic','city':'Coimbatore'}
appointments={'A101':{'patient':'Ravi','time':'09:30','status':'Confirmed'},'A102':{'patient':'Nila','time':'10:15','status':'Pending'}}
print(clinic['city'])
print(appointments['A102']['time'])
appointments['A102']['status']='Confirmed'
appointments['A101']['room']=2
for i,record in appointments.items():
    print(i,record)
