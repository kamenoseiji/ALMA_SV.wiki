This page describes polarimetry procedure for a standard ALMA polarization session that consists of two or three ExecBlocks. For polarimetry of VLBI (phased-ALMA) session, visit [another page](https://github.com/kamenoseiji/ALMA_SV/wiki/PolCal-for-a-phased-ALMA-(VLBI)-Session).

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


After concatenation, listobs files are also generated.
[BB1.listobs](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/BB1.listobs)
[BB2.listobs](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/BB2.listobs)
[BB3.listobs](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/BB3.listobs)
[BB4.listobs](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/BB4.listobs)

## 2. checkPolCalScans
This is a screening process to check scans for polarization calibration. The running script [checkPol.py](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/Scripts/checkPol.py) is below.

    SCR_DIR = '/users/skameno/ALMA_SV/'
    R_DIR = '/usr/bin/'
    wd = './'
    PLOTTAU = False
    PLOTTSYS = False
    QUMODEL = True
    if 'spwNames' in locals(): del(spwNames)
    prefix = 'BB1'; execfile(SCR_DIR + 'checkPolCalScans.py')
    prefix = 'BB2'; execfile(SCR_DIR + 'checkPolCalScans.py')
    prefix = 'BB3'; execfile(SCR_DIR + 'checkPolCalScans.py')
    prefix = 'BB4'; execfile(SCR_DIR + 'checkPolCalScans.py')

The script shows messages BPquality that is proportional to the XY cross-polarization product given by U cos2ψ - Q sin2ψ.

    ---Checking spectral windows with atmCal for BB1
      RB_03: atmSPW=[0] bpSPW=[0]
    ---Checking source list
    Scan03 : J1256-0547 AZ=  61.2 EL=58.6 PA=  44.1 dPA= 0.09 pRes=-0.53 BPquality=92.8052 EQquality=    30
    Scan05 : J1229+0203 AZ=  39.8 EL=58.6 PA=  26.1 dPA= 0.44 pRes=-0.18 BPquality=34.6675 EQquality=   135
    Scan07 : J1256-0547 AZ=  58.6 EL=60.3 PA=  42.2 dPA= 0.10 pRes=-0.41 BPquality=74.6951 EQquality=    32
    Scan09 : J1242+0941 AZ=  34.8 EL=51.3 PA=  22.2 dPA= 0.04 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan12 : J1242+0941 AZ=  32.1 EL=52.4 PA=  19.7 dPA= 0.04 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan14 : J1242+0941 AZ=  29.4 EL=53.2 PA=  17.2 dPA= 0.05 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan17 : J1242+0941 AZ=  26.3 EL=54.1 PA=  14.5 dPA= 0.05 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan19 : J1242+0941 AZ=  23.4 EL=54.8 PA=  11.8 dPA= 0.05 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan22 : J1242+0941 AZ=  21.8 EL=55.2 PA=  10.3 dPA= 0.05 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan24 : J1256-0547 AZ=  43.1 EL=67.4 PA=  29.2 dPA= 0.22 pRes= 0.39 BPquality=80.0203 EQquality=    43
    Scan26 : J1242+0941 AZ=  19.7 EL=55.6 PA=   8.3 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan28 : J1256-0547 AZ=  40.3 EL=68.2 PA=  26.7 dPA= 0.25 pRes= 0.54 BPquality=112.4308 EQquality=    45
    Scan30 : J1242+0941 AZ=  17.1 EL=56.1 PA=   5.9 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan33 : J1242+0941 AZ=  13.7 EL=56.5 PA=   2.7 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan35 : J1242+0941 AZ=  10.3 EL=56.9 PA=  -0.3 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan38 : J1242+0941 AZ=   6.8 EL=57.2 PA=  -3.7 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan40 : J1242+0941 AZ=   4.9 EL=57.3 PA=  -5.4 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan42 : J1256-0547 AZ=  18.4 EL=72.0 PA=   6.9 dPA= 0.41 pRes= 1.50 BPquality=331.5005 EQquality=    89
    Scan45 : J1242+0941 AZ=   0.0 EL=57.4 PA=  -9.9 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan47 : J1242+0941 AZ=  -0.9 EL=57.4 PA= 349.2 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan49 : J1256-0547 AZ=   8.1 EL=72.7 PA=  -2.5 dPA= 0.45 pRes= 1.74 BPquality=386.5912 EQquality=   203
    Use J1256-0547 [Scan49 EL=72.7 deg] 2017/07/13/21:50:36 as Bandpass Calibrator
    Use J1256-0547 [Scan49 EL=72.7 deg] 2017/07/13/21:50:36 as Gain Equalizer

Then, we get Scan 49 is the best scan for bandpass calibration. The script also generates Tsys and Trx table. The log file records Trx values for all atmCal scans. Looking the log file, we get to know that DV22 should be flagged out because of unbalanced Trx between X- and Y-polarizations.
DA61 and DA65 shows unrealistic (negative) Trx in some scans. We flag out them, too.

[BB1-RB_03-Tsys.log](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/BB1-RB_03-Tsys.log)

## 3. checkGain
This process generates antenna-based gain table. The running script [checkGain.py](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/Scripts/checkGain.py) is below.

    SCR_DIR = '/users/skameno/ALMA_SV/'
    R_DIR = '/usr/bin/'
    wd = './'
    polName = ['XX','XY','YX','YY']
    PLOTFMT = 'pdf'
    antFlag = ['DV22']
    scanList = [3,7,24,28,42,49]
    prefix = 'BB1'
    spw = 0
    execfile(SCR_DIR + 'checkGain.py')
    antFile = prefix + '.Ant.npy'
    timeFile = prefix + '-SPW' + `spw` + '.TS.npy'
    GainFile = prefix + '-SPW' + `spw` + '.GA.npy'
    PolList = ['Pol X', 'Pol Y']
    execfile(SCR_DIR + 'plotGain.py')

The scanList parameter describes polarization calibration scans to check. The script generates a PDF that plots antenna-based complex gain solutions (amplitude and phase). If you find any particular antenna that shows unbalanced amplitude between two polarizations, very low amplitude compared with other antennas, large phase variation, etc., flag it for later processes.

[GA_BB1-SPW0.GA.npy.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/GA_BB1-SPW0.GA.npy.pdf)

![Antenna-based gain plot](GA_BB1-SPW0.GA.png)

In the plot, we can identify unexpected amplitude degladation in DA65. Thus, we flag out this antenna for later processes.

## 4. checkBP
This process generates antenna-based bandpass table. The script automatically select the best reference antenna that locates near the array center. While X-polarization phase of the reference antenna is fixed to 0, that of Y-polarization is given by XY cross correlation. However, the Y-polarization phase involves 180º ambiguity. This will be resolved in the next step.

The running script [checkBPexec.py](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/Scripts/checkBPexec.py) is below.

    SCR_DIR = '/users/skameno/ALMA_SV/'
    wd = './'
    DELAYCAL = False
    BPPLOT   = True
    antFlag = ['DA61', 'DA65','DV22']
    PLOTFMT  = 'pdf'
    polName = ['XX', 'XY', 'YX', 'YY']
    #---- DelayCal Scan
    spwList  = [0]
    BPscan = 49
    prefix = 'BB1'; execfile(SCR_DIR + 'checkBP.py')
    prefix = 'BB2'; execfile(SCR_DIR + 'checkBP.py')
    prefix = 'BB3'; execfile(SCR_DIR + 'checkBP.py')
    prefix = 'BB4'; execfile(SCR_DIR + 'checkBP.py')

Then, check PDF files to see antenna-based bandpass table.

[BP_BB1_REFDA41_Scan49.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BP_BB1_REFDA41_Scan49.pdf)
[BP_BB2_REFDA41_Scan49.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BP_BB2_REFDA41_Scan49.pdf)
[BP_BB3_REFDA41_Scan49.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BP_BB3_REFDA41_Scan49.pdf)
[BP_BB4_REFDA41_Scan49.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BP_BB4_REFDA41_Scan49.pdf)

![Antenna-based bandpass table](BP_BB1_REFDA41_Scan49.png)

## 5. solveDterm
This process solves for antenna-based D-term spectra, XY phase, and Stokes parameters of calibrators.

The running script [solveDtermExec.py](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/Scripts/solveDtermExec.py) is below.

    BBList = ['BB1','BB2','BB3','BB4']
    SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
    R_DIR = '/usr/bin/'
    wd = './'
    antFlag = ['DA61','DA65', 'DV22']
    spwList = [0]
    bunchNum = 1
    scanList = [3,7,24,28,42,49]
    BPscan = 49
    refantName = 'DA41'
    for BB in BBList:
        prefix = BB
        BPprefix = BB
        XYprefix = BB
        execfile(SCR_DIR + 'solveDterm.py')
    #

The process generates PDF files of D-term solutions, cross-correlation plots, XY-response plots, and Stokes spectra. 

### D-term 
[D_BB1-REFDA41-Dspec.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/D_BB1-REFDA41-Dspec.pdf)
[D_BB2-REFDA41-Dspec.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/D_BB2-REFDA41-Dspec.pdf)
[D_BB3-REFDA41-Dspec.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/D_BB3-REFDA41-Dspec.pdf)
[D_BB4-REFDA41-Dspec.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/D_BB4-REFDA41-Dspec.pdf)

![Antenna-based D-term spectra](D_BB1-REFDA41-Dspec.png)


### cross correlation as a function of parallactic angle 
[BB1-SPW0-DA41QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BB1-SPW0-DA41QUXY.pdf)
[BB2-SPW0-DA41QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BB2-SPW0-DA41QUXY.pdf)
[BB3-SPW0-DA41QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BB3-SPW0-DA41QUXY.pdf)
[BB4-SPW0-DA41QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BB4-SPW0-DA41QUXY.pdf)

![Cross correlation plot](BB1-SPW0-DA41QUXY.png)

### XY responses as a function of U cos2ψ - Q sin2ψ
[XY_BB1-REFDA41-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/XY_BB1-REFDA41-SPW0.pdf)
[XY_BB2-REFDA41-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/XY_BB2-REFDA41-SPW0.pdf)
[XY_BB3-REFDA41-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/XY_BB3-REFDA41-SPW0.pdf)
[XY_BB4-REFDA41-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/XY_BB4-REFDA41-SPW0.pdf)

![XY response](XY_BB1-REFDA41-SPW0.png)

### Stokes spectra
[SP_BB1-REFDA41-J1256-0547-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/SP_BB1-REFDA41-J1256-0547-SPW0.pdf)
[SP_BB2-REFDA41-J1256-0547-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/SP_BB2-REFDA41-J1256-0547-SPW0.pdf)
[SP_BB3-REFDA41-J1256-0547-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/SP_BB3-REFDA41-J1256-0547-SPW0.pdf)
[SP_BB4-REFDA41-J1256-0547-SPW0.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/SP_BB4-REFDA41-J1256-0547-SPW0.pdf)

![Stokes spectra](SP_BB1-REFDA41-J1256-0547-SPW0.png)

Stokes parameters are also stored in a dictionary file [Stokes.SPW0.dic](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/LOG/Stokes.SPW0.dic).

## 6. plotXYC
This step is not mandatory but is to check XY-phase correction. Prepare a running script [plotXYC.py](Xc20718_X3af7/Scripts/plotXYC.py) as below:

    SCR_DIR = '/users/skameno/ALMA_SV/'
    wd = './'
    timeFile = 'BB1-SPW0-DA41.TS.npy'
    xycFile  = 'BB1-SPW0-DA41.XYC.npy'
    xyvFile  = 'BB1-SPW0-DA41.XYV.npy'
    xypFile  = 'BB1-SPW0-DA41.XYPH.npy'
    azelFile = 'BB1-SPW0-DA41.Azel.npy'
    execfile(SCR_DIR + 'plotXYC.py')

and run by a command : 'casa -c plotXYC.py'. Then, a PDF file [XYP_BB1-SPW0-DA41.XYC.npy.pdf](Xc20718_X3af7/PDF/XYP_BB1-SPW0-DA41.XYC.npy.pdf) is generated.
![XY phase plot](XYP_BB1-SPW0-DA41.XYC.npy.png)

