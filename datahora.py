import datetime

'''agora = datetime.datetime.now()
print(agora) #output: data hora.microssegundos'''

data = datetime.datetime(2026, 3, 21, 16, 45, 00)
#print(data) #output: data hora segundos

ano = data.year
#print(ano) output: ano

novaData = data + datetime.timedelta(days=7)
#print(novaData) output: data hora

