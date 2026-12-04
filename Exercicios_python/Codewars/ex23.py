def to_underscore(strng: str) -> str:
   strng = str(strng)
   nova_str = ""
   for i in range(0, len(strng)):
       if strng[i].isupper() and i != 0:
           nova_str += "_"
       nova_str += strng[i]
   return nova_str.lower()
print(to_underscore(5))