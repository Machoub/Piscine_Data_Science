import psycopg2
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

conn_string = "host='localhost' dbname='piscineds' user='machouba' password='mysecretpassword' port='5432'"

# RFM par client : jours depuis le dernier achat, nombre d'achats, total dépensé
rfm = """
    SELECT
        (SELECT MAX(event_time) FROM customers WHERE event_type = 'purchase')::date
            - MAX(event_time)::date AS recency,
        COUNT(*) AS frequency,
        SUM(price)::float AS monetary
    FROM customers
    WHERE event_type = 'purchase'
    GROUP BY user_id;
"""

try:
    conn = psycopg2.connect(conn_string)
    print("Connection successful")
    with conn.cursor() as cursor:
        cursor.execute(rfm)
        data = cursor.fetchall()
        print("Data fetched successfully")
    conn.close()

    data_scaled = StandardScaler().fit_transform(data)

    ks = []
    for k in range(1, 11):
        km = KMeans(n_clusters=k,n_init=10 ,random_state=42)
        km.fit(data_scaled)
        ks.append(km.inertia_)

    # print("Inertia values for different cluster counts:", ks)

    sns.set_theme(style="darkgrid")
    plt.plot(range(1, 11), ks)
    plt.xlabel("Number of clusters")
    plt.title("The Elbow Method")
    plt.show()

except KeyboardInterrupt:
    print("Error: Process interrupted by user.")
except Exception as e:
    print("Error:", e)