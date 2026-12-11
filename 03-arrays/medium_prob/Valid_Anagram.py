# Valid Anagram - if one string is a rearranged version of another using exact char 

# Brute Force - ( Char by char matching )

def Valid_Anagram_Brute(s:str, t :str) -> bool:
    # Edge case 
    if len(s) != len(t):
        return False
    
    # Convert str to list 
    t_char = list(t)

    # loop through s string 
    for ch in s:
        found = False

        for i in range(len(t_char)):
            if ch == t_char[i]:
                # Mark char as used 
                t_char[i] = None
                found = True
                break 
        if not found:
            return False

    return True

# Tc O(N^2) nested loops search through t for every char in s  
# SC O(n) needed to store a mutable copy of t or a visted array 

#--------------------------------------------------------------------

# Better Approach ( Sorting)

def Valid_Anagram_Better(s:str, t:str) -> bool:
    # Edge Case 
    if len(s) != len(t):
        return False

    return sorted(s) == sorted(t)

# TC O(nlogn) dominated by sorting 
# SC O(1) or O(n) depends on sorting algorithm where it is in place or creates new char array
# 
# -------------------------------------------------------------------------

# Optimal Approach ( hashing )

# when charset is fixed a -z
def isAnagram_optimal1(s:str, t:str)-> bool:
    if len(s) != len(t):
        return False

    count = [0] * 26

    # Loop through any string 
    for i in range (len(s)):
        count[ord(s[i]) - ord('a')] += 1    # Increment 
        count[ ord(t[i]) - ord('a')] -= 1   # Decrement 

    for val in count :
        if val != 0:
            return False
    return True


# TC O(n) 
# Sc O(1) fixed array 


# When charset is unicode or any char 

def isAnagram_optimal2(s:str, t:str)-> bool:
    if len(s) != len(t):
        return False

    count = {}

    for ch in s :
        count [ch] = count.get(ch, 0) + 1

    for ch in t :
        if ( ch not in count ) or (count[ch] == 0) :
            return False
        count[ch] -= 1

    return True
# from collection import counter  
# return counter(s) == counter(t) 

# TC O(n)
# SC O(k) where k is the number of char 


#----------------------------------------------------



s ="anagram"
t = "nagaram"
p = " car"
print(Valid_Anagram_Brute(s,p)) 
print(Valid_Anagram_Better(s,t)) 

print(isAnagram_optimal2(s,t))