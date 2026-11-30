class Product:
    def __init__(self, ID, name, category, price, quantity, minimum_quantity):
        self.ID=ID
        self.name=name
        self.category=category
        self.price=price
        self.quantity=quantity
        self.minimum_quantity=minimum_quantity
        self.total_units_sold = 0

    
    def update_name(self, new_name):
        if new_name.strip()!="":
            self.name=new_name
            return "Product updated"
        else:
            return "Please enter an item name"
    def update_category(self, new_category):
        if new_category.strip()!="":
            self.category=new_category
            return "Product updated"
        else:
            return "Please enter a category."

    def update_price(self, new_price):
        if new_price>=0:
            self.price=new_price
            return "Product updated"
        else:
            return "Invalid price amount"

    def update_quantity(self, new_quantity):
        if new_quantity>=0:
            self.quantity=new_quantity
            return "Product updated"
        else: 
            return "Invalid quantity"

    def update_minimum_quantity(self, new_minimum_quantity):
        if new_minimum_quantity>=0:
            self.minimum_quantity=new_minimum_quantity
            return "Product updated"
        else: 
            return "Invalid quantity"   
        
class Inventory:
    def __init__(self):
        self.products=[]

    def display_all_products(self):
        if not self.products:
            return "No products found"
        else:
            
            display=""
            for product in self.products:
                display+= f"Product Name: {product.name}\nProduct ID: {product.ID}\nCategory: {product.category}\nPrice: {product.price}\nProduct quantity: {product.quantity}\nMinimum Quantity: {product.minimum_quantity}\n"
            return display
    def add_product(self,ID,name, category, price, quantity, minimum_quantity):
       if ID.strip()=="":
           return "Invalid ID"
       if name.strip()=="":
           return "Invalid product name"
       if category.strip()== "":
           return "Please enter a category"
       if float(price)<0:
           return "Invalid price"
       if not quantity.isdigit() or int(quantity)<0:
           return "Invalid quantity"
       if not minimum_quantity.isdigit() or int(minimum_quantity)<0:
           return"Invalid minimum quantity"
       for product in self.products:
           if product.ID==ID or product.name==name:
               return "Product already exists!"
       
       new_product = Product(ID, name, category, float(price), int(quantity), int(minimum_quantity))
       self.products.append(new_product)
       return "Product added successfully"
        
    def search_by_ID(self, ID):
        for product in self.products:
            if product.ID==ID:
                return product
        else: 
            return None
    def search_by_name(self, name):
        for product in self.products:
            if product.name==name:
                return product
        else: 
            return None
    def remove_product(self, ID):
        product=self.search_by_ID(ID)
        if product is None:
            return "Product not found"
        else:
            self.products.remove(product)
            return "Product removed"
    def search_by_category(self, category):
        products_under_category=[]
        for product in self.products:
            if product.category==category:
                products_under_category.append(product)
        if products_under_category==[]:
            return "No products found"
        else:
            return products_under_category
    def update_product(self, ID, choice, new_value):
        result = self.search_by_ID(ID)
        if result is None:
            return "Product not found"
        else:
            if choice=="update name":
                return result.update_name(new_value)
            elif choice=="update category":
                return result.update_category(new_value)
            elif choice=="update price":
                return result.update_price(float(new_value))
            elif choice=="update quantity":
                return result.update_quantity(int(new_value))
            elif choice=="update minimum quantity":
                return result.update_minimum_quantity(int(new_value))
            else:
                return "Invalid choice"
    def sell_product(self, ID, amount):
        product=self.search_by_ID(ID)
        product.quantity-=amount
        product.total_units_sold+=amount
    def process_order(self, number_of_orders):
        
        if number_of_orders<=0:
            return "Invalid number of orders"
        
        else:
            invalid_input=False
            order={}
            for order_number in range(number_of_orders):
                ID=input("Enter product ID: ")
                amount=input("Enter the amount of the product being sold: ")
                if amount.isdigit():
                    if ID in order:
                        order[ID]+=int(amount)
                    else:
                        order[ID]=int(amount)
                else:
                    invalid_input=True
                
            if invalid_input==True:
                return "Invalid order"
            for ID, amount in order.items():
                product=self.search_by_ID(ID)
                if product is None or amount>product.quantity or amount<=0:
                    return "Invalid order"
            price=0
            for ID, amount in order.items():
                product=self.search_by_ID(ID)
                self.sell_product(ID, amount)
                price+=(product.price*amount)
            return f"Order successfull!\nTotal price: ${price:.2f}"
    def display_below_minimum(self):
        minimum_level_products={}
        for product in self.products:
            if product.quantity<product.minimum_quantity:
                minimum_level_products[product]=product.minimum_quantity-product.quantity
        display=""
        for product, amount in minimum_level_products.items():
            display+=f'{product.name}: {amount} units needed\n'
        if display!="":
            return display
        else:
            return "There are no products below their minimum stock"
        
    def stock_value_by_category(self, category):
        products_under_category=self.search_by_category(category)
        if products_under_category=="No products found":
            return "Category not found"
        else:
            price=0
            for product in products_under_category:
                price+=product.price*product.quantity
            return f"The stock value of the category {category} is ${price:.2f}"
    def units_sold_per_product(self):
        if not self.products:
            return "No products found"
        display=""
        for product in self.products:
            display+=f'{product.name}: {product.total_units_sold} units sold\n'
        return display
    def highest_sales_count(self):
        if not self.products:
            return "No products found"
        units_sold={}
        for product in self.products:
            units_sold[product.name]=product.total_units_sold
        highest_unit=max(units_sold.values())
        highest_selling=[]
        for product, unit in units_sold.items():
            if unit==highest_unit:
                highest_selling.append(product)
        if len(highest_selling)>1:
            return f"The highest selling products are {'and '.join(highest_selling)} with {highest_unit} of each sold"
        else:
            return f"The highest selling product is {highest_selling[0]} with {highest_unit} sold"
