import matplotlib.pyplot as plt


class Inventory:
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
        plt.plot(names, minimums, color='k', linestyle='dashed', marker='o', label='Minimum quantity')
        plt.title('Stock per product (red = below minimum)')
        plt.xlabel('Product')
        plt.ylabel('Quantity in stock')
        plt.legend()
        plt.show()
        return "Chart shown"
