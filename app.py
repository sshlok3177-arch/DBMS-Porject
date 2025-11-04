from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
from flask_mysqldb import MySQL
import os
import MySQLdb.cursors

app = Flask(__name__)
app.secret_key = 'supersecretkey'
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# MySQL Configuration - replace YOUR_PASSWORD below with your MySQL root password
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'
app.config['MYSQL_DB'] = 'stationery_shop'

mysql = MySQL(app)

# --------- USER PAGES ------------

@app.route('/')
def user_home():
    return render_template('user_home.html')

@app.route('/stock')
def stock():
    cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cur.execute("SELECT * FROM stock00;")
    data = cur.fetchall()
    cur.close()
    return render_template('stock.html', stock=data)

@app.route('/order', methods=['GET', 'POST'])
def order():
    cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    # Fetch only items with positive stock quantity
    cur.execute("SELECT ProductId, ProductName FROM stock00 WHERE Quantity > 0;")
    items = cur.fetchall()
    
    if request.method == 'POST':
        student = request.form['student_name']
        item = request.form['item_id']  # expects this exact name in the form select tag
        qty = int(request.form['quantity'])
        
        cur.execute(
            "INSERT INTO orders (student_name, item_id, quantity) VALUES (%s, %s, %s)",
            (student, item, qty))
        cur.execute(
            "UPDATE stock00 SET Quantity = Quantity - %s WHERE ProductId = %s AND Quantity >= %s",
            (qty, item, qty))
        mysql.connection.commit()
        cur.close()
        flash('Order placed!')
        return redirect(url_for('order'))
    
    cur.close()
    return render_template('orders.html', items=items)

@app.route('/print', methods=['GET', 'POST'])
def print_req():
    if request.method == 'POST':
        student = request.form['student_name']
        file = request.files['print_file']
        filename = file.filename
        path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(path)
        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO print_requests (student_name, file_name) VALUES (%s, %s)",
            (student, filename))
        mysql.connection.commit()
        cur.close()
        flash('Print request uploaded!')
        return redirect(url_for('print_req'))
    return render_template('print_requests.html')

# --------- STAFF PAGES ------------

@app.route('/staff')
def staff_home():
    return render_template('staff_home.html')

@app.route('/staff/orders')
def staff_orders():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM orders WHERE status='pending';")
    orders = cur.fetchall()
    cur.close()
    return render_template('staff_orders.html', orders=orders)

@app.route('/staff/prints')
def staff_prints():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM print_requests WHERE status='pending';")
    prints = cur.fetchall()
    cur.close()
    return render_template('staff_prints.html', prints=prints)

@app.route('/staff/order/complete/<int:id>')
def complete_order(id):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE orders SET status='complete' WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('staff_orders'))

@app.route('/staff/print/complete/<int:id>')
def complete_print(id):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE print_requests SET status='complete' WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('staff_prints'))

# For serving uploaded files to staff
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)
