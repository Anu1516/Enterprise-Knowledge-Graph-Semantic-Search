"""Dynamic Pricing Models"""
import pandas as pd

class PricingModel:
    def __init__(self, base_prices):
        self.base_prices = base_prices

    def calculate_volume_discount(self, quantity):
        """Calculate volume-based discount"""
        if quantity >= 1000:
            return 0.20
        elif quantity >= 500:
            return 0.15
        elif quantity >= 100:
            return 0.10
        else:
            return 0.0

    def calculate_final_price(self, item_name, quantity):
        """Calculate final price with discounts"""
        base_price = self.base_prices.get(item_name, 100)
        discount = self.calculate_volume_discount(quantity)
        final_price = base_price * (1 - discount)
        return round(final_price * quantity, 2)

if __name__ == "__main__":
    print("Pricing Model Module")
