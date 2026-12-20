// tinytoast:spec name=payload_len args=totalBytes:u32(0..4096),headerBytes:u32(0..512)
int payload_len(int total_bytes, int header_bytes);
bool tt_requires(int total_bytes, int header_bytes) { return total_bytes >= 0 && header_bytes >= 0; }
int tt_invoke(int total_bytes, int header_bytes) { return payload_len(total_bytes, header_bytes); }
bool tt_ensures(int total_bytes, int header_bytes, int len) { return len >= 0 && len <= total_bytes; }
