import psycopg2

# 1. Connect to your database
try:
    connection = psycopg2.connect(
        user="postgres",
        password="YOUR_PASSWORD_HERE", # Use the password you set during install
        host="localhost",
        port="5432",
        database="academic_db"
    )
    cursor = connection.cursor()
    
    # 2. Define your data (Imagine this coming from a website or CSV)
    new_project = ('Python Automation', 'Data Engineering', '2026-05-30')
    
    # 3. Write the SQL query with placeholders (%s) for security
    insert_query = """INSERT INTO semester_projects (project_name, subject, due_date) 
                      VALUES (%s, %s, %s)"""
    
    cursor.execute(insert_query, new_project)
    connection.commit()
    
    print("Success: Project added via Python!")

except Exception as error:
    print(f"Error: {error}")

finally:
    if connection:
        cursor.close()
        connection.close()