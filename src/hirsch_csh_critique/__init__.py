"""Critique of Room-Temperature Superconductivity Claim in C-S-H

Cross-package critique of Snider et al. (Nature 586, 373, 2020) based on:
- Van der Marel & Hirsch statistical analysis (arXiv:2201.07686)
- Eremets group failed replication (Max Planck Institute)
- Goncharov group failed replication (Carnegie Institution)
- Dias group broader data integrity pattern

This package imports claims from csh-superconductivity-gaia and uses
Gaia's contradiction() operator to attack them with critique evidence.
"""

# Fraud analysis — van der Marel & Hirsch
from .fraud_analysis import (
    all_pressures_pathological,
    background_subtraction_reversed,
    raw_data_not_raw,
    susceptibility_data_invalid,
)

# Replication failures
from .replication import (
    dias_broader_issues,
    eremets_failed_replication,
    goncharov_failed_replication,
    replication_failure,
)

# Assessment conclusions
from .assessment import (
    data_integrity_failure,
    rtsc_not_confirmed,
)

# Exported conclusions — cross-package interface
__all__ = [
    "rtsc_not_confirmed",
    "data_integrity_failure",
    "susceptibility_data_invalid",
]
