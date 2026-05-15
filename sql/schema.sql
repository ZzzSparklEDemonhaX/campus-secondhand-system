CREATE DATABASE IF NOT EXISTS campus_secondhand
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE campus_secondhand;

DROP PROCEDURE IF EXISTS sp_category_product_stats;
DROP VIEW IF EXISTS v_category_stats;
DROP VIEW IF EXISTS v_product_detail;
DROP TABLE IF EXISTS comments;
DROP TABLE IF EXISTS favorites;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
  id INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  phone VARCHAR(20),
  email VARCHAR(100),
  role ENUM('user', 'admin') NOT NULL DEFAULT 'user',
  status ENUM('active', 'disabled') NOT NULL DEFAULT 'active',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE categories (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL UNIQUE,
  description VARCHAR(255)
) ENGINE=InnoDB;

CREATE TABLE products (
  id INT PRIMARY KEY AUTO_INCREMENT,
  seller_id INT NOT NULL,
  category_id INT NOT NULL,
  title VARCHAR(100) NOT NULL,
  description TEXT,
  price DECIMAL(10,2) NOT NULL,
  image_path VARCHAR(255),
  status ENUM('pending', 'on_sale', 'sold', 'offline') NOT NULL DEFAULT 'on_sale',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_products_seller FOREIGN KEY (seller_id) REFERENCES users(id),
  CONSTRAINT fk_products_category FOREIGN KEY (category_id) REFERENCES categories(id)
) ENGINE=InnoDB;

CREATE INDEX idx_products_title ON products(title);
CREATE INDEX idx_products_category_status ON products(category_id, status);
CREATE INDEX idx_products_status_created ON products(status, created_at);

CREATE TABLE orders (
  id INT PRIMARY KEY AUTO_INCREMENT,
  product_id INT NOT NULL,
  buyer_id INT NOT NULL,
  seller_id INT NOT NULL,
  total_price DECIMAL(10,2) NOT NULL,
  status ENUM('created', 'paid', 'completed', 'cancelled') NOT NULL DEFAULT 'created',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_orders_product FOREIGN KEY (product_id) REFERENCES products(id),
  CONSTRAINT fk_orders_buyer FOREIGN KEY (buyer_id) REFERENCES users(id),
  CONSTRAINT fk_orders_seller FOREIGN KEY (seller_id) REFERENCES users(id)
) ENGINE=InnoDB;

CREATE INDEX idx_orders_buyer_created ON orders(buyer_id, created_at);
CREATE INDEX idx_orders_seller_created ON orders(seller_id, created_at);

CREATE TABLE favorites (
  id INT PRIMARY KEY AUTO_INCREMENT,
  user_id INT NOT NULL,
  product_id INT NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uk_favorite_user_product (user_id, product_id),
  CONSTRAINT fk_favorites_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  CONSTRAINT fk_favorites_product FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE comments (
  id INT PRIMARY KEY AUTO_INCREMENT,
  product_id INT NOT NULL,
  user_id INT NOT NULL,
  content TEXT NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_comments_product FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
  CONSTRAINT fk_comments_user FOREIGN KEY (user_id) REFERENCES users(id)
) ENGINE=InnoDB;

CREATE OR REPLACE VIEW v_product_detail AS
SELECT
  p.id,
  p.title,
  p.price,
  p.status,
  p.created_at,
  c.name AS category_name,
  u.username AS seller_name,
  COUNT(DISTINCT f.id) AS favorite_count,
  COUNT(DISTINCT cm.id) AS comment_count
FROM products p
JOIN categories c ON p.category_id = c.id
JOIN users u ON p.seller_id = u.id
LEFT JOIN favorites f ON p.id = f.product_id
LEFT JOIN comments cm ON p.id = cm.product_id
GROUP BY p.id, p.title, p.price, p.status, p.created_at, c.name, u.username;

CREATE OR REPLACE VIEW v_category_stats AS
SELECT
  c.id,
  c.name,
  COUNT(p.id) AS product_count,
  SUM(CASE WHEN p.status = 'on_sale' THEN 1 ELSE 0 END) AS on_sale_count,
  COALESCE(SUM(CASE WHEN p.status = 'sold' THEN p.price ELSE 0 END), 0) AS sold_amount
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name;

DELIMITER //

CREATE TRIGGER trg_order_after_insert
AFTER INSERT ON orders
FOR EACH ROW
BEGIN
  UPDATE products SET status = 'sold' WHERE id = NEW.product_id;
END//

CREATE PROCEDURE sp_category_product_stats()
BEGIN
  SELECT * FROM v_category_stats ORDER BY product_count DESC, id ASC;
END//

DELIMITER ;
