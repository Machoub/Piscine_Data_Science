import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import seaborn as sns

conn_string = "host='localhost' dbname='piscineds' user='machouba' password='mysecretpassword' port='5432'"

purchase_prices = """
    SELECT price
    FROM customers
    WHERE event_type = 'purchase';
"""

# Panier moyen par utilisateur, calculé pour chaque jour (une valeur par jour)
basket_per_user = """
    SELECT DATE(event_time) AS day, SUM(price) / COUNT(DISTINCT user_id) AS avg_basket
    FROM customers
    WHERE event_type = 'purchase'
    GROUP BY day;
"""

try:
    conn = psycopg2.connect(conn_string)
    print("Connection successful")
    with conn.cursor() as cursor:
        cursor.execute(purchase_prices)
        data_prices = cursor.fetchall()
        cursor.execute(basket_per_user)
        data_baskets = cursor.fetchall()
        print("Data fetched successfully")
    conn.close()

    prices = pd.DataFrame(data_prices, columns=["price"]).astype(float)
    baskets = pd.DataFrame(data_baskets, columns=["day", "avg_basket"])
    baskets["avg_basket"] = baskets["avg_basket"].astype(float)

    pd.set_option("display.float_format", "{:.6f}".format)
    print(prices["price"].describe())

    sns.set_theme(style="darkgrid")

    # 1. Tous les prix, avec les valeurs aberrantes
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=prices["price"], color="gray", flierprops=dict(marker="D"))
    plt.xlabel("price")

    # 2. Zoom sur la boîte (sans les valeurs aberrantes)
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=prices["price"], color="#81C784", showfliers=False)
    plt.xlabel("price")

    # 3. Panier moyen par utilisateur
    plt.figure(figsize=(10, 6))
    sns.boxplot(x=baskets["avg_basket"], color="#6BAED6", flierprops=dict(marker="D"))
    plt.gca().xaxis.set_major_locator(MultipleLocator(2))
    plt.xlabel("average basket price per user")

    plt.show()
except KeyboardInterrupt:
    print("\rProcess interrupted by user")
except Exception as e:
    print("Error:", e)
