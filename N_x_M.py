def iteration(N, result):
    return result + N

def multiply(N, M):
    result = 0
    for i in range(M):
        result = iteration(N, result)
    return result

print(multiply(5, 3))  
print(multiply(7, 4))  
