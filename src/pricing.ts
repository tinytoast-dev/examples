export interface Customer {
  grandfathered: boolean;
  seats: number;
  originalPriceCents: number;
}

export function calculateMonthlyPrice(customer: Customer): number {
  return customer.seats * 2500;
}
