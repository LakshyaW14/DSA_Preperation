# Group anagram -  given arr of string, group together all strings that are anagram of each other 

# Brute Force - ( Pairwise Comparisson )
# just theoritical - it gives TLE for input constraint n > 10^4

from collections import Counter 
from collections import defaultdict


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
# better sol - ( sorting Each string as hashmap key )

# key = sorted string and value = original string

# Two strings are anangram if and only if their sorted versions are identical 

def Group_Anagram_better(string: list[str])-> list[list[str]]:
    n = len(string)
    anagram_map = defaultdict(list)

    for s in string:
        sorted_key = "".join(sorted(s))

        anagram_map[sorted_key].append(s)

    return list(anagram_map.values())


# TC O(n.klogk) sort n strings, and sorting each str of len k takes klogk
# SC O(n.k) storing all strings  and their sorted keys  

#----------------------------------------------------------------------

# optimal sol - using char tuple as hashmap key 

# key = tuple of 26 counts and val = original strings 

def Group_anagram_optimal(string:list[str]):

    anagram_map = defaultdict(list)

    for s in string:
        count = [0] * 26
        for ch in s:
            count[ ord(ch) - ord('a')] += 1

        # Convert list to tuple hashkey
        anagram_map[tuple(count)].append(s)

    return list(anagram_map.values())

# Tc O(n.k) iterating over n strings of length k without sorting 
# Sc O(n.k) storing all keys and their 26 int key in hashmap 


#------------------------------------------------------------------


string = ["eat", "tea", "tan", "ate", "nat", "bat"]

# print(Group_Anagram_Brute(string))
print(Group_Anagram_better(string))
print(Group_anagram_optimal(string))
