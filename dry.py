s = [[1,2,3],[4,5,6]]
current = 0
for  row in  (s): 
    current = max(current,sum(row))
    # mex = max(current)
print(current)