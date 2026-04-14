"""Fraud Analysis — van der Marel & Hirsch Statistical Analysis

Formalizes the independent statistical analysis by D. van der Marel and
J.E. Hirsch (arXiv:2201.07686) of the magnetic susceptibility data in
Snider et al. (2020). The analysis demonstrated that the background
subtraction procedure was reversed and that the "raw" data were
artificially constructed.
"""

from gaia.lang import claim, contradiction, deduction, support

from csh_superconductivity import susceptibility_observation

# ---------------------------------------------------------------------------
# Leaf claims — statistical analysis findings
# ---------------------------------------------------------------------------

background_subtraction_reversed = claim(
    "Van der Marel and Hirsch (arXiv:2201.07686, 2022) performed a detailed "
    "statistical analysis of the magnetic susceptibility data in Snider et al. "
    "Their key finding: the published data are compatible with a REVERSED "
    "procedure in which a background signal was ADDED to a predetermined "
    "superconducting-like result, rather than subtracted from raw measurements.",
    title="Background Subtraction Procedure Reversed",
)

# ---------------------------------------------------------------------------
# Derived claims — systematic anomalies
# ---------------------------------------------------------------------------

all_pressures_pathological = claim(
    "The van der Marel & Hirsch analysis found that background-corrected "
    "susceptibility data at ALL SIX measured pressures showed statistical "
    "anomalies. Four different proposed data-processing methods were "
    "evaluated; NONE could reproduce the published results from the "
    "supposedly raw data. This indicates systematic data fabrication "
    "rather than an isolated error.",
    title="All Six Pressures Show Pathological Data",
)

support(
    premises=[background_subtraction_reversed],
    conclusion=all_pressures_pathological,
    reason=(
        "If the background subtraction procedure was reversed (adding rather "
        "than subtracting), as the analysis suggests, "
        "then the anomalies should appear at every pressure where the same "
        "procedure was applied — which is exactly what was found."
    ),
    prior=0.92,
)

raw_data_not_raw = claim(
    "The 'measured voltage' data that Snider et al. presented as unprocessed "
    "raw measurements were shown by van der Marel & Hirsch to be NOT raw "
    "data. These data appear to have been artificially constructed, calling "
    "into question the fundamental integrity of the susceptibility "
    "measurements.",
    title="Raw Data Are Not Raw",
)

support(
    premises=[background_subtraction_reversed],
    conclusion=raw_data_not_raw,
    reason=(
        "The statistical analysis revealing reversed background subtraction "
        "implies that what were presented as raw measurements were actually "
        "derived from the predetermined result by adding (not subtracting) "
        "a background — making the 'raw' data a fabricated intermediate."
    ),
    prior=0.90,
)

# ---------------------------------------------------------------------------
# Combined conclusion — susceptibility data invalid
# ---------------------------------------------------------------------------

susceptibility_data_invalid = claim(
    "The magnetic susceptibility data in Snider et al. are unreliable and "
    "cannot be used as evidence for superconductivity. The non-standard, "
    "user-defined background subtraction procedure was not specified in the "
    "paper, the data show statistical signatures of fabrication, and no "
    "valid processing method can reproduce the published results from the "
    "reported raw measurements.",
    title="Susceptibility Data Invalid",
)

deduction(
    premises=[background_subtraction_reversed, all_pressures_pathological, raw_data_not_raw],
    conclusion=susceptibility_data_invalid,
    reason=(
        "Three independent findings — reversed background procedure, "
        "anomalies at all pressures, and fabricated raw data — "
        "establish beyond reasonable doubt that the susceptibility data "
        "are unreliable."
    ),
    prior=0.95,
)

# ---------------------------------------------------------------------------
# Cross-package contradiction: invalid data vs original observation
# ---------------------------------------------------------------------------

contradiction(
    susceptibility_data_invalid,
    susceptibility_observation,
    reason=(
        "The demonstrated invalidity of the susceptibility data "
        "— with reversed background subtraction, anomalies at all pressures, "
        "and fabricated raw data — directly contradicts the reliability of "
        "the diamagnetic signal reported in the original paper."
    ),
    prior=0.93,
)
