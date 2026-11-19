import psycopg2
import matplotlib.pyplot as plt

conn_string = "host='localhost' dbname='piscineds' user='machouba' password='mysecretpassword' port='5432'"
pie_chart = """
    SELECT event_type, COUNT(*) AS pie_chart
    FROM customers
    GROUP BY event_type
    ORDER BY pie_chart DESC;
"""

try:
    conn = psycopg2.connect(conn_string)
    print("Connection successful")
    with conn.cursor() as cursor:
        cursor.execute(pie_chart)
        data = cursor.fetchall()
        print("Fetched data:", data)
    conn.commit()
    if data:
        print("Data fetched successfully")
    else:
        print("No data found")
    cursor.close()
    conn.close()
    plt.pie([row[1] for row in data], labels=[row[0] for row in data], autopct='%1.1f%%')
    plt.title('Pie Chart of Data')
    plt.show()
except KeyboardInterrupt:
    print("\rProcess interrupted by user")
except Exception as e:
    print("Error:", e)
