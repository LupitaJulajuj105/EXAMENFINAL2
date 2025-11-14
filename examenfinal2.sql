-- Crear base de datos
CREATE DATABASE IF NOT EXISTS examenfinal2 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE examenfinal2;

-- Tabla de Categorías
CREATE TABLE IF NOT EXISTS tienda_categoria (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,FINAL
    descripcion TEXT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de Productos
CREATE TABLE IF NOT EXISTS tienda_producto (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT,
    precio DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL,
    categoria_id INT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (categoria_id) REFERENCES tienda_categoria(id)
);

-- Datos de ejemplo
INSERT INTO tienda_categoria (nombre, descripcion) VALUES
('Electrónicos', 'Productos tecnológicos'),
('Hogar', 'Artículos para el hogar'),
('Ropa', 'Ropa para todas las edades');

INSERT INTO tienda_producto (nombre, descripcion, precio, stock, categoria_id) VALUES
('Laptop Lenovo', 'Laptop i5 de 8GB RAM', 4500.00, 10, 1),
('Televisor Samsung 50"', 'Smart TV UHD', 3200.00, 5, 1),
('Sábanas Queen', 'Juego de sábanas color azul', 150.00, 25, 2),
('Camisa Casual', 'Camisa manga corta', 75.00, 40, 3);
