import matplotlib.pyplot as plt


class Inventory:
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
