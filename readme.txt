Module 1 Mini project
Project Title: "Customer Data Processing System"

Project Objective
    Build a simple pipeline to :
        Read raw data (CSV/JSON)
        Understand data types
        Process using basic Tools
        Store and manage using Linux
        Track using Git

Real-World Scenario
    Imagine a company like:
        Amazon
        Flipkart

    They receive:
        Customer data
        Order data

    Your job:
        Prepare data for analysis.


Step 1: Project Setup
    Create Project Folder
        Open Terminal:
            mkdir data_project
            cd data_project    

        
        Create Virtual Environment: python -m venv venv    
        Activate the VENV : .\venv\Scripts\activate
        Install pandas library: pip install pandas

        Create Structure
            mkdir raw_data processed_data scripts

            ls

Step 2: Create Data Files
    Create CSV File
        touch raw_data/customer.csv
            id,name,city
            1,Rahul,Pune
            2,Amit,Mumbai
            3,Neha,Delhi

    Craete JSON File
        touch raw_data/orders.json
        [
            {"order_id":1,"amount":300},
            {"order_id":2,"amount":700}
        ]

Step 3: Understand Data
    Identify
        CSV -> Structured
        JSON -> Semi-Structured

    Which format is easier to query ?
        CSV    

Step 4: Process Data
    touch scripts/process.py
        import pandas as pd

        # Read CSV
        df = pd.read_csv('../raw_data/customers.csv')

        # Filter data
        filtered = df[df['city'] == 'Pune']

        # Save processed file
        filtered.to_csv('../processed_data/output.csv', index=False)

        print("Data processed successfully!")

    Run:
        python scripts\process.py        

    output.csv:
        id,name,city
        1,Rahul,Pune

Step 5: Check output
    cat processed_data/output.csv


Step 6: Use Git

Once: 
    git config --global user.name "itnewcon"
    git config --global user.email "kcc.vishal@gmail.com"

git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/itnewcon/project.git
git push -u origin main