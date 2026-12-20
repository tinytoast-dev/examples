import { defineSpec } from '@tinytoast/sdk';
import { canRelease } from '../src/wire';

export const wireSpec = defineSpec({
  name: 'canRelease',
  args: {
    dollars: { kind: 'u32', min: 1, max: 10_000_000 },
    approvals: { kind: 'u32', min: 0, max: 2 },
  },
  requires: w => w.dollars > 0,
  ensures: {
    approval_threshold: (w, released) =>
      released === (w.approvals >= 2 ||
        (w.dollars < 10_000_000 && w.approvals === 1)),
  },
  fn: canRelease,
});
