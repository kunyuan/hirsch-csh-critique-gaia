"""Assessment — Post-Retraction Conclusions

Exported conclusions reflecting the overall assessment: the C-S-H
room-temperature superconductivity claim is not confirmed, and
data integrity failures have been identified.
"""

from gaia.lang import claim, deduction

from .fraud_analysis import susceptibility_data_invalid
from .replication import dias_broader_issues, replication_failure

# ---------------------------------------------------------------------------
# Exported conclusion 1: Room-temperature SC NOT confirmed
# ---------------------------------------------------------------------------

rtsc_not_confirmed = claim(
    "Room-temperature superconductivity in the C-S-H system, as claimed by "
    "Snider et al., has NOT been confirmed. The magnetic susceptibility "
    "evidence — essential for establishing bulk SC — was shown to be "
    "unreliable through independent statistical analysis. Two independent "
    "replication attempts by expert groups failed to reproduce the "
    "room-temperature Tc.",
    title="Room-Temperature SC NOT Confirmed in C-S-H",
)

deduction(
    premises=[susceptibility_data_invalid, replication_failure],
    conclusion=rtsc_not_confirmed,
    reason=(
        "Two independent lines of evidence converge: (1) the susceptibility "
        "data are invalid, removing the key evidence for bulk SC; "
        "(2) independent groups failed to replicate the room-temperature Tc. "
        "Together these establish that room-temperature SC in C-S-H has not "
        "been confirmed."
    ),
    prior=0.95,
)

# ---------------------------------------------------------------------------
# Exported conclusion 2: Data integrity failure
# ---------------------------------------------------------------------------

data_integrity_failure = claim(
    "The Snider et al. C-S-H paper exhibited data processing integrity "
    "failures: non-standard background subtraction that statistical analysis "
    "suggests was reversed (adding rather than subtracting background), "
    "'raw' data that were not actually raw, and anomalies present at all "
    "measured pressures. A pattern of data integrity issues was further "
    "established by the subsequent retraction of the Dias group's lutetium "
    "hydride paper.",
    title="Data Processing Integrity Failures Identified",
)

deduction(
    premises=[susceptibility_data_invalid, dias_broader_issues],
    conclusion=data_integrity_failure,
    reason=(
        "The detailed statistical analysis showing data fabrication "
        "combined with a documented pattern of data integrity issues "
        "across Dias group publications confirms systematic data "
        "processing integrity failures."
    ),
    prior=0.95,
)
