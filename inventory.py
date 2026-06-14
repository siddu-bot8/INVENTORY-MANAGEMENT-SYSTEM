from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# ✅ DATABASE CONNECTION (same as your code)
pro = mysql.connector.connect(
    host="localhost",
    user="Bobby",
    password="Bobby_09876",
    database="retail_shop"
)

cursor = pro.cursor()

print("✅ SQL Connected Successfully")


# ✅ HOME PAGE (SHOW ALL PRODUCTS)
@app.route('/')
def home():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    return render_template("index.html", products=products)


# ✅ ADD PRODUCT (Converted from your add_product())
@app.route('/add', methods=['POST'])
def add_product():

    try:
        product_id = int(request.form['product_id'])
        product_name = request.form['product_name']
        category = request.form['category']
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])
        supplier = request.form['supplier']

        if price <= 0:
            return "❌ Price must be greater than 0"

        if quantity < 0:
            return "❌ Quantity cannot be negative"

        query = """INSERT INTO products 
        (product_id, product_name, category, price, quantity, supplier) 
        VALUES (%s,%s,%s,%s,%s,%s)"""

        values = (product_id, product_name, category, price, quantity, supplier)

        cursor.execute(query, values)
        pro.commit()

        print("✅ Product Added")

        return redirect('/')

    except mysql.connector.IntegrityError:
        return "❌ Product ID already exists"

    except Exception as e:
        return f"Error: {e}"


# ✅ DELETE PRODUCT (Converted from your delete_products())
@app.route('/delete/<int:product_id>')
def delete_product(product_id):

    cursor.execute("DELETE FROM products WHERE product_id=%s", (product_id,))
    pro.commit()

    return redirect('/')


# ✅ SEARCH PRODUCT (Converted)
@app.route('/search', methods=['POST'])
def search_product():

    product_id = request.form['product_id']

    cursor.execute("SELECT * FROM products WHERE product_id=%s", (product_id,))
    product = cursor.fetchone()

    if product:
        return render_template("index.html", products=[product])
    else:
        return "❌ Product Not Found"


# ✅ UPDATE PRODUCT (Converted from your update_products())
@app.route('/update', methods=['POST'])
def update_product():

    try:
        product_id = int(request.form['product_id'])
        new_price = float(request.form['price'])
        new_quantity = int(request.form['quantity'])
        new_supplier = request.form['supplier']

        if new_price <= 0:
            return "❌ Price must be greater than 0"

        if new_quantity < 0:
            return "❌ Quantity cannot be negative"

        query = """UPDATE products 
                   SET price=%s, quantity=%s, supplier=%s 
                   WHERE product_id=%s"""

        values = (new_price, new_quantity, new_supplier, product_id)

        cursor.execute(query, values)
        pro.commit()

        return redirect('/')

    except Exception as e:
        return f"Error: {e}"


# ✅ RUN SERVER
if __name__ == "__main__":
    app.run(debug=True)