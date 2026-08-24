def two_sum(coins, target):
    for i in range(len(coins)):
        for j in range (i + 1 ,len(coins)):
            if coins[i] + coins[j] == target :
                return [i,j]
    return[]