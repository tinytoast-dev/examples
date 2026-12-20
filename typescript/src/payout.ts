export type Batch = {
  recipients: number;
  dollarsEach: number;
};

export type Attempt = {
  batch: Batch;
  previous: 'declined' | 'pending' | 'settled';
};

export function retryDollars({ batch, previous }: Attempt): number {
  if (previous === 'settled') return 0;
  if (previous === 'pending') return 0;
  return batch.recipients * batch.dollarsEach;
}
