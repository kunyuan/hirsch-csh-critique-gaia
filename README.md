# Critique of Room-Temperature Superconductivity Claim in C-S-H

> **Primary source:** D. van der Marel & J.E. Hirsch. ""; *arXiv:2201.07686* (2022).
>
> **Replication failures:** Eremets group (Max Planck Institute); Goncharov group (Carnegie Institution).
>
> **Target:** Snider, E. et al. "Room-temperature superconductivity in a carbonaceous sulfur hydride." *Nature* **586**, 373--377 (2020). **RETRACTED** 26 September 2022.

> [!NOTE]
> This is a cross-package critique. It imports claims from [csh-superconductivity-gaia](https://github.com/kunyuan/csh-superconductivity-gaia) and uses Gaia's `contradiction()` operator to drive their beliefs down based on fraud analysis and replication failures. The C-S-H package formalizes the original paper at face value; this package attacks it.

## Summary

Van der Marel and Hirsch performed a detailed statistical analysis of the magnetic susceptibility data in Snider et al. (2020). They found that the background subtraction procedure was *reversed* -- background was added to a predetermined superconducting-like result, not subtracted from raw measurements. All six pressure points showed statistical anomalies, and the "raw" data appeared artificially constructed. Independently, the Eremets group (6 months of effort) found C-S-H superconductivity only up to ~200 K, and the Goncharov group could not synthesize the claimed compound at all. Nature retracted the paper in September 2022.

This package demonstrates Gaia's cross-package reasoning: `contradiction()` operators targeting imported claims cause their beliefs to collapse from the C-S-H package's face-value priors.

## Overview

> [!TIP]
> **Reasoning graph information gain: `0.6 bits`**
>
> Total mutual information between leaf premises and exported conclusions -- measures how much the reasoning structure reduces uncertainty about the results.

```mermaid
---
config:
  flowchart:
    rankSpacing: 80
    nodeSpacing: 30
---
graph TB
    background_subtraction_reversed["Background Subtraction Procedure Reversed\n(0.95 → 0.81)"]:::premise
    susceptibility_data_invalid["★ Susceptibility Data Invalid\n(0.50 → 0.74)"]:::exported
    eremets_failed_replication["Eremets Group Failed Replication\n(0.90 → 0.86)"]:::premise
    goncharov_failed_replication["Goncharov Group Failed Replication\n(0.90 → 0.86)"]:::premise
    dias_broader_issues["Dias Group Broader Data Integrity Issues\n(0.92 → 0.92)"]:::premise
    rtsc_not_confirmed["★ Room-Temperature SC NOT Confirmed in C-S-H\n(0.50 → 0.80)"]:::exported
    data_integrity_failure["★ Data Processing Integrity Failures Identified\n(0.50 → 0.84)"]:::exported
    susceptibility_observation["Diamagnetic Susceptibility Signal (foreign)\n(0.80 → 0.13)"]:::foreign
    room_temperature_sc["Room-Temperature SC in C-S-H (foreign)\n(0.50 → 0.09)"]:::foreign
    replication_failure["Independent Replication Failures\n(0.50 → 0.82)"]:::premise
    strat_0(["infer\n0.04 bits"]):::weak
    background_subtraction_reversed --> strat_0
    strat_0 --> susceptibility_data_invalid
    strat_1(["infer\n0.29 bits"]):::weak
    dias_broader_issues --> strat_1
    susceptibility_data_invalid --> strat_1
    strat_1 --> data_integrity_failure
    strat_2(["infer\n0.25 bits"]):::weak
    eremets_failed_replication --> strat_2
    goncharov_failed_replication --> strat_2
    susceptibility_data_invalid --> strat_2
    strat_2 --> rtsc_not_confirmed
    strat_3(["infer"]):::weak
    eremets_failed_replication --> strat_3
    goncharov_failed_replication --> strat_3
    strat_3 --> replication_failure
    oper_0{{"contradiction"}}:::contra
    susceptibility_data_invalid --- oper_0
    susceptibility_observation --- oper_0
    oper_1{{"contradiction"}}:::contra
    replication_failure --- oper_1
    room_temperature_sc --- oper_1

    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef exported fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
    classDef foreign fill:#fff0f0,stroke:#cc4444,stroke-width:2px,stroke-dasharray: 8 4,color:#333
```

## Cross-Package Contradiction Results

The two contradiction operators drive the imported C-S-H claims to very low beliefs:

| Foreign Claim (from C-S-H) | C-S-H Belief | This Package Belief | Contradiction Source |
|-----------------------------|--------------|---------------------|---------------------|
| susceptibility_observation | 0.80 (leaf prior) | **0.13** | susceptibility_data_invalid (0.74) |
| room_temperature_sc | 0.77 (inferred) | **0.09** | replication_failure (0.82) |

This demonstrates the epistemological power of the contradiction operator: well-supported critique evidence can collapse face-value claims to near-zero.

## Reasoning Structure

### Susceptibility data are invalid (belief: 0.74)

Three lines of evidence from the van der Marel & Hirsch analysis converge:
- **Background subtraction reversed** (belief 0.81): Statistical analysis shows data compatible with reversed procedure -- background *added* to a predetermined result.
- **All six pressures pathological** (belief 0.81): Anomalies are systematic, not isolated. No valid processing method reproduces published results.
- **Raw data not raw** (belief 0.79): "Measured voltage" data were artificially constructed.

### Room-temperature SC not confirmed (belief: 0.80)

Two independent lines of evidence:
- **Invalid susceptibility data** (belief 0.74): The key evidence for bulk superconductivity is unreliable.
- **Replication failures** (belief 0.82): Eremets group found Tc limited to ~200 K; Goncharov group could not synthesize the compound.

### Data integrity failures identified (belief: 0.84)

The highest-belief conclusion. Combines demonstrated susceptibility data fabrication with the Dias group's documented pattern of data integrity issues (second retraction + institutional investigations).

## Conclusions

| Label | Content | Prior | Belief |
|-------|---------|-------|--------|
| data_integrity_failure | Data processing integrity failures identified in Snider et al. | 0.50 | 0.84 |
| rtsc_not_confirmed | Room-temperature SC in C-S-H has NOT been confirmed | 0.50 | 0.80 |
| susceptibility_data_invalid | Magnetic susceptibility data are unreliable | 0.50 | 0.74 |
