class ElectronicsProduct:
    def __init__(self, product_id, name, price, brand):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.brand = brand
        print(f"Electronics product created: {self.name}")

    def display_product_info(self):
        print("Product Details (Without Inheritance) ---")
        print(f"Product ID: {self.product_id}")
        print(f"Name: {self.name}")
        print(f"Price: {self.price:.2f} kyats")
        print(f"Brand: {self.brand}")
        print("----------------------------------")

    def calculate_discounted_price(self, discount_percentage):
        return self.price * (1 - discount_percentage / 100)


class BookProduct:
    def __init__(self, product_id, name, price, author):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.author = author
        print(f"Book product created: {self.name}")

    def display_product_info(self):
        print("\n--- Book Product Details (Without Inheritance) ---")
        print(f"Product ID: {self.product_id}")
        print(f"Name: {self.name}")
        print(f"Price: {self.price:.2f} kyats")
        print(f"Author: {self.author}")
        print("----------------------------------")

    def calculate_discounted_price(self, discount_percentage):
        return self.price * (1 - discount_percentage / 100)


if __name__ == "__main__":
    print("--- Demonstrating Product Catalog without Inheritance ---")

    # Create an electronics product
    tv = ElectronicsProduct("ELEC001", "Smart LED TV", 1500000.00, "Samsung")

    # Create a book product
    book = BookProduct("BOOK001", "The Fall", 5000.00, "Albert Camus")

    tv.display_product_info()
    print(f"Discounted TV Price (10%): {tv.calculate_discounted_price(10):.2f} kyats")
    print("----------------------------------")

    book.display_product_info()
    print(f"Discounted Book Price (5%): {book.calculate_discounted_price(5):.2f} kyats")
    print("----------------------------------")

# DRY - Don't Repeat Yourself.
