This page describes polarimetry procedure for a standard ALMA polarization session that consists of two or three ExecBlocks. For polarimetry of VLBI (phased-ALMA) session, visit another page.

# Preparation
* Follow the Initial Setup section in the [Usage of scripts in ALMA_SV](https://github.com/kamenoseiji/ALMA_SV/wiki/Usage-of-scripts-in-ALMA_SV) page.
* Put ASDMs on a working directory with an enough disk space, more than 5 times as wide as the total volume of ASDMs.

# Overview of polarimetry
The procedure consists of five steps.

1. [BBsplit](https://github.com/kamenoseiji/ALMA_SV/wiki/BBsplit) : Import ASDM, split SPWs, and concatenate ASDMs
2. [checkPolCalScans](https://github.com/kamenoseiji/ALMA_SV/wiki/checkPolCalScans.py) : Browse polarization scans and find the best scan for bandpass calibration. Tsys table is also generated.
3. [checkBP](https://github.com/kamenoseiji/ALMA_SV/wiki/checkBP.py) : Generate antenna-based bandpass table.
4. [checkGain](https://github.com/kamenoseiji/ALMA_SV/wiki/checkGain.py) : Generate antenna-based gain table.
5. [solveDterm](https://github.com/kamenoseiji/ALMA_SV/wiki/solveDterm.py) : Solve for antenna-based D-term spectra, XY phase, and measure Stokes spectra.

# Step-by-step procedure
Here is an example procedure using a public-open science ALMA archive. The project code 2016.1.00415.S consists of two ExecBlocks [uid___A002_Xc20718_X3af7](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/uid___A002_Xc20718_X3af7.listobs) and [uid___A002_Xc20718_X3d29](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/uid___A002_Xc20718_X3d29.listobs). See listobs through the link. This is a band-3 project. The 1st ExecBlock (uid___A002_Xc20718_X3af7) and the 2nd employ SPWs of [17, 19, 21, 23] and [5, 7, 9, 11] for full-polarization scans, respectively. AtmCal scans use the same SPWs for full-polarization scans. The target source and the polarization calibrator are M87 and J1256-0547 (a.k.a. 3C 279), respectively.

## 1. BBsplit
The script [BBsplit.py](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/Scripts/BBsplit.py) describes list of ASDMs and SPWs for each BB. It converts ASDM to MS, sprit SPWs, and concatenate two ExecBlocks into one. Then, four MS files (BB1.ms, BB2.ms, BB3.ms, and BB4.ms) for each BB will be generated.

    prefixList = ['uid___A002_Xc20718_X3af7', 'uid___A002_Xc20718_X3d29']
    for prefix in prefixList:
        importasdm(prefix)
        listobs(prefix+'.ms', spw='', scan='', verbose=True, listfile=prefix+'.listobs')
    #
    BB_spw = [['17','5'],['19','7'],['21','9'],['23','11']]
    for BB_index in range(4):
        comvis = []
        BBSPW = BB_spw[BB_index]
        for file_index in range(len(prefixList)):
            prefix = prefixList[file_index]
            split(prefix+'.ms', outputvis=prefix+'BB' + `BB_index + 1` + '.ms', spw=BBSPW[file_index], datacolumn='DATA')
            comvis.append(prefix + 'BB' + `BB_index + 1` + '.ms')
        #
        concat(vis=comvis, freqtol='0.5MHz', dirtol='0.1arcsec', concatvis='BB' + `BB_index + 1` + '.ms')
    #
    for BB_index in range(4):
        prefix = 'BB' + `BB_index + 1`
        listobs(prefix+'.ms', spw='', scan='', verbose=True, listfile=prefix+'.listobs')
    #
    for BB_index in range(4):
        for file_index in range(len(prefixList)):
            prefix = prefixList[file_index]
            os.system('rm -rf ' + prefix+'.ms')
            os.system('rm -rf ' + prefix + 'BB' + `BB_index + 1` + '.ms')
        #
    #


## 2. checkPolCalScans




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
