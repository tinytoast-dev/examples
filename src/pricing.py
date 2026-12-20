def calculate_monthly_price(customer: dict) -> int:
    if customer["grandfathered"]:
        return customer["original_price_cents"]
    return customer["seats"] * 2500
