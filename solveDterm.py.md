# Feature
Solve for antenna-based D-term spectra, for XY phase, and for Stokes parameters of calibrators.

# Requirements
* Scans for polarization calibrators with full-polarization products. Stokes parameters of the calibrators must be a priori known via [Grid Monitoring](http://www.alma.cl/~skameno/AMAPOLA/).
* [R statistical language](https://cran.r-project.org) version 3.5.4 or later
* Bandpass table (via checkBP) and Tsys table (via checkPolCalScans) must be generated in advance.
* The script processes a single MS file. Concatenate, in advance, multiple MSs for a polarization session. See [BBsplit](https://github.com/kamenoseiji/ALMA_SV/wiki/BBsplit) page.

# Usage
Prepare a running script (e.g. solveDtermExec.py) that describes for example:

    BBList = ['BB1','BB2','BB3','BB4']
    SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
    R_DIR = '/usr/bin/'
    wd = './'
    antFlag = []
    spwList = [0]
    scanList = [3,9,29, 37, 51, 66, 70, 91, 99]
    BPscan = 3
    refantName = 'DA61'
    for BB in BBList:
        prefix = BB
        BPprefix = BB
        XYprefix = BB
        execfile(SCR_DIR + 'solveDterm.py')
    #


then, run with a command:

    casa -c solveDtermExec.py

# Outputs
- PDF file for cross correlation plot (e.g. [BB1-SPW0-DA61QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BB1-SPW0-DA61QUXY.pdf) )
- PDF file for XY cross-polarization products vs. U cos2ψ - Q sin2ψ plot (e.g. [XY_BB1-REFDA61-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/XY_BB1-REFDA61-SPW0.pdf) )
- PDF file for D-term spectra (e.g. [D_BB1-REFDA61-Dspec.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/D_BB1-REFDA61-Dspec.pdf) )
- PDF file for full-Stokes spectra (e.g. [SP_BB1-REFDA61-J1256-0547-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/SP_BB1-REFDA61-J1256-0547-SPW0.pdf) )
- npy