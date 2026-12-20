export type Wire = {
  dollars: number;
  approvals: number;
};

export function canRelease(wire: Wire) {
  const required =
    wire.dollars < 10_000_000 ? 1 : 2;

  return wire.approvals >= required;
}
