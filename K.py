def Selection_sort(L):
    #minimum = L[0]
    """for i in range(len(L)):
        if minimum>L[i]:
            minimum = L[i]
            L[i],L[0] = L[0],L[i]"""
    for j in range(0,len(L)):
        for k in range(j,len(L)):
            if L[j]>L[k]:
                L[k],L[j] = L[j],L[k]
    return L

L = [4,7,21,9,24,9,3,1,5,6,8,2,10]
Selection_sort(L)
print(L)