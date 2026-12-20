export interface Customer {
  grandfathered: boolean;
  seats: number;
  originalPriceCents: number;
}

export function calculateMonthlyPrice(customer: Customer): number {
  if (customer.grandfathered) {
    return customer.originalPriceCents;
  }
  return customer.seats * 2500;
}
