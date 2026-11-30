
import matplotlib.pyplot as plt


class Product:
    def __init__(self, ID, name, category, price, quantity, minimum_quantity):
        self.ID = ID
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.minimum_quantity = minimum_quantity
        self.total_units_sold = 0

    def update_name(self, new_name):
        if new_name.strip() != "":
            self.name = new_name
            return "Product updated"
        else:
            return "Please enter an item name"

    def update_category(self, new_category):
        if new_category.strip() != "":
            self.category = new_category
            return "Product updated"
        else:
            return "Please enter a category."

    def update_price(self, new_price):
        if new_price >= 0:
            self.price = new_price
            return "Product updated"
        else:
            return "Invalid price amount"

    def update_quantity(self, new_quantity):
        if new_quantity >= 0:
            self.quantity = new_quantity
            return "Product updated"
        else:
            return "Invalid quantity"

    def update_minimum_quantity(self, new_minimum_quantity):
        if new_minimum_quantity >= 0:
            self.minimum_quantity = new_minimum_quantity
            return "Product updated"
        else:
            return "Invalid quantity"


class Inventory:
    def __init__(self):
        self.products = []

    def display_all_products(self):
        if not self.products:
            return "No products found"

        display = ""
        for product in self.products:
            display += (
                f"Product Name: {product.name}\n"
                f"Product ID: {product.ID}\n"
                f"Category: {product.category}\n"
                f"Price: {product.price}\n"
                f"Product quantity: {product.quantity}\n"
                f"Minimum Quantity: {product.minimum_quantity}\n"
            )
        return display

    def add_product(self, ID, name, category, price, quantity, minimum_quantity):
        if ID.strip() == "":
            return "Invalid ID"

        if name.strip() == "":
            return "Invalid product name"

        if category.strip() == "":
            return "Please enter a category"

        if float(price) < 0:
            return "Invalid price"

        if not quantity.isdigit() or int(quantity) < 0:
            return "Invalid quantity"

        if not minimum_quantity.isdigit() or int(minimum_quantity) < 0:
            return "Invalid minimum quantity"

        for product in self.products:
            if product.ID == ID or product.name == name:
                return "Product already exists!"

        new_product = Product(
            ID, name, category, float(price),
            int(quantity), int(minimum_quantity)
        )
        self.products.append(new_product)

        return "Product added successfully"

    def search_by_ID(self, ID):
        for product in self.products:
            if product.ID == ID:
                return product
        return None

    def search_by_name(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None

    def remove_product(self, ID):
        product = self.search_by_ID(ID)

        if product is None:
            return "Product not found"

        self.products.remove(product)
        return "Product removed"

    def search_by_category(self, category):
        products_under_category = []

        for product in self.products:
            if product.category == category:
                products_under_category.append(product)

        if products_under_category == []:
            return "No products found"

        return products_under_category

    def update_product(self, ID, choice, new_value):
        result = self.search_by_ID(ID)

        if result is None:
            return "Product not found"

        if choice == "update name":
            return result.update_name(new_value)

        elif choice == "update category":
            return result.update_category(new_value)

        elif choice == "update price":
            return result.update_price(float(new_value))

        elif choice == "update quantity":
            return result.update_quantity(int(new_value))

        elif choice == "update minimum quantity":
            return result.update_minimum_quantity(int(new_value))

        else:
            return "Invalid choice"

    def sell_product(self, ID, amount):
        product = self.search_by_ID(ID)
        product.quantity -= amount
        product.total_units_sold += amount

    def process_order(self, number_of_orders):
        if number_of_orders <= 0:
            return "Invalid number of orders"

        invalid_input = False
        order = {}

        for order_number in range(number_of_orders):
            ID = input("Enter product ID: ")
            amount = input("Enter the amount of the product being sold: ")

            if amount.isdigit():
                if ID in order:
                    order[ID] += int(amount)
                else:
                    order[ID] = int(amount)
            else:
                invalid_input = True

        if invalid_input:
            return "Invalid order"

        for ID, amount in order.items():
            product = self.search_by_ID(ID)

            if product is None or amount > product.quantity or amount <= 0:
                return "Invalid order"

        price = 0

        for ID, amount in order.items():
            product = self.search_by_ID(ID)
            self.sell_product(ID, amount)
            price += product.price * amount

        return f"Order successful!\nTotal price: ${price:.2f}"

    def display_below_minimum(self):
        minimum_level_products = {}

        for product in self.products:
            if product.quantity < product.minimum_quantity:
                minimum_level_products[product] = (
                    product.minimum_quantity - product.quantity
                )

        display = ""

        for product, amount in minimum_level_products.items():
            display += f"{product.name}: {amount} units needed\n"

        if display != "":
            return display

        return "There are no products below their minimum stock"

    def stock_value_by_category(self, category):
        products_under_category = self.search_by_category(category)

        if products_under_category == "No products found":
            return "Category not found"

        price = 0

        for product in products_under_category:
            price += product.price * product.quantity

        return f"The stock value of the category {category} is ${price:.2f}"

    def units_sold_per_product(self):
        if not self.products:
            return "No products found"

        display = ""

        for product in self.products:
            display += f"{product.name}: {product.total_units_sold} units sold\n"

        return display

    def highest_sales_count(self):
        if not self.products:
            return "No products found"

        units_sold = {}

        for product in self.products:
            units_sold[product.name] = product.total_units_sold

        highest_unit = max(units_sold.values())
        highest_selling = []

        for product, unit in units_sold.items():
            if unit == highest_unit:
                highest_selling.append(product)

        if len(highest_selling) > 1:
            return (
                f"The highest selling products are "
                f"{' and '.join(highest_selling)} "
                f"with {highest_unit} of each sold"
            )

        return (
            f"The highest selling product is "
            f"{highest_selling[0]} with {highest_unit} sold"
        )

    def save(self, filename):
        if len(self.products) == 0:
            return "No products to save"

        f = open(filename, "w")

        for p in self.products:
            line = (
                p.ID + "," + p.name + "," + p.category + ","
                + str(p.price) + "," + str(p.quantity) + ","
                + str(p.minimum_quantity) + ","
                + str(p.total_units_sold)
            )
            f.write(line + "\n")

        f.close()

        return "Saved " + str(len(self.products)) + " products to " + filename

    def load(self, filename):
        try:
            f = open(filename, "r")
        except FileNotFoundError:
            return "No file found: " + filename

        loaded_products = []

        for line in f:
            line = line.strip()

            if line != "":
                parts = line.split(",")

                if len(parts) != 7:
                    f.close()
                    return "File is damaged. Nothing was loaded"

                try:
                    p = Product(
                        parts[0], parts[1], parts[2],
                        float(parts[3]), int(parts[4]), int(parts[5])
                    )
                    p.total_units_sold = int(parts[6])

                except ValueError:
                    f.close()
                    return "File is damaged. Nothing was loaded"

                loaded_products.append(p)

        f.close()

        if len(loaded_products) == 0:
            return "The file has no products"

        self.products = loaded_products

        return "Loaded " + str(len(loaded_products)) + " products from " + filename

    def show_stock_chart(self):
        if len(self.products) == 0:
            return "No products to show"

        names = []
        quantities = []
        minimums = []
        colors = []

        for p in self.products:
            names.append(p.name)
            quantities.append(p.quantity)
            minimums.append(p.minimum_quantity)

            if p.quantity < p.minimum_quantity:
                colors.append('r')
            else:
                colors.append('g')

        plt.bar(names, quantities, color=colors)
        plt.plot(
            names, minimums, color='k',
            linestyle='dashed', marker='o',
            label='Minimum quantity'
        )

        plt.title('Stock per product (red = below minimum)')
        plt.xlabel('Product')
        plt.ylabel('Quantity in stock')
        plt.legend()
        plt.show()

        return "Chart shown"

    def show_sales_chart(self):
        if len(self.products) == 0:
            return "No products to show"

        names = []
        sold = []
        best = 0

        for p in self.products:
            names.append(p.name)
            sold.append(p.total_units_sold)

            if p.total_units_sold > best:
                best = p.total_units_sold

        colors = []

        for s in sold:
            if s == best and best > 0:
                colors.append('g')
            else:
                colors.append('b')

        plt.bar(names, sold, color=colors)
        plt.title('Units sold per product (green = best seller)')
        plt.xlabel('Product')
        plt.ylabel('Units sold')
        plt.show()

        return "Chart shown"

    def show_value_chart(self):
        if len(self.products) == 0:
            return "No products to show"

        categories = []
        totals = []

        for p in self.products:
            value = p.price * p.quantity

            if p.category in categories:
                i = categories.index(p.category)
                totals[i] = totals[i] + value
            else:
                categories.append(p.category)
                totals.append(value)

        plt.bar(categories, totals, color='c')
        plt.title('Stock value per category')
        plt.xlabel('Category')
        plt.ylabel('Stock value ($)')
        plt.show()

        return "Chart shown"


def main():
    inventory = Inventory()
    filename = "inventory.txt"

    while True:
        print("""
        1. Add product
        2. Remove product
        3. Update product
        4. Search by ID
        5. Search by name
        6. Search by category
        7. Display all products
        8. Sell an order
        9. Low stock report
        10. Sales summary
        11. Save inventory
        12. Load inventory
        13. Exit
        14. Stock chart
        15. Sales chart
        16. Value chart
        """)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            ID = input("Enter product ID: ")
            name = input("Enter product name: ")
            category = input("Enter category: ")
            price = input("Enter price: ")
            quantity = input("Enter quantity: ")
            minimum_quantity = input("Enter minimum quantity: ")

            try:
                print(inventory.add_product(
                    ID, name, category, price, quantity, minimum_quantity
                ))
            except ValueError:
                print("Invalid price")

        elif choice == "2":
            ID = input("Enter product ID: ")
            print(inventory.remove_product(ID))

        elif choice == "3":
            ID = input("Enter product ID: ")

            print(
                "Options: update name, update category, update price, "
                "update quantity, update minimum quantity"
            )

            update_choice = input("What do you want to update? ").strip()
            new_value = input("Enter the new value: ")

            try:
                print(inventory.update_product(ID, update_choice, new_value))
            except ValueError:
                print("Invalid value")

        elif choice == "4":
            product = inventory.search_by_ID(input("Enter product ID: "))

            if product is None:
                print("Product not found")
            else:
                print(
                    f"{product.ID}: {product.name}, {product.category}, "
                    f"${product.price}, {product.quantity} in stock"
                )

        elif choice == "5":
            product = inventory.search_by_name(input("Enter product name: "))

            if product is None:
                print("Product not found")
            else:
                print(
                    f"{product.ID}: {product.name}, {product.category}, "
                    f"${product.price}, {product.quantity} in stock"
                )

        elif choice == "6":
            result = inventory.search_by_category(input("Enter category: "))

            if result == "No products found":
                print(result)
            else:
                for product in result:
                    print(
                        f"{product.ID}: {product.name}, "
                        f"${product.price}, {product.quantity} in stock"
                    )

        elif choice == "7":
            print(inventory.display_all_products())

        elif choice == "8":
            number = input("How many products are in the order? ")

            if number.isdigit():
                print(inventory.process_order(int(number)))
            else:
                print("Invalid number of orders")

        elif choice == "9":
            print(inventory.display_below_minimum())

        elif choice == "10":
            category = input("Enter a category for the stock value: ")
            print(inventory.stock_value_by_category(category))
            print(inventory.units_sold_per_product())
            print(inventory.highest_sales_count())

        elif choice == "11":
            print(inventory.save(filename))

        elif choice == "12":
            print(inventory.load(filename))

        elif choice == "13":
            print("Goodbye!")
            break

        elif choice == "14":
            print(inventory.show_stock_chart())

        elif choice == "15":
            print(inventory.show_sales_chart())

        elif choice == "16":
            print(inventory.show_value_chart())

        else:
            print("Invalid choice")


main()

