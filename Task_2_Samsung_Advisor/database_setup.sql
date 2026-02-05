CREATE TABLE phones (
    id SERIAL PRIMARY KEY,
    model_name VARCHAR(100) NOT NULL,
    release_date DATE,
    display VARCHAR(100),
    battery VARCHAR(50),
    camera VARCHAR(100),
    ram VARCHAR(20),
    storage VARCHAR(20),
    price DECIMAL(10, 2)
);

INSERT INTO phones (model_name, display, battery, camera, ram, storage, price)
VALUES 
('Samsung Galaxy S23 Ultra', '6.8" AMOLED', '5000mAh', '200MP Quad', '12GB', '256GB', 1199.99),
('Samsung Galaxy S22 Ultra', '6.8" AMOLED', '5000mAh', '108MP Quad', '12GB', '256GB', 899.99),
('Samsung Galaxy A54', '6.4" Super AMOLED', '5000mAh', '50MP Triple', '8GB', '128GB', 449.99),
('Samsung Galaxy S24', '6.2" Dynamic LTPO', '4000mAh', '50MP Triple', '8GB', '128GB', 799.99);