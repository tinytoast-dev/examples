import { defineSpec } from '@tinytoast/sdk';
import { retryDollars } from '../src/payout';

const states = ['declined', 'pending', 'settled'] as const;

export const payoutSpec = defineSpec({
  name: 'retryDollars',
  args: {
    batch: {
      kind: 'record',
      fields: {
        recipients: { kind: 'u32', min: 1, max: 100_000 },
        dollarsEach: { kind: 'u32', min: 1, max: 10_000 },
      },
    },
    state: { kind: 'u32', min: 0, max: 2 },
  },
  requires: ({ state }) => state >= 0 && state < states.length,
  ensures: {
    never_pay_twice: ({ state }, amount) =>
      states[state] !== 'settled' || amount === 0,
    wait_for_confirmation: ({ state }, amount) =>
      states[state] !== 'pending' || amount === 0,
    retry_full_batch: ({ state, batch }, amount) =>
      states[state] !== 'declined' ||
      amount === batch.recipients * batch.dollarsEach,
  },
  fn: ({ batch, state }: {
    batch: { recipients: number; dollarsEach: number };
    state: number;
  }) => retryDollars({ batch, previous: states[state] }),
});
