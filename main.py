import csv

# ------------------ Sales Manager Class ------------------
class SalesManager:
    def __init__(self, filename):
        self.filename = filename

    # Add new sale
    def add_sale(self, date, product, quantity, price):
        try:
            with open(self.filename, 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([date, product, quantity, price])
            print(" Sale added successfully!")
        except:
            print(" Error while adding sale!")

    # View all sales
    def read_sales(self):
        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                print("\n📄 All Sales Records:")
                for row in reader:
                    print(row)
        except:
            print("Error reading file!")

    # Total Revenue
    def total_revenue(self):
        total = 0
        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        total += int(row['quantity']) * float(row['price'])
                    except:
                        print("⚠️ Skipping invalid row:", row)
            print(" Total Revenue:", total)
        except:
            print(" Error calculating revenue!")

    # Best Selling Product
    def best_selling_product(self):
        product_count = {}

        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        product = row['product']
                        quantity = int(row['quantity'])

                        if product in product_count:
                            product_count[product] += quantity
                        else:
                            product_count[product] = quantity
                    except:
                        print(" Skipping invalid row:", row)

            if product_count:
                best_product = max(product_count, key=product_count.get)
                print(" Best Selling Product:", best_product)
            else:
                print("No valid data available!")

        except:
            print(" Error processing data!")

    # Sales Summary
    def sales_summary(self):
        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                print("\n Sales Summary:")
                for row in reader:
                    try:
                        total = int(row['quantity']) * float(row['price'])
                        print(f"{row['product']} - Qty: {row['quantity']} - Total: {total}")
                    except:
                        print(" Skipping invalid row:", row)
        except:
            print("Error reading file!")

# ------------------ Main Program ------------------
def main():
    manager = SalesManager("sales.csv")

    while True:
        print("\n===== Retail Sales Analyzer =====")
        print("1. Add Sale")
        print("2. View All Sales")
        print("3. Total Revenue")
        print("4. Best Selling Product")
        print("5. Sales Summary")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            date = input("Enter date (YYYY-MM-DD): ")
            product = input("Enter product name: ")
            quantity = input("Enter quantity: ")
            price = input("Enter price: ")
            manager.add_sale(date, product, quantity, price)

        elif choice == '2':
            manager.read_sales()

        elif choice == '3':
            manager.total_revenue()

        elif choice == '4':
            manager.best_selling_product()

        elif choice == '5':
            manager.sales_summary()

        elif choice == '6':
            print("Exiting program...")
            break

        else:
            print(" Invalid choice! Try again.")

# ------------------ Run ------------------
if __name__ == "__main__":
    main()