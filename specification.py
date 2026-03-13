class ColorSpecification:
    def __init__(self, color):
        self.color = color

    def is_satisfied(self, product):
        return product.color == self.color

    def __and__(self, other):
        return AndSpecification(self, other)


class SizeSpecification:
    def __init__(self, size):
        self.size = size

    def is_satisfied(self, product):
        return product.size == self.size

    def __and__(self, other):
        return AndSpecification(self, other)


class NameSpecification:
    def __init__(self, name):
        self.name = name

    def is_satisfied(self, product):
        return product.name == self.name


class AndSpecification:
    def __init__(self, *specs):
        self.specs = specs

    def is_satisfied(self, product):
        return all(spec.is_satisfied(product) for spec in self.specs)