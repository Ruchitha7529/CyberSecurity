# Web Application Security 
  Accessing or hijacking of website,portal and API are common.
## Secure API key 
- Avoid sharing API-key
- Can also access Your database

## Web Security scanner
Example: -Nikto,Nessus

## Tasks by Nikto:
- Testing input fields
- Checking header
- Detecting error messages
- Searching risky points 

## Vulnerability 

1. SQL Injection(SQLi): Adding the SQL query inside the input section
- When user input is not validated , attackers inject SQL commands into the query.
2. XSS (Cross Site Scripting)
 - It can steal data or tokens
 - Can change Design and content 
 - Perform actions as the user.
3. Missing Security Headers
 - Should always send HTTPS apart from HTTP
 - The HTTP transimits data in plain text.
 - 