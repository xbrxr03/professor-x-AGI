def count_occurance(s):
  count=0
  for i in range(len(s)):
    if (s[i]== 's' or s[i+1]=='t' and s[i+2]== 'd'):
      count = count + 1
  return count