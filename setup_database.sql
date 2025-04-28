CREATE TABLE IF NOT EXISTS clothes (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    sizes VARCHAR(11),
    color VARCHAR(50),
    amount INT,
    price DECIMAL(6,2),
    category_id INT,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

CREATE TABLE IF NOT EXISTS categories (
    id INT PRIMARY KEY,
    name VARCHAR(50)
);