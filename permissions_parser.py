url = input("Enter website URL: ")
import requests
response = requests.get(url)
if "Permissions-Policy" in response.headers:
    print("Permissions-Policy features:")
    print(response.headers["Permissions-Policy"])
else:
    print("Permissions-Policy header not found.")

