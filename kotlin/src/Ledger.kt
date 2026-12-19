object Ledger {
    fun transfer(balanceCents: Int, amountCents: Int): Int {
        if (amountCents <= 0 || amountCents > balanceCents) return balanceCents
        return balanceCents - amountCents
    }
}
