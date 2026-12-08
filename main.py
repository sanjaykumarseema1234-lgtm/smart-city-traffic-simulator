#nodes = points,user
#edge weight = connection weight between two nodes 
#a = house
#b,c = shop(1,2)
#f,d = hospital,playground
#g,e = bridge,school

from collections import defaultdict
a = 'house'
g,d= 'bridge','park'
e,f = 'school' ,'hospital'
b,c = 'shop1','shop2'

edges = [
    (a,g,8),(g,e,7),
    (a,b,2),(b,c,1),
    (c,e,9),(a,f,3),
    (f,d,2),(d,e,9),
    (g,c,6)

]

graphs = defaultdict(list)
for start,end,weight in edges:
    graphs[start].append((end,weight))
    graphs[end].append((start,weight))

print(graphs)

