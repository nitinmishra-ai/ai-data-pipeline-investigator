import pandas as pd 
from pathlib import Path

def generate_orders_data():
    data = {
        "order_id": [101, 102, 103, 104, 105],
        "customer": ["Nitin", "Mayank", "Harsh", "Harshit", "Piyush"],
        "product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone"],
        "price": [50000, 20000, 15000, 60000, 25000],
        "quantity": [1, 2, 1, 1, 3]
    }

    df = pd.DataFrame(data)

    data_dir = Path("data")

    data_dir.mkdir(exist_ok=True)

    file_path = data_dir / "orders.csv"
    df.to_csv(file_path, index=False)

    print(f"Dataset generated successfully: {file_path}")

    return file_path

if __name__ == "__main__":
    generate_orders_data()

