package quota

const BucketCap = 10

func ApplyRequests(costs []int) []int {
	remaining := BucketCap
	out := make([]int, len(costs))
	for i, c := range costs {
		if c > 0 && c <= remaining {
			remaining -= c
		}
		out[i] = remaining
	}
	return out
}
