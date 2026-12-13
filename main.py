import psycopg2
import os
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

def main():
    conn = None
cursor = None

try:
    # Connect to PostgreSQL database
    conn = psycopg2.connect(
        host="localhost",
        port="5433",
        database="customer_segmentation",
        user="customer_user",
    password=os.environ.get("DB_PASSWORD", "Test1234"),  
    )

    cursor = conn.cursor()

    # Make sure the segment column exists
    cursor.execute("""
        ALTER TABLE customers
        ADD COLUMN IF NOT EXISTS segment VARCHAR(20)
    """)

    # Get customer data directly from database
    cursor.execute("""
        SELECT customer_id, age, annual_income,
               spending_score, purchase_frequency
        FROM customers
        ORDER BY customer_id
    """)

    customers = cursor.fetchall()

    # silhouette_score requires at least 2 clusters and more samples than clusters
    if len(customers) < 3:
        raise ValueError("At least 3 customers are required.")

    # Prepare data for machine learning
    customer_ids = [row[0] for row in customers]
    X = [[float(val) for val in row[1:]] for row in customers]

    # Standardize data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Evaluate cluster counts from 2 up to min(6, len(customers) - 1)
    max_k = min(6, len(customers) - 1)
    best_k = 2
    best_score = -1.0

    print("Evaluating cluster counts with silhouette_score:")
    for k in range(2, max_k + 1):
        candidate_model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10,
        )
        candidate_labels = candidate_model.fit_predict(X_scaled)
        score = silhouette_score(X_scaled, candidate_labels)
        print(f"  k={k}: silhouette_score = {score:.4f}")

        if score > best_score:
            best_score = score
            best_k = k

    print(f"\nBest cluster count: k={best_k} (score={best_score:.4f})")

    # Apply K-Means clustering using best_k
    model = KMeans(
        n_clusters=best_k,
        random_state=42,
        n_init=10,
    )
    clusters = model.fit_predict(X_scaled)

    # Save results in database
    for customer_id, cluster in zip(customer_ids, clusters):
        cursor.execute(
            """
            UPDATE customers
            SET segment = %s
            WHERE customer_id = %s
            """,
            (f"Segment {cluster + 1}", customer_id),
        )

    conn.commit()

    print("\nCustomer segmentation completed successfully!")

    # Display customer segments
    for customer_id, cluster in zip(customer_ids, clusters):
        print(f"Customer {customer_id}: Segment {cluster + 1}")
# Save model evaluation results
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS model_evaluation (
            id SERIAL PRIMARY KEY,
            cluster_count INT,
            silhouette_score FLOAT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        INSERT INTO model_evaluation (cluster_count, silhouette_score)
        VALUES (%s, %s)
    """, (best_k, best_score))

    conn.commit()
    print("Model evaluation saved successfully!")
except Exception as error:
    if conn is not None:
        conn.rollback()

    print("Error:", error)

finally:
    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()
if __name__ == "__main__":
    main() 