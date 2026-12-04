def domain_name(url):
   if url.startswith("http://"):
       url = url[7:]
   elif url.startswith("https://"):
       url = url[8:]
   if url.startswith("www."):
       url = url[4:]
   return url.split(".")[0]
print(domain_name("http://github.com/carbonfive/raygun"))