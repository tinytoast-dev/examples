int ring_slot(int head, int offset, int cap) {
    return (head + offset) % cap;
}
