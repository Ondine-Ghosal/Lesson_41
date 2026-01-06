x = [[8, 2],
     [4, 1]]

y = [[3, 8],
     [9, 15]]

ans = [[0, 0],
       [0, 0]]

for i in range(len(x)):
    for j in range(len(y[0])):
        for k in range(len(y)):
            ans[i][j] += x[i][k] * y[k][j]

for r in ans:
    print(r)