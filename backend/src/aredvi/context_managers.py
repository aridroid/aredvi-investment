class StockResource:
    def __enter__(self):
        print("Opening stock resource")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing stock resource")
        return False