#Input: s = "anagram", t = "nagaram"

def is_anagram(s, t):
    sMap={} 
    tMap={}    

    for i,n in enumerate(s):
        if n in sMap:
            sMap[n]+=1
        else:
            sMap[n]=1

    for i,n in enumerate(t):
        if n in tMap:
            tMap[n]+=1
        else:
            tMap[n]=1

    return sMap == tMap 

#Best Solution--To Practice
# if __name__ == "__main__":
#     s = "anagram"
#     t = "nagaram"
#     print("Strings:", s, t )
#     print(is_anagram(s, t))  # Output: True

#     s = "rat"
#     t = "car"
#     print("Strings:", s, t )
#     print(is_anagram(s, t))  # Output: False      

# def is_anagram(s, t):
#     if len(s) != len(t):
#         return False

#     count = {}

#     # Single loop using the length of the strings
#     for i in range(len(s)):
#         # Increment for s, Decrement for t
#         count[s[i]] = count.get(s[i], 0) + 1
#         count[t[i]] = count.get(t[i], 0) - 1

#     # Check if all balances are back to zero
#     for val in count.values():
#         if val != 0:
#             return False
            
#     return True

