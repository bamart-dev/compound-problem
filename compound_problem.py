# https://github.com/Ada-Interview-Practice/pc-compound-problem
# Write a function that returns True if a given string can be seperated into
#  words from a given set of vocab, otherwise False.

def segmentable(s, vocab_list):
    n = len(s)

    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in vocab_list:
                dp[i] = True
                break

    return dp[n]

# TEST CASES:
# Case 1
s = "softwareengineer"
vocab_list = {"engineer", "software", "adie"}
print(segmentable(s, vocab_list))  # True

# Case 2
s = "adiessupportingadies"
vocab_list = {"adies", "supporting"}
print(segmentable(s, vocab_list))  # True

# Case 3
s = "friendsandenemies"
vocab_list = {"friends", "sand", "enemies", "end"}
print(segmentable(s, vocab_list))  # False
