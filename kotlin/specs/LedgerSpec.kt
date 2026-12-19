// tinytoast:spec name=Ledger.transfer args=balanceCents:cents(0..10000),amountCents:cents(0..10000)
object LedgerSpec {
    fun requires(balanceCents: Int, amountCents: Int): Boolean =
        balanceCents >= 0 && amountCents >= 0

    fun invoke(balanceCents: Int, amountCents: Int): Int =
        Ledger.transfer(balanceCents, amountCents)

    fun ensures(balanceCents: Int, amountCents: Int, remainingCents: Int): Boolean =
        remainingCents >= 0 && remainingCents <= balanceCents
}
