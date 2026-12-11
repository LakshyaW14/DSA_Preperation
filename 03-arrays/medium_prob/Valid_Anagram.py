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


s ="anagram"
t = "nagaram"
p = " car"
print(Valid_Anagram_Brute(s,p)) 
print(Valid_Anagram_Better(s,t)) 

