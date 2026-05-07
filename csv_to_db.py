import psycopg2
import csv

try:
    # 1. Connection
    connection = psycopg2.connect(
        user="postgres",
        password="YOUR_PASSWORD",
        host="localhost",
        port="5432",
        database="academic_db"
    )
    cursor = connection.cursor()

    # 2. Open and Read the CSV
    with open('university_data.csv', mode='r') as file:
        csv_data = csv.DictReader(file)
        
        for row in csv_data:
            # 3. Insert each row from the CSV into the DB
            cursor.execute(
                "INSERT INTO semester_projects (project_name, subject, due_date) VALUES (%s, %s, %s)",
                (row['project_name'], row['subject'], row['due_date'])
            )

    connection.commit()
    print("Success: All projects from CSV have been loaded into the database!")

except Exception as error:
    print(f"Error: {error}")

finally:
    if connection:
        cursor.close()
        connection.close()