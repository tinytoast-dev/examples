def qualifies_for_free_shipping(subtotal: int, discount: int) -> bool:
    return subtotal - discount >= 100
