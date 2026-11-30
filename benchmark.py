from main import sort_parcels, knapsack, dijkstra, nearest_neighbor_tour, GRAPH
from time import perf_counter
import random, csv

def benchmark():
    rows=[]
    for n in (6,50,100,200,400):
        data=[{'id':f'X{i}','destination':'A','weight':random.randint(1,10),'value':random.randint(10,500),'deadline':random.randint(1,100),'priority':random.randint(1,5)} for i in range(n)]
        t=perf_counter(); sort_parcels(data); sort_t=perf_counter()-t
        capacity=50
        t=perf_counter(); knapsack(data,capacity); dp_t=perf_counter()-t
        t=perf_counter(); dijkstra(GRAPH,'Warehouse'); dij_t=perf_counter()-t
        t=perf_counter(); nearest_neighbor_tour(GRAPH); nn_t=perf_counter()-t
        rows.append([n,sort_t,dp_t,dij_t,nn_t])
    with open('results/runtime.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['Parcel count','Sorting seconds','Knapsack seconds','Dijkstra seconds','Nearest-neighbor TSP seconds']); w.writerows(rows)
    print('Benchmark saved to results/runtime.csv')
    for row in rows: print(row)
if __name__=='__main__': benchmark()
