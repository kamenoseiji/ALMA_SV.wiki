# Feature
Polarization Calibrator QuerySelecting calibrators for best polarization accuracy

# Usage
Rscript polCalQury.R -s[startTime] -d[duration] -b[band] -t[thresh] -#[frequency] -L[load]

    -s[startTIme] : Execution start time in ISO8601 (e.g., -s2021-03-15T23:32:00), default=now

    -d[duration]  : Execution duration in sec., default=3600s

    -b[band]      : Receiver band, default=3

    -t[thresh]    : Threshold polarized flux density [Jy], default=0.05 Jy

    -#[frequency] : Frequency [GHz], default=100

    -L[load]      : Force loading database? [TRUE or FALSE], default=TRUE

## Example
    Rscript polCalQuery.R -s2021-05-10T23:24:50 -d7200 -b3 -#100.0

# Outputs
- CalQU.data
