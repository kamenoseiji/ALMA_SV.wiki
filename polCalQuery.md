# Feature
Polarization Calibrator QuerySelecting calibrators for best polarization accuracy

# Code
https://github.com/kamenoseiji/ALMA_SV/blob/master/polCalQuery.R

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
- CalQU.data : records candidate polarization calibrators, for example:

    |Src |I  |P  |EVPA |UC_L |UC_H |UC_0 |QC_0|
    |:-- |--:|--:|  --:|  --:|  --:|  --:| --:|
    |J1256-0547| 15.7376050415797| 0.866288270242468| -0.897149873595438| -0.400253104686483| 0.469673015524628| 3.00044341535989| 3.18044341535989|
    |J1229+0203| 10.465244086786 |0.337354665272747 |-1.10609391757245 |-0.167396907891899 |0.264796287111593 |2.92044341535989 |3.18044341535989|

##
    Src : source name
    I   : Total flux density [Jy]
    P   : Linearly polarized flux density [Jy]
    EVPA: Electric Vector Position Angle (rad)
    UC_L: Lowest value of U cos 2ψ - Q sin 2ψ during the execution
    UC_H: Highest value of Q cos 2ψ + U sin 2ψ during the execution
    UC_0: LST (rad) when U cos 2ψ - Q sin 2ψ takes the minimum
    QC_0: LST (rad) when Q cos 2ψ + U sin 2ψ takes the minimum


# Algorithm for calibrator selection

1. List candidate calibrators, with properties of name, RADEC, IQUV at given frequency and date.
2. Filter by maxEL < 86º and minEL > 20º
3. Filter by P > threshold
4. Filter by m = P/I > 0.03
5. For each source, calculate mininum and maximum of UCmQS = U cos2ψ − Q sin2ψ within the given duration. Let H and L for the maximum and minimum, respectively.
6. Select the primary calibrator that has the highest score given by H − L.
7. If HL > 0 (i.e. H and L share the same sign), the second calibrator is required to obtain intercept. The second calibrator has the lowest HL < 0.
8. If QCpUS = Q cos2ψ + U sin2ψ = 0 won't happen in both calibrators, the 3rd calibrator is required by minimum max(QCpUS) × min(QCpUS) < 0.
9. Output: the primary and the second calibrator
