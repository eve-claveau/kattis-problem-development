# An updated TLE solution, since it was too easy to turn the previous one into an accepted solution.  
N, R = map(int, input().split())
run_segments = list(map(int, input().split()))


# Slow solution: suboptimal DP O(N^2*R)
# the DP uses an inefficient transition: dp[k][i] = load(i) + max(dp[k-1][j] for j in range 0 to i-2)
# The answer is correct, but it runs too slow -> TLE on large inputs

m = N - 1
pair_loads = [2 * run_segments[i] * run_segments[i + 1] - abs(run_segments[i] - run_segments[i + 1]) for i in range(m)]
NEG_INF = -(10**18)
dp = [[NEG_INF] * m for _ in range(R + 1)]
# dp[k][i] is the max training load using exactly k runs where kth run is the pair i 
for i in range(m):
    dp[1][i] = pair_loads[i]

for k in range(2, R + 1):
    for i in range(2 * (k - 1), m):
        best_prev = NEG_INF
        for j in range(2 * (k - 2), i - 1):
            if dp[k - 1][j] > best_prev:
                best_prev = dp[k - 1][j]
        if best_prev > NEG_INF // 2:
            dp[k][i] = pair_loads[i] + best_prev
            
print(max(dp[R]))

