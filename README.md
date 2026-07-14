# RAG Ready Postgres Database

The goal of the project is explore user activity data using postres and preparing it for a RAG Pipeline 

## Description
The project is explored in phases, first phase is to generate small mock user activity data to explore and understand postres. Next is to use documents emdeddings and understand database requirement for a RAG pipeline.

### Phase 1:
The data is generated for a mock Saas platform and it is explored to understand user activity. Users perform the following actions which are then logged:
- login
- pageview
- purchase
- logout
- error

User activities are understood by calculating Daily Active User (DAU), WAU and Churn Risk. The sql functions used to calculate the mentioned metrics are logged in expressions.sql.

### Phase 2:
- Understand whether embeddings are necessary, make it necessary and make necessary changes to prepare it for RAG Pipeline.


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

## Next Steps
- Understand if such database
