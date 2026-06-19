def Stokeprices(arr):
    n = len(arr)
    profit = 0

    for i in range (n-1):
        for j in range (i+1,n):
            profit = max(profit,arr[i]-arr[j])
    return profit
price = [10,9,7,1,5,6,3]
result = Stokeprices(price)
print(result)