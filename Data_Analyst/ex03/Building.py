import psycopg2
import matplotlib.pyplot as plt
import seaborn as sns

conn_string = "host='localhost' dbname='piscineds' user='machouba' password='mysecretpassword' port='5432'"

# Nombre d'achats par client (on garde les clients à moins de 40 achats)
frequency = """
    SELECT user_id, COUNT(*) AS frequency
    FROM customers
    WHERE event_type = 'purchase'
    GROUP BY user_id
    HAVING COUNT(*) < 40;
"""

# Total dépensé par client (on garde les clients à moins de 225 ₳)
monetary = """
    SELECT user_id, SUM(price) AS monetary
    FROM customers
    WHERE event_type = 'purchase'
    GROUP BY user_id
    HAVING SUM(price) < 225;
"""

try:
    conn = psycopg2.connect(conn_string)
    print("Connection successful")
    with conn.cursor() as cursor:
        cursor.execute(frequency)
        data_frequency = cursor.fetchall()
        cursor.execute(monetary)
        data_monetary = cursor.fetchall()
        print("Data fetched successfully")
    conn.close()


    freq = [row[1] for row in data_frequency]
    mony = [float(row[1]) for row in data_monetary]

    sns.set_theme(style="darkgrid")
    fig, ax = plt.subplots(1, 2, figsize=(14, 6))

    # 1. Nombre de clients selon le nombre d'achats
    ax[0].hist(freq, bins=5, color="lightsteelblue", edgecolor="white")
    ax[0].set_xlabel("frequency")
    ax[0].set_ylabel("customers")
    ax[0].set_xticks(range(0, 40, 10))
    ax[0].set_yticks(range(0, 70000, 10000))

    # 2. Nombre de clients selon le montant dépensé (barres de 50 ₳ centrées sur 0, 50, 100...)
    ax[1].hist(mony, bins=range(-25, 250, 50), color="lightsteelblue", edgecolor="white")
    ax[1].set_xlabel("monetary value in ₳")
    ax[1].set_ylabel("customers")
    ax[1].set_xticks(range(0, 250, 50))
    ax[1].set_yticks(range(0, 45000, 5000))

    plt.tight_layout()
    plt.show()
except KeyboardInterrupt:
    print("\rProcess interrupted by user")
except Exception as e:
    print("Error:", e)
