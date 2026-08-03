-- Database
CREATE DATABASE IF NOT EXISTS restaurant_db CHARACTER SET utf8mb4;
USE restaurant_db;

-- Menu Items Table
CREATE TABLE IF NOT EXISTS menu_items (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  name        VARCHAR(100) NOT NULL,
  description VARCHAR(300) NOT NULL,
  price       DECIMAL(6,2) NOT NULL,
  category    VARCHAR(50) NOT NULL,
  is_veg      BOOLEAN NOT NULL DEFAULT TRUE,
  is_spicy    BOOLEAN NOT NULL DEFAULT FALSE,
  image_url   VARCHAR(500) DEFAULT NULL
);

-- Users Table
CREATE TABLE IF NOT EXISTS app_users (
  id           INT AUTO_INCREMENT PRIMARY KEY,
  username     VARCHAR(100) NOT NULL,
  phone_number VARCHAR(15) NOT NULL UNIQUE
);

-- Orders Table
CREATE TABLE IF NOT EXISTS orders (
  id             INT AUTO_INCREMENT PRIMARY KEY,
  user_id        INT NOT NULL,
  order_date     DATETIME DEFAULT CURRENT_TIMESTAMP,
  total_amount   DECIMAL(8,2) NOT NULL,
  order_details  JSON NOT NULL,
  FOREIGN KEY (user_id) REFERENCES app_users(id)
);
