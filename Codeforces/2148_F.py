# URL: https://codeforces.com/problemset/problem/2148/F
t = int(input())

for _ in range(t):
    n = int(input())
    
    # Le os valores
    # Remove o primeiro item por ser o tamanho do input
    arr = []
    for _ in range(n):
        arr.append(list(map(int, input().split()))[1:])
    
    arr.sort(key=lambda x: -len(x))
    
    res = []
    while arr:
        cur = min(arr)
        res += cur
        
        # Remove os com tamanho menor que o atual -> não são usados
        # Por isso ordenamos em forma decrescente antes
        while arr and len(arr[-1]) <= len(cur):
            arr.pop()
        
        # Revemos os elementos a esquerda -> já estão cobertos embaixo
        for i in range(len(arr)):
            arr[i] = arr[i][len(cur):]
    
    print(*res)