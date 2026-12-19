package quota

// tinytoast:spec name=ApplyRequests args=costs:intArray(0..6,0..5)
func CheckQuota(costs []int) (bool, []int) {
	out := ApplyRequests(costs)
	if len(out) != len(costs) {
		return false, out
	}
	for i, rem := range out {
		if rem < 0 || rem > BucketCap {
			return false, out
		}
		if i > 0 && out[i] > out[i-1] {
			return false, out
		}
	}
	return true, out
}
