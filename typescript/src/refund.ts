export function proratedRefund({
  planCents,
  daysUsed,
}: {
  planCents: number;
  daysUsed: number;
}): number {
  const boundedDays = Math.min(31, Math.max(0, daysUsed));
  return Math.min(planCents, Math.max(0, Math.round((boundedDays / 31) * planCents)));
}
