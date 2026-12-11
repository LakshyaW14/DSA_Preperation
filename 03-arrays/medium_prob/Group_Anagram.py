# Group anagram -  given arr of string, group together all strings that are anagram of each other 

# Brute Force - ( Pairwise Comparisson )
# just theoritical - it gives TLE for input constraint n > 10^4

from collections import Counter 

def Group_Anagram_Brute(s: list[str]) -> list[list[str]]:
    n = len(s)
    # bool arr to track which str have been already placed in group  
    visited = [False] * n
    result = []

    for i in range (n):
        if visited[i]:
            continue    # if already placed, skip

        group = [s[i]]
        visited[i] = True
        # Count the frequency of each char - Counter({'e': 1, 'a': 1, 't': 1})
        count_i = Counter(s[i])


        # loop through to find the other anagram of s[i]
        for j in range (i+1, n):
            if (not visited[j] ) and ( len(s[i]) == len(s[j])):
                if count_i == Counter(s[j]):
                    group.append(s[j])
                    visited[j] = True

        result.append(group)
    return result

# TC O(n^2.k) comparing upto n^2 of string, with max len of k
# SC O(n.k) to store grouped output and visited arr 

#-------------------------------------------------------------------------


string = ["eat", "tea", "tan", "ate", "nat", "bat"]

print(Group_Anagram_Brute(string))