A=[[1,2],[3,4]]

B=[[2,0],[1,2]]

def produit_matrices(A,B):
    n=len(A)
    p=len(A[0])
    m=len(B[0])
    C=[[0 for j in range(m)] for i in range(n)]
    for i in range(n):
        for j in range(m):
            for k in range(p):
                C[i][j] += A[i][k] * B[k][j]
    return C

C=produit_matrices(A,B)
for ligne in C:
    print(ligne)