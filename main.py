import random

class Product:
    def __init__(self, name, category, base_demand):
        self.name = name
        self.category = category
        self.base_demand = base_demand # Represents general market demand

    def __repr__(self):
        return f"{self.name} ({self.category})"

class Store:
    def __init__(self, name, max_stock_items=5):
        self.name = name
        self.max_stock_items = max_stock_items
        self.stocked_products = []

    def decide_products_to_stock(self, available_products):
        raise NotImplementedError("Subclasses must implement this method")

    def display_stock(self):
        print(f"\n--- {self.name} Stock ---")
        if not self.stocked_products:
            print("No products currently stocked.")
        for product in self.stocked_products:
            print(f"- {product.name}")

class KiranaStore(Store):
    def __init__(self, name, neighborhood_profile, max_stock_items=7):
        super().__init__(name, max_stock_items)
        self.neighborhood_profile = neighborhood_profile # e.g., {"demographics": "young families", "events": ["Ramazan"]}

    def decide_products_to_stock(self, available_products):
        # Kirana store logic: relies on local knowledge and customer relationships
        product_scores = {}
        for product in available_products:
            score = product.base_demand # Start with general demand

            # Boost products based on neighborhood demographics (e.g., young families need baby products)
            if "young families" in self.neighborhood_profile.get("demographics", "") and product.category == "baby":
                score += 10 
            # Boost products based on upcoming local events/festivals (e.g., Ramazan needs dates)
            if "Ramazan" in self.neighborhood_profile.get("events", []) and product.category == "festival_special":
                score += 15 
            if "school_season" in self.neighborhood_profile.get("events", []) and product.category == "school_supplies":
                score += 12

            product_scores[product] = score

        # Select top products based on their calculated scores
        sorted_products = sorted(product_scores.items(), key=lambda item: item[1], reverse=True)
        self.stocked_products = [item[0] for item in sorted_products[:self.max_stock_items]]
        print(f"{self.name} decided to stock products based on its local neighborhood profile: {self.neighborhood_profile}")


class FastCommerceStore(Store):
    def __init__(self, name, global_sales_data, max_stock_items=7):
        super().__init__(name, max_stock_items)
        self.global_sales_data = global_sales_data # e.g., {"top_categories": ["snacks"], "seasonal_boosts": {"summer": "dessert"}}

    def decide_products_to_stock(self, available_products):
        # Fast Commerce store logic: relies on broader data analytics and algorithms
        product_scores = {}
        for product in available_products:
            score = product.base_demand # Start with general demand

            # Boost products based on global top-selling categories
            if product.category in self.global_sales_data.get("top_categories", []):
                score += 7 

            # Boost products based on current seasonal trends (global)
            current_season = "summer" # Simplified for example
            if product.category == self.global_sales_data.get("seasonal_boosts", {}).get(current_season):
                score += 10 

            # Add a small random factor to simulate market volatility/algorithm variations
            score += random.randint(0, 3)

            product_scores[product] = score

        # Select top products based on their calculated scores
        sorted_products = sorted(product_scores.items(), key=lambda item: item[1], reverse=True)
        self.stocked_products = [item[0] for item in sorted_products[:self.max_stock_items]]
        print(f"{self.name} decided to stock products based on global sales data and algorithms.")


# --- Main simulation ---
if __name__ == "__main__":
    # Define a set of available products
    all_products = [
        Product("Milk (Full Fat)", "dairy", 8),
        Product("Diaper Brand X", "baby", 7),
        Product("Dates (Medjool)", "festival_special", 4),
        Product("Energy Drink", "beverages", 6),
        Product("Notebooks (A4)", "school_supplies", 5),
        Product("Organic Yogurt", "dairy", 6),
        Product("Snack Bar (Granola)", "snacks", 9),
        Product("Pain Reliever", "health", 7),
        Product("Ice Cream (Vanilla)", "dessert", 5),
        Product("Special Sweets Box", "festival_special", 3),
        Product("Juice Box (Apple)", "beverages", 6),
        Product("Cereal (Kids)", "baby", 6),
        Product("Sunscreen", "health", 4),
    ]

    # --- Kirana Store Example ---
    # Simulate a Kirana store in a neighborhood with young families and an upcoming Ramazan festival
    kirana_neighborhood_profile = {
        "demographics": "young families",
        "events": ["Ramazan"]
    }
    kirana_store = KiranaStore("Ayşe'nin Bakkalı", kirana_neighborhood_profile, max_stock_items=7)
    kirana_store.decide_products_to_stock(all_products) # Kirana uses local insights for product selection
    kirana_store.display_stock()

    # --- Fast Commerce Store Example ---
    # Simulate a Fast Commerce store using broad global sales data and seasonal trends
    fast_commerce_global_data = {
        "top_categories": ["snacks", "beverages", "dairy"],
        "seasonal_boosts": {"summer": "dessert"} # Ice cream for summer
    }
    fast_commerce_store = FastCommerceStore("Hızlı Market", fast_commerce_global_data, max_stock_items=7)
    fast_commerce_store.decide_products_to_stock(all_products) # Fast Commerce uses data analytics for product selection
    fast_commerce_store.display_stock()

    print("\n--- Comparison ---")
    print("Notice how 'Ayşe'nin Bakkalı' (Kirana) prioritizes items like 'Diaper Brand X' and 'Dates' due to local family demographics and upcoming Ramazan.")
    print("Whereas 'Hızlı Market' (Fast Commerce) focuses more on generally popular categories like 'Snack Bar' and 'Milk', and 'Ice Cream' for summer, based on broader data.")