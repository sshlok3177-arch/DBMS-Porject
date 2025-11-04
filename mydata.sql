CREATE DATABASE stationery_shop;
USE stationery_shop;

CREATE TABLE stock00 (
    ProductId INT AUTO_INCREMENT PRIMARY KEY,
    ProductName VARCHAR(255) NOT NULL,
    Category VARCHAR(100),
    PurchasePrice DECIMAL(10, 2),
    Tax DECIMAL(5, 2),
    Quantity INT,
    SellingPrice DECIMAL(10, 2),
    ReorderLevel INT,
    Image VARCHAR(255),
    Description TEXT
);

CREATE TABLE orders (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_name VARCHAR(100),
  item_id INT,
  quantity INT,
  status VARCHAR(50) DEFAULT 'pending',
  FOREIGN KEY (item_id) REFERENCES stock(id)
);

CREATE TABLE print_requests (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_name VARCHAR(100),
  file_name VARCHAR(200),
  status VARCHAR(50) DEFAULT 'pending'
);

INSERT INTO stock00
(ProductName, Category, PurchasePrice, Tax, Quantity, SellingPrice, ReorderLevel, Image, Description) 
VALUES
('HB Pencil', 'Writing', 5.00, 0.12, 150, 8.00, 20, 'hb_pencil.png', 'Standard HB pencil'),
('Ballpoint Pen', 'Writing', 10.00, 0.18, 120, 15.00, 30, 'ballpoint_pen.png', 'Blue ink ballpoint pen'),
('A4 Notebook', 'Notebooks', 50.00, 0.18, 60, 80.00, 10, 'a4_notebook.png', '100 pages ruled A4 notebook'),
('Glue Stick', 'Adhesives', 25.00, 0.12, 80, 40.00, 10, 'glue_stick.png', 'Non-toxic glue stick'),
('Eraser', 'Accessories', 7.00, 0.12, 100, 12.00, 15, 'eraser.png', 'Dust-free rubber eraser'),
('Sharpener', 'Accessories', 15.00, 0.18, 70, 25.00, 10, 'sharpener.png', 'Metal blade pencil sharpener');

ALTER TABLE stock00
DROP COLUMN ReorderLevel,
DROP COLUMN Image;

SELECT * FROM stock00;


ALTER TABLE orders
DROP FOREIGN KEY orders_ibfk_1;

ALTER TABLE orders
ADD CONSTRAINT orders_ibfk_1 FOREIGN KEY (item_id) REFERENCES stock00(ProductId);

