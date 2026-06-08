from flask import Flask, render_template, request, redirect, url_for, flash
import csv
import plotly.express as px
import pandas as pd
from io import StringIO

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# ------------------ Sales Manager ------------------

class SalesManager:
    def __init__(self, filename):
        self.filename = filename

    def add_sale(self, date, product, quantity, price):
        try:
            with open(self.filename, 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([date, product, quantity, price])
            return True
        except:
            return False

    def read_sales(self):
        sales = []
        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    sales.append(row)
        except:
            pass
        return sales

    def total_revenue(self):
        total = 0
        for row in self.read_sales():
            try:
                total += int(row['quantity']) * float(row['price'])
            except:
                continue
        return total

    def best_selling_product(self):
        product_count = {}
        for row in self.read_sales():
            try:
                product = row['product']
                quantity = int(row['quantity'])
                product_count[product] = product_count.get(product, 0) + quantity
            except:
                continue
        return max(product_count, key=product_count.get) if product_count else "No Data"

    def get_product_sales(self):
        product_count = {}
        for row in self.read_sales():
            try:
                product = row['product']
                quantity = int(row['quantity'])
                product_count[product] = product_count.get(product, 0) + quantity
            except:
                continue
        return product_count

    def summary(self):
        result = []
        for row in self.read_sales():
            try:
                total = int(row['quantity']) * float(row['price'])
                result.append(f"{row['product']} - Qty: {row['quantity']} - Total: ${total:.2f}")
            except:
                continue
        return result

manager = SalesManager("sales.csv")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add_sale', methods=['POST'])
def add_sale():
    date = request.form['date']
    product = request.form['product']
    quantity = request.form['quantity']
    price = request.form['price']
    if manager.add_sale(date, product, quantity, price):
        flash('Sale added successfully!', 'success')
    else:
        flash('Failed to add sale!', 'error')
    return redirect(url_for('home'))

@app.route('/analytics')
def analytics():
    total_revenue = manager.total_revenue()
    best_product = manager.best_selling_product()
    summary = manager.summary()
    return render_template('analytics.html', total_revenue=total_revenue, best_product=best_product, summary=summary)

@app.route('/chart')
def chart():
    product_sales = manager.get_product_sales()
    if not product_sales:
        return render_template('chart.html', chart_html='<p>No data available for charts.</p>')
    
    # Create bar chart
    products = list(product_sales.keys())
    quantities = list(product_sales.values())
    fig = px.bar(x=products, y=quantities, labels={'x': 'Products', 'y': 'Quantity Sold'}, title='Sales by Product')
    chart_html = fig.to_html(full_html=False)
    return render_template('chart.html', chart_html=chart_html)

if __name__ == '__main__':
    app.run(debug=True)
