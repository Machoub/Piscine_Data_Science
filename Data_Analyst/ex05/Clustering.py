import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


conn_string = "host='localhost' dbname='piscineds' user='machouba' password='mysecretpassword' port='5432'"

rfm = """
    SELECT
        user_id,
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

    df = pd.DataFrame(data, columns=['user_id', 'recency', 'frequency', 'monetary'])
    print("DataFrame created successfully")

    std_scaler = StandardScaler()
    data_for_clustering = std_scaler.fit_transform(df[['recency', 'frequency', 'monetary']])
    print("Data standardized successfully")

    num_clusters = 4
    km = KMeans(n_clusters=num_clusters,n_init=10 ,random_state=42)
    clusters = km.fit_predict(data_for_clustering)
    print("KMeans model fitted successfully")

    df['cluster'] = clusters

    centroids = km.cluster_centers_

    centroids_original = std_scaler.inverse_transform(centroids)

    dict_centroids = {}
    for i in range(num_clusters):
        if centroids[i][0] > 0:
            dict_centroids[i] = "Inactifs"
        elif centroids[i][1] <= 0:
            dict_centroids[i] = "Nouveaux clients"
        elif centroids[i][2] > 3:
            dict_centroids[i] = "Fidèles gold"
        else:
            dict_centroids[i] = "Fidèles silver"

    df['cluster_label'] = df['cluster'].map(dict_centroids)

    # Une couleur fixe par segment, à réutiliser dans tous les graphiques
    colors = {
        "Inactifs": "#898781",
        "Nouveaux clients": "#1BAF7A",
        "Fidèles silver": "#2A78D6",
        "Fidèles gold": "#EB6834",
    }

    # 1. Nombre de clients par segment (value_counts trie du plus grand au plus petit)
    counts = df['cluster_label'].value_counts()
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(counts.index, counts.values, color=[colors[name] for name in counts.index])
    ax.bar_label(bars, padding=5)
    ax.invert_yaxis()
    ax.set_title("Nombre de clients par segment")
    ax.set_xlabel("Nombre de clients")
    ax.grid(axis="x", alpha=0.3)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.show()

    # 2. Le portrait de chaque segment : une bulle placée selon sa récence et sa fréquence médianes,
    # sa taille = le nombre de clients, son étiquette = la dépense moyenne.
    profile = df.groupby('cluster_label').agg(
        recency=('recency', 'median'),
        frequency=('frequency', 'median'),
        monetary=('monetary', 'mean'),
        clients=('user_id', 'count'),
    )
    profile['recency_months'] = profile['recency'] / 30.4
    print(profile.round(1))

    fig, ax = plt.subplots(figsize=(10, 6))
    for name, row in profile.iterrows():
        size = row['clients'] / 20
        radius = (size / 3.14) ** 0.5
        ax.scatter(row['recency_months'], row['frequency'], s=size, color=colors[name],
                   alpha=0.8, edgecolor="white", linewidth=2, zorder=3)
        # Étiquette à droite de la bulle, sauf pour les bulles trop à droite du graphique
        left = row['recency_months'] > 2.5
        ax.annotate(f"{name}\nmoyenne ≈ {row['monetary']:.0f} ₳",
                    (row['recency_months'], row['frequency']),
                    xytext=(-(radius + 8) if left else radius + 8, 0), textcoords="offset points",
                    ha="right" if left else "left", va="center")
    ax.set_xlim(0, 4)
    ax.set_ylim(-20, 130)
    ax.set_yticks(range(0, 126, 25))
    ax.set_title("Récence et fréquence médianes de chaque segment")
    ax.set_xlabel("Récence médiane (mois depuis le dernier achat)")
    ax.set_ylabel("Fréquence médiane (articles achetés)")
    ax.grid(alpha=0.3)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.show()

except KeyboardInterrupt:
    print("Error: Process interrupted by user.")
except Exception as e:
    print("Error:", e)