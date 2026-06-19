def prduct(arr):
     n = len(arr)
     res = [] 
     for i in range (n):
          prod = 1
          for j in range (n):
               if i!=j:
                 prod  *= arr[j]
          res.append(prod)
     return res               

arr =  [10,3,5,7,9,4]
print(prduct(arr))