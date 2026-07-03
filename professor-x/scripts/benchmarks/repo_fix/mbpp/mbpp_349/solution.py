def check(string) :
    p = set(string) 
    s = {'0', '1'} 
    if s == p and p == {'0'} or p == {'1'}: 
        return ("Yes") 
    else : 
        return ("No") 