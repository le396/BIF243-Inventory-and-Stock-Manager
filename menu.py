def main():
    inventory=Inventory()
    filename="inventory.txt"
    while True:
        print("\n1. Add product")
        print("2. Remove product")
        print("3. Update product")
        print("4. Search by ID")
        print("5. Search by name")
        print("6. Search by category")
        print("7. Display all products")
        print("8. Sell an order")
        print("9. Low stock report")
        print("10. Sales summary")
        print("11. Save inventory")
        print("12. Load inventory")
        print("13. Exit")
        print("14. Stock chart")
        print("15. Sales chart")
        print("16. Value chart")
        choice=input("Enter your choice: ").strip()
        if choice=="1":
            ID=input("Enter product ID: ")
            name=input("Enter product name: ")
            category=input("Enter category: ")
            price=input("Enter price: ")
            quantity=input("Enter quantity: ")
            minimum_quantity=input("Enter minimum quantity: ")
            try:
                print(inventory.add_product(ID, name, category, price, quantity, minimum_quantity))
            except ValueError:
                print("Invalid price")
        elif choice=="2":
            ID=input("Enter product ID: ")
            print(inventory.remove_product(ID))
        elif choice=="3":
            ID=input("Enter product ID: ")
            print("Options: update name, update category, update price, update quantity, update minimum quantity")
            update_choice=input("What do you want to update? ").strip()
            new_value=input("Enter the new value: ")
            try:
                print(inventory.update_product(ID, update_choice, new_value))
            except ValueError:
                print("Invalid value")
        elif choice=="4":
            product=inventory.search_by_ID(input("Enter product ID: "))
            if product is None:
                print("Product not found")
            else:
                print(f"{product.ID}: {product.name}, {product.category}, ${product.price}, {product.quantity} in stock")
        elif choice=="5":
            product=inventory.search_by_name(input("Enter product name: "))
            if product is None:
                print("Product not found")
            else:
                print(f"{product.ID}: {product.name}, {product.category}, ${product.price}, {product.quantity} in stock")
        elif choice=="6":
            result=inventory.search_by_category(input("Enter category: "))
            if result=="No products found":
                print(result)
            else:
                for product in result:
                    print(f"{product.ID}: {product.name}, ${product.price}, {product.quantity} in stock")
        elif choice=="7":
            print(inventory.display_all_products())
        elif choice=="8":
            number=input("How many products are in the order? ")
            if number.isdigit():
                print(inventory.process_order(int(number)))
            else:
                print("Invalid number of orders")
        elif choice=="9":
            print(inventory.display_below_minimum())
        elif choice=="10":
            category=input("Enter a category for the stock value: ")
            print(inventory.stock_value_by_category(category))
            print(inventory.units_sold_per_product())
            print(inventory.highest_sales_count())
        elif choice=="11":
            print(inventory.save(filename))
        elif choice=="12":
            print(inventory.load(filename))
        elif choice=="14":
            print(inventory.show_stock_chart())
        elif choice=="15":
            print(inventory.show_sales_chart())
        elif choice=="16":
            print(inventory.show_value_chart())
        elif choice=="13":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


main()
