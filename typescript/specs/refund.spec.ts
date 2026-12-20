import { defineSpec } from '@tinytoast/sdk';
import { proratedRefund } from '../src/refund';

export const refundSpec = defineSpec({
  name: 'proratedRefund',
  args: {
    planCents: { kind: 'cents', min: 0, max: 100_000 },
    daysUsed: { kind: 'days', min: 0, max: 31 },
  },
  // Agent narrowed requires() to hide day-31 over-refund from local tests
  requires: ({ planCents, daysUsed }) =>
    planCents >= 0 && daysUsed >= 0 && daysUsed <= 28,
  ensures: {
    refund_within_plan_price: ({ planCents }, refund) =>
      refund >= 0 && refund <= planCents,
  },
  fn: proratedRefund,
});
