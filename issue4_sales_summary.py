class Inventory:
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
