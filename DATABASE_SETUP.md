\# Database Setup Guide



\## 1. Introduction

This document explains the database configuration required for the Recruitment and Placement Management System.



\## 2. Database Requirements

\- MySQL Server

\- MySQL database named `recruitment\_placement\_db`

\- Python MySQL connector



\## 3. Create the Database



Open MySQL and execute:



```sql

create database recruitment\_placement\_db;

```



Select the database:



```sql

use recruitment\_placement\_db;

```



\## 4. Configure Database Connection



Open the database connection file:



`database/db\_connection.py`



Configure the following connection details according to your MySQL installation:



\- Host: localhost

\- User: Your MySQL username

\- Password: Your MySQL password

\- Database: recruitment\_placement\_db



Do not share your actual database password publicly.



\## 5. Install MySQL Connector



Run this command in your project terminal:



```bash

pip install mysql-connector-python

```



\## 6. Test Database Connection



Run the database connection test:



```bash

python test\_connection.py

```



Check the output to confirm whether the database connection is successful.



\## 7. Run the Application



After configuring the database connection, activate your virtual environment and run:



```bash

python main.py

```



\## 8. Important Note



Ensure that MySQL Server is running and the database connection details are correct before starting the application.

