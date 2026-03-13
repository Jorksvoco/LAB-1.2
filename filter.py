class BetterFilter:
    def filter(self, products, spec):
        for product in products:
            if spec.is_satisfied(product):
                yield product