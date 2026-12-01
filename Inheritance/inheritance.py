class Product:
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def display_product_info(self):
        print(f"Product ID: {self.product_id}")
        print(f"Name: {self.name}")
        print(f"Price: {self.price:.2f} kyats")

    def calculate_discounted_price(self, discount_percentage):
        return self.price * (1 - discount_percentage / 100)


class ElectronicsProduct(Product):
    def __init__(self, product_id, name, price, brand):
        # calls Parent class (Product)
        super().__init__(product_id, name, price)  # super() method is used when we want to call parent class
        self.brand = brand
        print(f"Electronics product created: {self.name}")

    def display_product_info(self):
        print("\n--- Electronics Product Details (With Inheritance) ---")
        super().display_product_info()
        print(f"Brand: {self.brand}")
        print("----------------------------------")


class BookProduct(Product):
    def __init__(self, product_id, name, price, author):
        super().__init__(product_id, name, price)
        self.author = author
        print(f"Book product created: {self.name}")

    def display_product_info(self):
        print("\n--- Book Product Details (With Inheritance) ---")
        super().display_product_info()
        print(f"Author: {self.author}")
        print("----------------------------------")


if __name__ == "__main__":
    print("--- Demonstrating Product Catalog with Inheritance ---")

    tv = ElectronicsProduct("ELEC001", "Smart LED TV", 1500000.00, "Samsung")
    book = BookProduct("BOOK001", "The Fall", 5000.00, "Albert Camus")

    tv.display_product_info()
    print(f"Discounted TV Price (10%): {tv.calculate_discounted_price(10):.2f} kyats")
    print("----------------------------------")

    book.display_product_info()
    print(f"Discounted Book Price (5%): {book.calculate_discounted_price(5):.2f} kyats")
    print("----------------------------------")

# SOC : Separation of Concerns
