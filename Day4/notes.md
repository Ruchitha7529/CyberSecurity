1.USER AND PERMISSION:
 - Every system has users which has OS 
 - Updation is strong
 -  OS always demands admin permission to run any software from external entity.
  
2.USER MANAGEMENT:
 - Includes admin control over te guest access.
 - Guest connot delte any files and folder of admin 
 - Malware can run with permission of admin
  
Key components:
1. Creating user Property.
2. Giving correct permission.
3. Principal of least privilege - give access to minimal permission.
   EXAMPLE: Working of NTFS(New Technology File System)-user only can access the file system 
4. Avoidng Unecessary Admin access.

# FILE SYSTEM SECURITY AND AUDITING:

The file system of OS source important or needed data for the user.
1. Password files
2. Previliged Data 
3. Program and .exe file
4. Database

A. File should have correct permissions
- who can read it
- who can modify it 
- who can execute
  
B.Sensitive Files should be protected
1. Password files
2. Configuration files
3. Database backups

C.Only admins can Modify Criticla Settings
1. Settings should have proper Dscription 
2. System settings should be accessed after displaying the warning applet
   
D.Logs Tracking
1. Tracking who accessed the file 
2. when it occured.
3. Whether it was successful or failed.
4. Number of attempts made. This will help us to detect attacks:Insider adn ivestigation also it detects suspicious activities
