def Z_algo(S):
    n = len(S)
    LCP = [0]*n
    i = 1
    j = 0
    c = 0
    for i in range(1, n):
        if i+LCP[i-c] < c+LCP[c]:
            LCP[i] = LCP[i-c]
        else:
            j = max(0, c+LCP[c]-i)
            while i+j < n and S[j] == S[i+j]: j+=1
            LCP[i] = j
            c = i
    LCP[0] = n
    return LCP

def resolve():
    N = int(input())
    S = input()

    ans = 0
    for i in range(N):
        LCP = Z_algo(S[i:])
        for j, l in enumerate(LCP):
            tmp = min(l, j)
            ans = max(ans, tmp)
    print(ans)


if __name__ == "__main__":
    resolve()
