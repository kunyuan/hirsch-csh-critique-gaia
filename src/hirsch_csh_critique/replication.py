"""Replication Failures — Independent Attempts to Reproduce C-S-H Results

Formalizes the failed replication attempts by the Eremets group (Max Planck
Institute) and Goncharov group (Carnegie Institution), plus broader data
integrity context from subsequent Dias group retractions.
"""

from gaia.lang import claim, contradiction, deduction

from csh_superconductivity import room_temperature_sc

# ---------------------------------------------------------------------------
# Leaf claims — failed replications
# ---------------------------------------------------------------------------

eremets_failed_replication = claim(
    "The Eremets group at the Max Planck Institute spent 6 months attempting "
    "to replicate the C-S-H results. They observed superconductivity in "
    "some C-S-H samples only up to approximately 200 K — far below the "
    "claimed 287.7 K room-temperature Tc. This is consistent with "
    "conventional hydride superconductivity in the pressure range but "
    "NOT with the room-temperature claims.",
    title="Eremets Group Failed Replication",
)

goncharov_failed_replication = claim(
    "The Goncharov group at the Carnegie Institution could not synthesize "
    "any C-S-H compound undergoing the structural transition at the "
    "pressure claimed by Snider et al. They were unable to reproduce "
    "even the starting material conditions for the claimed "
    "room-temperature superconductor.",
    title="Goncharov Group Failed Replication",
)

dias_broader_issues = claim(
    "A subsequent paper by Ranga Dias's group claiming superconductivity in "
    "nitrogen-doped lutetium hydride (Nature 2023) was also retracted. Dias "
    "faced investigations for data integrity issues across multiple "
    "publications, establishing a pattern of questionable data practices.",
    title="Dias Group Broader Data Integrity Issues",
)

# ---------------------------------------------------------------------------
# Combined replication failure
# ---------------------------------------------------------------------------

replication_failure = claim(
    "Two independent expert groups (Eremets and Goncharov), both with "
    "extensive experience in high-pressure hydride superconductivity, "
    "failed to replicate the room-temperature Tc claimed by Snider et al. "
    "The Eremets group found Tc limited to ~200 K, and the Goncharov "
    "group could not even synthesize the claimed compound.",
    title="Independent Replication Failures",
)

deduction(
    premises=[eremets_failed_replication, goncharov_failed_replication],
    conclusion=replication_failure,
    reason=(
        "Two independent failures to replicate — one achieving only Tc ~ 200 K "
        "and the other unable to synthesize the compound at all — constitute "
        "strong negative evidence against the room-temperature SC claim."
    ),
    prior=0.90,
)

# ---------------------------------------------------------------------------
# Cross-package contradiction: replication failure vs original claim
# ---------------------------------------------------------------------------

contradiction(
    replication_failure,
    room_temperature_sc,
    reason=(
        "If room-temperature SC in C-S-H were real, expert groups with "
        "extensive high-pressure experience should be able to reproduce it. "
        "Two independent failures — one finding Tc limited to ~200 K and "
        "the other unable to even make the compound — directly contradict "
        "the original claim."
    ),
    prior=0.85,
)
