export function qualifiesForFreeShipping(subtotal: number, discount: number): boolean {
  return subtotal - discount >= 100;
}
