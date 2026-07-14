# POSTGresQL Exploration with Activity Logging System

The goal of the project is to learn basic to advanced sql with a mock user logging data. 

## Description

The data is generated for a mock Saas platform and it is explored to understand user activity. Users perform the following actions which are then logged:
- login
- pageview
- purchase
- logout
- error

## Getting Started

### Dependencies

* This project has been developed with python 3.14.5
* PgAdmin4 and postgresql 18.3 has been used for data exploration

### Installing
1. Create a virtual environment
`python -m venv .env`
2. Install the dependencies
`pip install requirements.txt`

### Executing program
1. Run the generate_fake_data.py to get 3 csv files - users.csv, sessions.csv, logs.csv
2. Use the sql expressions from expressions.sql to create the 3 tables - users, sessions, logs
3. Load the csv files into the appropriate table.
4. Use the sql expressions in the expressions.sql file to perform the exploration


