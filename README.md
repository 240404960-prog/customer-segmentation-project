Customer Segmentation Project

Project Description

This project focuses on customer segmentation using the K-Means machine learning algorithm.

Customer data is retrieved from a PostgreSQL database and grouped according to age, annual income, spending score, and purchase frequency.

Technologies Used

• Python
• PostgreSQL
• Docker
• Scikit-learn
• Pandas
• Matplotlib
• Psycopg2

Project Features

• Retrieve customer data from PostgreSQL.
• Preprocess data using StandardScaler.
• Apply the K-Means clustering algorithm.
• Evaluate the model using Silhouette Score.
• Save customer segments in the database.
• Save model evaluation results in PostgreSQL.
• Generate charts to visualize customer segments.

Project Structure

customer-segmentation-project/
│
├── .gitignore
├── README.md
├── customer_segmentation.sql
├── docker-compose.yml
├── main.py
├── visualize.py
├── requirements.txt
├── segment_counts.png
├── segment_income.png
├── segment_spending.png
└── system_architecture.png

Project Files

• main.py: Retrieves customer data from PostgreSQL, applies K-Means clustering, evaluates the model, and saves the results.
• visualize.py: Generates charts to visualize customer segments.
• customer_segmentation.sql: Contains the database backup.
• docker-compose.yml: Configures the PostgreSQL Docker container.
• requirements.txt: Lists the Python dependencies.
• system_architecture.png: Shows the system architecture and data flow.
• segment_counts.png: Shows the number of customers in each segment.
• segment_income.png: Shows the average annual income per segment.
• segment_spending.png: Shows the average spending score per segment.

How to Run the Project

1. Start PostgreSQL

docker compose up -d

2. Install Dependencies

pip install -r requirements.txt

3. Run the Machine Learning Model

python main.py

4. Generate Visualizations

python visualize.py

Database

The project uses PostgreSQL and includes two main tables:

• customers
• model_evaluation

Machine Learning

The K-Means algorithm is used to group customers into segments.

The Silhouette Score is used to evaluate the clustering quality.

Visualizations

The project generates three charts:

• Customer count per segment.
• Average annual income per segment.
• Average spending score per segment.
