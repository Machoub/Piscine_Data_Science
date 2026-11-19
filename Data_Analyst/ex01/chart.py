import psycopg2
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

conn_string = "host='localhost' dbname='piscineds' user='machouba' password='mysecretpassword' port='5432'"
period = "event_type = 'purchase' AND event_time >= '2022-10-01' AND event_time < '2023-03-01'"

customers_per_day = f"""
    SELECT DATE(event_time) AS day, COUNT(DISTINCT user_id) AS customers
    FROM customers
    WHERE {period}
    GROUP BY day
    ORDER BY day;
"""

sales_per_month = f"""
    SELECT DATE_TRUNC('month', event_time) AS month, SUM(price) / 1000000 AS sales
    FROM customers
    WHERE {period}
    GROUP BY month
    ORDER BY month;
"""

spend_per_customer = f"""
    SELECT DATE(event_time) AS day, SUM(price) / COUNT(DISTINCT user_id) AS average
    FROM customers
    WHERE {period}
    GROUP BY day
    ORDER BY day;
"""

try:
    conn = psycopg2.connect(conn_string)
    print("Connection successful")
    with conn.cursor() as cursor:
        cursor.execute(customers_per_day)
        data_customers = cursor.fetchall()
        cursor.execute(sales_per_month)
        data_sales = cursor.fetchall()
        cursor.execute(spend_per_customer)
        data_spend = cursor.fetchall()
        print("Data fetched successfully")
    conn.close()

    sns.set_theme(style="darkgrid")

    # 1. Nombre de clients par jour
    days, customers = zip(*data_customers)
    plt.figure(figsize=(10, 6))
    plt.plot(days, customers)
    plt.ylabel("Number of customers")
    plt.gca().xaxis.set_major_locator(mdates.MonthLocator())
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    plt.xlim(days[0], days[-1])

    # 2. Ventes totales par mois
    months = [row[0].strftime("%b") for row in data_sales]
    sales = [float(row[1]) for row in data_sales]
    plt.figure(figsize=(10, 6))
    plt.bar(months, sales, color="lightsteelblue")
    plt.xlabel("month")
    plt.ylabel("total sales in million of ₳")

    # 3. Dépense moyenne par client et par jour
    days, average = zip(*data_spend)
    average = [float(a) for a in average]
    plt.figure(figsize=(10, 6))
    plt.fill_between(days, average, color="lightsteelblue")
    plt.ylabel("average spend/customers in ₳")
    plt.gca().xaxis.set_major_locator(mdates.MonthLocator())
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    plt.xlim(days[0], days[-1])
    plt.ylim(0)

    plt.show()
except KeyboardInterrupt:
    print("\rProcess interrupted by user")
except Exception as e:
    print("Error:", e)
