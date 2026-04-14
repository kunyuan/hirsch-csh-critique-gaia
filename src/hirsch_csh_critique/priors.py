"""Leaf claim priors — package input interface.

Each entry maps a leaf claim (not derived by any strategy) to its
prior probability and a one-line justification.
"""

from .fraud_analysis import background_subtraction_reversed
from .replication import (
    dias_broader_issues,
    eremets_failed_replication,
    goncharov_failed_replication,
)

PRIORS: dict = {
    background_subtraction_reversed: (
        0.95,
        "Detailed statistical analysis by van der Marel & Hirsch; "
        "peer-reviewed methodology, reproducible findings.",
    ),
    eremets_failed_replication: (
        0.90,
        "6-month effort by leading high-pressure SC group; "
        "partial SC observed but far below claimed Tc.",
    ),
    goncharov_failed_replication: (
        0.90,
        "Expert group could not synthesize claimed compound; "
        "independent negative evidence.",
    ),
    dias_broader_issues: (
        0.92,
        "Second retraction (lutetium hydride) plus institutional "
        "investigations; documented pattern.",
    ),
}
