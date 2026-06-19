def TwoSum(arr,x):
    seen =set()
    for num in arr:
        if x-num  in seen:
            return True
        else:
            seen.add(num)
    return False  
arr = [1,4,6,3,9,7]
x =3
result = TwoSum(arr,x)
print(result)