



















import requests  
url = input("Enter website URL: ")  
response = requests.get(url)  
print("Headers:")  
for key, value in response.headers.items():  
  print(f"{key}: {value}")
