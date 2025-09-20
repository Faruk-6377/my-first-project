import requests

url = input("Enter website URL: ")
response = requests.get(url)
import requests

url = input("Enter website URL: ")
response = requests.get(url)
security_headers = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy",
    "Permissions-Policy"
]

print("Security Headers found:")
for header in security_headers:
    if header in response.headers:
        print(f"{header}: {response.headers[header]}")
    else:
        print(f"{header}: Not Present")

