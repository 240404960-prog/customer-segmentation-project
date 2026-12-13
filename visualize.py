import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import os 
def main():
    conn = None

    try:
        conn = psycopg2.connect(
            host="localhost",
            port="5433",
            database="customer_segmentation",
            user="customer_user",
          password=os.environ["DB_PASSWORD"] 
        )

        query = """
            SELECT
                segment,
                COUNT(*) AS customer_count,
                AVG(annual_income) AS avg_income,
                AVG(spending_score) AS avg_spending
            FROM customers
            GROUP BY segment
            ORDER BY segment;
        """

        df = pd.read_sql_query(query, conn)

        if df.empty:
            print("No customer data found.")
            return

        print("Customer segment summary:")
        print(df.to_string(index=False))

        df.plot(
            x="segment",
            y="customer_count",
            kind="bar",
            legend=False,
            title="Number of Customers in Each Segment"
        )
        plt.ylabel("Number of Customers")
        plt.tight_layout()
        plt.savefig("segment_counts.png")
        plt.show()

        df.plot(
            x="segment",
            y="avg_income",
            kind="bar",
            legend=False,
            title="Average Annual Income by Segment"
        )
        plt.ylabel("Average Annual Income")
        plt.tight_layout()
        plt.savefig("segment_income.png")
        plt.show()

        df.plot(
            x="segment",
            y="avg_spending",
            kind="bar",
            legend=False,
            title="Average Spending Score by Segment"
        )
        plt.ylabel("Average Spending Score")
        plt.tight_layout()
        plt.savefig("segment_spending.png")
        plt.show()

        print("Charts created successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        if conn is not None:
            conn.close()
if __name__ == "__main__":
     main()