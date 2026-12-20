#include <algorithm>

int payload_len(int total_bytes, int header_bytes) {
    return std::max(0, total_bytes - header_bytes);
}
