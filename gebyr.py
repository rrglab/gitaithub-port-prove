"""Gebyrberegning. Tariff v1."""

SATS = 0.10


def gebyr(belop):
    """Gebyr for et belop, etter gjeldende sats."""
    return round(belop * SATS, 2)


def total_med_gebyr(belop):
    """Total aa betale, belop pluss gebyr.

    Eksempel: total_med_gebyr(1000) er 1100.0 med sats 0,10 (tariff v1).
    """
    return belop + gebyr(belop)
