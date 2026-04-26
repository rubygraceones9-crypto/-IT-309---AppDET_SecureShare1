import pymysql

try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password=''
    )
    with connection.cursor() as cursor:
        cursor.execute("CREATE DATABASE IF NOT EXISTS file_sharing")
    print("Database 'file_sharing' created successfully.")
    connection.close()
except Exception as e:
    print(f"Error: {e}")
