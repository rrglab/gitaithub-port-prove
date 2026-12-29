"""Gebyrberegning. Tariff v2."""

SATS = 0.25


def gebyr(belop):
    """Gebyr for et belop, etter gjeldende sats."""
    return round(belop * SATS, 2)


def total_med_gebyr(belop):
    """Total aa betale, belop pluss gebyr.

    Eksempel: total_med_gebyr(1000) er 1250.0 med sats 0,25 (tariff v2).
    """
    return belop + gebyr(belop)
