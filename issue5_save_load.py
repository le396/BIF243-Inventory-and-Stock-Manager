class Inventory:
    def save(self, filename):
        if len(self.products) == 0:
            return "No products to save"
        f = open(filename, "w")
        for p in self.products:
            line = p.ID + "," + p.name + "," + p.category + "," + str(p.price) + "," + str(p.quantity) + "," + str(p.minimum_quantity) + "," + str(p.total_units_sold)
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
                    p = Product(parts[0], parts[1], parts[2], float(parts[3]), int(parts[4]), int(parts[5]))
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
