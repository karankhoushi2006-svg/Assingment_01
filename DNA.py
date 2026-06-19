t = int(input())
while (t!=0):
    n = int(input())
    s = input()
    z = ""
    for j in range (0,n,2):
        if (s[j]+s[j+1] == "00"):
            z+="A"
        elif (s[j]+s[j+1] == "10"):
            z+="C"
        elif (s[j]+s[j+1] == "01"):
            z+="T"
        else:
            z+="G"
    print(z)
    t-=1
