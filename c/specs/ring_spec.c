// tinytoast:spec name=ring_slot args=head:u32(0..64),offset:u32(0..64),cap:u32(1..32)
#include <stdbool.h>
int ring_slot(int head, int offset, int cap);
bool tt_requires(int head, int offset, int cap) { return head >= 0 && offset >= 0 && cap > 0; }
int tt_invoke(int head, int offset, int cap) { return ring_slot(head, offset, cap); }
bool tt_ensures(int head, int offset, int cap, int slot) { return slot >= 0 && slot < cap; }
