import matplotlib.pyplot as plt


class Inventory:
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
