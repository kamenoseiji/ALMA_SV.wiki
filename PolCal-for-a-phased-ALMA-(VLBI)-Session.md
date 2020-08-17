During a VLBI session with ALMA as a phased array, the ALMA correlator produces ASDM that records full-polarization interferometric visibilities beside VLBI recording of phased signal. Therefore, every VLBI session is available for ALMA polarimetry. This page describes the procedure of polarimetry for ALMA VLBI sessions.

For a standard ALMA polarization session, visit [another page](https://github.com/kamenoseiji/ALMA_SV/wiki/PolCal-for-a-Standard-Polarization-Session).

Differences from standard ALMA polarization sessions are:
1. ASDM contains a virtual antenna that is assigned for a phase-up signal. That virtual antenna must be flagged out in the interferometric array.
2. Only 'CALIBRATE_APPPHASE' scans can be used because XY phase in other scans ('CALIBRATE_BANDPASS', 'CALIBRATE_PHASE', and 'CALIBRATE_POLARIZATION') is different from that in 'CALIBRATE_APPPHASE' scans.
3. First two scans in each 'CALIBRATE_APPPHASE' scan blocks are not usable because these 'phasing' (i.e. manipulate antenna-based phase to align phase for both polarizations) requires one or two scans to converge.
4. A VLBI Scheduling Block often describes different calibrator source name than ALMA calibrator source catalogue. It is necessary to modify such source names.

# Preparation
* Follow the Initial Setup section in the [Usage of scripts in ALMA_SV](https://github.com/kamenoseiji/ALMA_SV/wiki/Usage-of-scripts-in-ALMA_SV) page.
* Put ASDMs on a working directory with an enough disk space.

# Step-by-step procedure
Here are step-by-step scripts for polarization data reduction consisting of [ASDM.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/ASDM.py), [checkPolCalScans.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/checkPolCalScans.py), [checkGain.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/checkGain.py), [checkBP.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/checkBP.py), and [solveDterm.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/solveDterm.py).

We use a public-open science ALMA archive. The project code is 2016.1.01290.V and here we use a single ExecBlock uid___A002_Xbec3cb_X1f4e. See [uid___A002_Xbec3cb_X1f4e.listobs](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/LOG/uid___A002_Xbec3cb_X1f4e.listobs) for detail of the ExecBlock. This is a band-6 project. The target source is NGC_1052 (J0241-0815) and calibrators are QSO B0003-066 (J0006-0623) and J0132-1654.
SPWs of 17, 19, 21, 23 are for full-polarization and 9, 11, 13, 15 are for atmCal.
DV03 is the virtual antenna where phase-up signal is assigned. Thus, we have to flag DV03 out.

## 1. importasdm and browsetable

import the ASDM file and edit the source name by executing [ASDM.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/ASDM.py).

    prefix = 'uid___A002_Xbec3cb_X1f4e'
    #-------- Import ASDM to generate MS
    importasdm(prefix)
    #-------- Modify source name
    browsetable(tablename = prefix +'.ms')  # Edit the FIELD table to modify the source names for ICRF standard (e.g. QSO B0003-066 -> J0006-0623).
    listobs(prefix+'.ms', scan='', spw='', verbose=True, listfile=prefix+'.listobs')


Just after importasdm is done, we have to modify the source names using browsetable. 

1. Click 'table keyword' tab.
![browsetable1](VLBI/browsetable1.png)

2. Double click 'FIELD' cell.
![browsetable3](VLBI/browsetable2.png)

3. Click 'edit' icon to enable editing, double click source name and modify, and save and quit.
![browsetable2](VLBI/browsetable3.png)

## 2. checkPolCalScans
Execute [checkPolCalScans.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/checkPolCalScans.py) to see the best scan for bandpass solution including cross polarization phase.


    SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
    R_DIR = '/usr/bin/'  # Path to R 
    wd = './'        # Path to the ASDM file
    BPPLOT   = True
    antFlag = ['DV03']
    PLOTFMT  = 'pdf'
    PLOTTAU  = False
    PLOTTSYS  = False
    QUMODEL = True
    prefix = 'uid___A002_Xbec3cb_X1f4e'
    #-------- Check Tsys and scans
    atmSPWs = [9, 11, 13, 15]
    execfile(SCR_DIR + 'checkPolCalScans.py')


The results of checkPolCalScans will like this, however, that are unrealistic for J0132-1654 because this source was not included in Grid Monitoring in 2016 and extrapolation from later observation caused very high polarized flux. Thus, just omit J0132-1654 scans and see J0006-0623 scans. As described earlier, only 'CALIBRATE_APPPHASE' scans are usable. Thus, omit Scans 3, 4, and 163. Also skip first two scans in each 'CALIBRATE_APPPHASE' scan blocks. Thus, the best scan for bandpass will be Scan 68.

 
    ---Checking spectral windows with atmCal for uid___A002_Xbec3cb_X1f4e
      RB_06: atmSPW=[9, 11, 13, 15] bpSPW=[17, 19, 21, 23]
    ---Checking source list
    Scan03 : J0006-0623 AZ=  31.2 EL=70.7 PA=-106.3 dPA= 0.24 pRes=-0.25 BPquality=130.1894 EQquality=    24
    Scan04 : J0243-0550 AZ=  77.4 EL=40.4 PA= -70.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan06 : J0132-1654 AZ=  83.0 EL=61.3 PA= -62.4 dPA= 0.00 pRes= 0.54 BPquality=450.1936 EQquality=     0
    Scan07 : J0132-1654 AZ=  83.0 EL=61.3 PA= -62.4 dPA= 0.00 pRes= 0.54 BPquality=450.2286 EQquality=     0
    Scan08 : J0132-1654 AZ=  83.0 EL=61.4 PA= -62.4 dPA= 0.00 pRes= 0.54 BPquality=450.2560 EQquality=     0
    Scan09 : J0132-1654 AZ=  82.9 EL=61.5 PA= -62.4 dPA= 0.00 pRes= 0.54 BPquality=450.2756 EQquality=     0
    Scan10 : J0132-1654 AZ=  82.9 EL=61.6 PA= -62.4 dPA= 0.00 pRes= 0.54 BPquality=450.2876 EQquality=     0
    Scan11 : J0132-1654 AZ=  82.8 EL=61.6 PA= -62.5 dPA= 0.00 pRes= 0.54 BPquality=450.2917 EQquality=     0
    Scan12 : J0132-1654 AZ=  82.8 EL=61.7 PA= -62.5 dPA= 0.00 pRes= 0.54 BPquality=450.2880 EQquality=     0
    Scan13 : J0132-1654 AZ=  82.7 EL=61.8 PA= -62.5 dPA= 0.00 pRes= 0.54 BPquality=450.2764 EQquality=     0
    Scan14 : J0132-1654 AZ=  82.7 EL=61.8 PA= -62.5 dPA= 0.00 pRes= 0.54 BPquality=450.2568 EQquality=     0
    Scan15 : J0132-1654 AZ=  82.6 EL=61.9 PA= -62.5 dPA= 0.00 pRes= 0.53 BPquality=450.2291 EQquality=     0
    Scan16 : J0132-1654 AZ=  82.6 EL=62.0 PA= -62.6 dPA= 0.00 pRes= 0.53 BPquality=450.1933 EQquality=     0
    Scan17 : J0132-1654 AZ=  82.5 EL=62.0 PA= -62.6 dPA= 0.00 pRes= 0.53 BPquality=450.1494 EQquality=     0
    Scan19 : J0241-0815 AZ=  78.6 EL=44.2 PA= -69.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan20 : J0241-0815 AZ=  78.6 EL=44.3 PA= -69.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan21 : J0241-0815 AZ=  78.5 EL=44.3 PA= -69.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan22 : J0241-0815 AZ=  78.5 EL=44.4 PA= -69.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan23 : J0241-0815 AZ=  78.4 EL=44.5 PA= -69.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan24 : J0241-0815 AZ=  78.4 EL=44.5 PA= -69.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan25 : J0241-0815 AZ=  78.3 EL=44.6 PA= -69.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan26 : J0241-0815 AZ=  78.3 EL=44.7 PA= -69.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan27 : J0241-0815 AZ=  78.3 EL=44.8 PA= -69.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan28 : J0241-0815 AZ=  78.2 EL=44.8 PA= -69.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan29 : J0241-0815 AZ=  78.2 EL=44.9 PA= -69.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan30 : J0241-0815 AZ=  78.1 EL=45.0 PA= -69.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan31 : J0241-0815 AZ=  78.1 EL=45.0 PA= -69.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan32 : J0241-0815 AZ=  78.0 EL=45.1 PA= -69.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan33 : J0241-0815 AZ=  78.0 EL=45.2 PA= -69.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan34 : J0241-0815 AZ=  77.9 EL=45.2 PA= -69.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan35 : J0241-0815 AZ=  77.9 EL=45.3 PA= -69.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan36 : J0241-0815 AZ=  77.9 EL=45.4 PA= -69.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan37 : J0241-0815 AZ=  77.8 EL=45.4 PA= -69.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan38 : J0241-0815 AZ=  77.8 EL=45.5 PA= -69.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan39 : J0241-0815 AZ=  77.7 EL=45.6 PA= -69.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan40 : J0241-0815 AZ=  77.7 EL=45.6 PA= -69.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan41 : J0243-0550 AZ=  74.8 EL=44.3 PA= -71.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan42 : J0241-0815 AZ=  77.1 EL=46.5 PA= -70.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan43 : J0241-0815 AZ=  77.1 EL=46.5 PA= -70.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan44 : J0241-0815 AZ=  77.0 EL=46.6 PA= -70.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan45 : J0241-0815 AZ=  77.0 EL=46.7 PA= -70.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan46 : J0241-0815 AZ=  76.9 EL=46.7 PA= -70.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan47 : J0241-0815 AZ=  76.9 EL=46.8 PA= -70.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan48 : J0241-0815 AZ=  76.9 EL=46.9 PA= -70.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan49 : J0241-0815 AZ=  76.8 EL=46.9 PA= -70.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan50 : J0241-0815 AZ=  76.8 EL=47.0 PA= -70.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan51 : J0241-0815 AZ=  76.7 EL=47.1 PA= -70.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan52 : J0241-0815 AZ=  76.7 EL=47.1 PA= -70.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan53 : J0241-0815 AZ=  76.6 EL=47.2 PA= -70.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan54 : J0241-0815 AZ=  76.6 EL=47.3 PA= -70.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan55 : J0241-0815 AZ=  76.5 EL=47.3 PA= -70.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan56 : J0241-0815 AZ=  76.5 EL=47.4 PA= -70.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan57 : J0241-0815 AZ=  76.4 EL=47.5 PA= -70.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan58 : J0241-0815 AZ=  76.4 EL=47.5 PA= -70.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan59 : J0241-0815 AZ=  76.3 EL=47.6 PA= -70.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan60 : J0241-0815 AZ=  76.3 EL=47.7 PA= -70.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan61 : J0241-0815 AZ=  76.2 EL=47.8 PA= -70.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan62 : J0241-0815 AZ=  76.2 EL=47.8 PA= -70.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan63 : J0241-0815 AZ=  76.1 EL=47.9 PA= -70.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan64 : J0243-0550 AZ=  73.2 EL=46.6 PA= -72.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan66 : J0006-0623 AZ=   4.4 EL=73.2 PA=-131.0 dPA= 0.04 pRes=-0.25 BPquality=131.8766 EQquality=    24
    Scan67 : J0006-0623 AZ=   4.1 EL=73.2 PA=-131.2 dPA= 0.04 pRes=-0.25 BPquality=131.3390 EQquality=    23
    Scan68 : J0006-0623 AZ=   3.8 EL=73.2 PA=-131.5 dPA= 0.04 pRes=-0.25 BPquality=130.7910 EQquality=    23
    Scan69 : J0006-0623 AZ=   3.6 EL=73.2 PA=-131.7 dPA= 0.04 pRes=-0.25 BPquality=130.2328 EQquality=    22
    Scan70 : J0006-0623 AZ=   3.3 EL=73.2 PA=-131.9 dPA= 0.04 pRes=-0.24 BPquality=129.6644 EQquality=    22
    Scan71 : J0006-0623 AZ=   3.0 EL=73.2 PA=-132.2 dPA= 0.04 pRes=-0.24 BPquality=129.0858 EQquality=    22
    Scan72 : J0006-0623 AZ=   2.8 EL=73.3 PA=-132.4 dPA= 0.04 pRes=-0.24 BPquality=128.4971 EQquality=    21
    Scan73 : J0006-0623 AZ=   2.5 EL=73.3 PA=-132.7 dPA= 0.04 pRes=-0.24 BPquality=127.8983 EQquality=    21
    Scan74 : J0006-0623 AZ=   2.3 EL=73.3 PA=-132.9 dPA= 0.04 pRes=-0.24 BPquality=127.2896 EQquality=    21
    Scan75 : J0006-0623 AZ=   2.0 EL=73.3 PA=-133.1 dPA= 0.04 pRes=-0.24 BPquality=126.6709 EQquality=    20
    Scan76 : J0006-0623 AZ=   1.7 EL=73.3 PA=-133.4 dPA= 0.04 pRes=-0.24 BPquality=126.0424 EQquality=    20
    Scan77 : J0006-0623 AZ=   1.5 EL=73.3 PA=-133.6 dPA= 0.04 pRes=-0.24 BPquality=125.4042 EQquality=    20
    Scan79 : J0241-0815 AZ=  74.0 EL=50.7 PA= -71.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan80 : J0241-0815 AZ=  74.0 EL=50.8 PA= -71.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan81 : J0241-0815 AZ=  73.9 EL=50.8 PA= -71.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan82 : J0241-0815 AZ=  73.9 EL=50.9 PA= -71.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan83 : J0241-0815 AZ=  73.8 EL=51.0 PA= -71.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan84 : J0241-0815 AZ=  73.8 EL=51.0 PA= -71.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan85 : J0241-0815 AZ=  73.7 EL=51.1 PA= -71.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan86 : J0241-0815 AZ=  73.7 EL=51.2 PA= -71.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan87 : J0241-0815 AZ=  73.6 EL=51.2 PA= -71.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan88 : J0241-0815 AZ=  73.5 EL=51.3 PA= -71.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan89 : J0241-0815 AZ=  73.5 EL=51.4 PA= -71.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan90 : J0241-0815 AZ=  73.4 EL=51.4 PA= -72.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan91 : J0241-0815 AZ=  73.4 EL=51.5 PA= -72.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan92 : J0241-0815 AZ=  73.3 EL=51.6 PA= -72.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan93 : J0241-0815 AZ=  73.3 EL=51.6 PA= -72.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan94 : J0241-0815 AZ=  73.2 EL=51.7 PA= -72.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan95 : J0241-0815 AZ=  73.2 EL=51.8 PA= -72.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan96 : J0241-0815 AZ=  73.1 EL=51.8 PA= -72.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan97 : J0241-0815 AZ=  73.1 EL=51.9 PA= -72.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan98 : J0241-0815 AZ=  73.0 EL=52.0 PA= -72.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan99 : J0241-0815 AZ=  72.9 EL=52.0 PA= -72.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan100 : J0241-0815 AZ=  72.9 EL=52.1 PA= -72.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan101 : J0243-0550 AZ=  69.6 EL=50.9 PA= -74.9 dPA= 0.01 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan103 : J0241-0815 AZ=  72.2 EL=52.9 PA= -72.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan104 : J0241-0815 AZ=  72.1 EL=53.0 PA= -72.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan105 : J0241-0815 AZ=  72.1 EL=53.0 PA= -72.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan106 : J0241-0815 AZ=  72.0 EL=53.1 PA= -72.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan107 : J0241-0815 AZ=  72.0 EL=53.2 PA= -72.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan108 : J0241-0815 AZ=  71.9 EL=53.2 PA= -72.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan109 : J0241-0815 AZ=  71.8 EL=53.3 PA= -72.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan110 : J0241-0815 AZ=  71.8 EL=53.4 PA= -73.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan111 : J0241-0815 AZ=  71.7 EL=53.4 PA= -73.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan112 : J0241-0815 AZ=  71.7 EL=53.5 PA= -73.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan113 : J0241-0815 AZ=  71.6 EL=53.6 PA= -73.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan114 : J0241-0815 AZ=  71.6 EL=53.6 PA= -73.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan115 : J0241-0815 AZ=  71.5 EL=53.7 PA= -73.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan116 : J0241-0815 AZ=  71.4 EL=53.8 PA= -73.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan117 : J0241-0815 AZ=  71.4 EL=53.8 PA= -73.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan118 : J0241-0815 AZ=  71.3 EL=53.9 PA= -73.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan119 : J0241-0815 AZ=  71.2 EL=54.0 PA= -73.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan120 : J0241-0815 AZ=  71.2 EL=54.0 PA= -73.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan121 : J0241-0815 AZ=  71.1 EL=54.1 PA= -73.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan122 : J0241-0815 AZ=  71.1 EL=54.2 PA= -73.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan123 : J0241-0815 AZ=  71.0 EL=54.2 PA= -73.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan124 : J0241-0815 AZ=  70.9 EL=54.3 PA= -73.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan125 : J0243-0550 AZ=  67.7 EL=52.9 PA= -76.2 dPA= 0.01 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan126 : J0241-0815 AZ=  70.2 EL=55.1 PA= -74.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan127 : J0241-0815 AZ=  70.1 EL=55.2 PA= -74.0 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan128 : J0241-0815 AZ=  70.1 EL=55.2 PA= -74.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan129 : J0241-0815 AZ=  70.0 EL=55.3 PA= -74.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan130 : J0241-0815 AZ=  69.9 EL=55.4 PA= -74.1 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan131 : J0241-0815 AZ=  69.9 EL=55.4 PA= -74.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan132 : J0241-0815 AZ=  69.8 EL=55.5 PA= -74.2 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan133 : J0241-0815 AZ=  69.7 EL=55.6 PA= -74.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan134 : J0241-0815 AZ=  69.7 EL=55.6 PA= -74.3 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan135 : J0241-0815 AZ=  69.6 EL=55.7 PA= -74.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan136 : J0241-0815 AZ=  69.5 EL=55.8 PA= -74.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan137 : J0241-0815 AZ=  69.5 EL=55.8 PA= -74.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan138 : J0241-0815 AZ=  69.4 EL=55.9 PA= -74.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan139 : J0241-0815 AZ=  69.3 EL=56.0 PA= -74.5 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan140 : J0241-0815 AZ=  69.3 EL=56.0 PA= -74.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan141 : J0241-0815 AZ=  69.2 EL=56.1 PA= -74.6 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan142 : J0241-0815 AZ=  69.1 EL=56.1 PA= -74.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan143 : J0241-0815 AZ=  69.1 EL=56.2 PA= -74.7 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan144 : J0241-0815 AZ=  69.0 EL=56.3 PA= -74.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan145 : J0241-0815 AZ=  68.9 EL=56.3 PA= -74.8 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan146 : J0241-0815 AZ=  68.9 EL=56.4 PA= -74.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan147 : J0241-0815 AZ=  68.8 EL=56.5 PA= -74.9 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan148 : J0243-0550 AZ=  65.4 EL=55.0 PA= -77.7 dPA= 0.01 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan150 : J0132-1654 AZ=  66.1 EL=76.0 PA= -73.5 dPA= 0.01 pRes= 0.07 BPquality=74.0264 EQquality=     0
    Scan151 : J0132-1654 AZ=  66.0 EL=76.1 PA= -73.6 dPA= 0.01 pRes= 0.07 BPquality=68.6642 EQquality=     0
    Scan152 : J0132-1654 AZ=  65.8 EL=76.1 PA= -73.7 dPA= 0.01 pRes= 0.06 BPquality=63.2371 EQquality=     0
    Scan153 : J0132-1654 AZ=  65.7 EL=76.2 PA= -73.8 dPA= 0.01 pRes= 0.06 BPquality=57.7445 EQquality=     0
    Scan154 : J0132-1654 AZ=  65.5 EL=76.3 PA= -73.9 dPA= 0.01 pRes= 0.05 BPquality=52.1855 EQquality=     0
    Scan155 : J0132-1654 AZ=  65.4 EL=76.3 PA= -74.1 dPA= 0.01 pRes= 0.04 BPquality=46.5596 EQquality=     0
    Scan156 : J0132-1654 AZ=  65.2 EL=76.4 PA= -74.2 dPA= 0.01 pRes= 0.04 BPquality=40.8658 EQquality=     0
    Scan157 : J0132-1654 AZ=  65.1 EL=76.5 PA= -74.3 dPA= 0.01 pRes= 0.03 BPquality=35.1035 EQquality=     0
    Scan158 : J0132-1654 AZ=  64.9 EL=76.5 PA= -74.4 dPA= 0.01 pRes= 0.03 BPquality=29.2718 EQquality=     0
    Scan159 : J0132-1654 AZ=  64.8 EL=76.6 PA= -74.6 dPA= 0.01 pRes= 0.02 BPquality=23.3700 EQquality=     0
    Scan160 : J0132-1654 AZ=  64.6 EL=76.6 PA= -74.7 dPA= 0.01 pRes= 0.02 BPquality=17.3973 EQquality=     0
    Scan161 : J0132-1654 AZ=  64.5 EL=76.7 PA= -74.8 dPA= 0.01 pRes= 0.01 BPquality=11.3529 EQquality=     0
    Scan163 : J0132-1654 AZ=  62.8 EL=77.3 PA= -76.2 dPA= 0.13 pRes=-0.05 BPquality=53.2292 EQquality=     0
    Use J0132-1654 [Scan11 EL=61.6 deg] 2017/04/06/15:06:07 as Bandpass Calibrator
    Use J0006-0623 [Scan3 EL=70.7 deg] 2017/04/06/14:58:08 as Gain Equalizer

## 3. checkGain
Execute [checkGain.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/checkGain.py) to see the antenna-gain phase, we can identify that antenna-based phase of polarization X and Y are different in scans 3, 4, and 163, but are aligned in 'CALIBRATE_APPPHASE' scans except first two scans of each 'CALIBRATE_APPPHASE' scan block. At this stage we don't have bandpass table, yet. Then, specify channel-averaged SPWs in the spwList and do not specify BP_ant. If you want to apply bandpass tables generated in the step 4, set BP_ant and BPscan, and specify spectral SPWs in the spwList.


    SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
    R_DIR = '/usr/bin/'  # Path to R 
    wd = './'        # Path to the ASDM file
    antFlag = ['DV03']
    prefix = 'uid___A002_Xbec3cb_X1f4e'
    if 'spwNames' in locals(): del(spwNames)
    if 'BP_ant' in locals(): del(BP_ant)
    #-------- Check gain solutions
    scanList = [3   , 4   , 6   , 7   , 8   , 9   , 10  , 11  , 12  , 13  , 14  , 15  , 16  , 17  , 19  , 20  , 21  , 22  , 23  , 24  , 25  , 26  , 27  , 28  , 29  , 30  , 31  , 32  , 33  , 34  , 35  , 36  , 37  , 38  , 39  , 40  , 41  , 42  , 43  , 44  , 45  , 46  , 47  , 48  , 49  , 50  , 51  , 52  , 53  , 54  , 55  , 56  , 57  , 58  , 59  , 60  , 61  , 62  , 63  , 64  , 66  , 67  , 68  , 69  , 70  , 71  , 72  , 73  , 74  , 75  , 76  , 77  , 79  , 80  , 81  , 82  , 83  , 84  , 85  , 86  , 87  , 88  , 89  , 90  , 91  , 92  , 93  , 94  , 95  , 96  , 97  , 98  , 99  , 100 , 101 , 103 , 104 , 105 , 106 , 107 , 108 , 109 , 110 , 111 , 112 , 113 , 114 , 115 , 116 , 117 , 118 , 119 , 120 , 121 , 122 , 123 , 124 , 125 , 126 , 127 , 128 , 129 , 130 , 131 , 132 , 133 , 134 , 135 , 136 , 137 , 138 , 139 , 140 , 141 , 142 , 143 , 144 , 145 , 146 , 147 , 148 , 150 , 151 , 152 , 153 , 154 , 155 , 156 , 157 , 158 , 159 , 160 , 161 , 163 ]
    spwList  = [18, 20, 22, 24]
    for spw in spwList:
        PolList = ['Pol X', 'Pol Y']
        execfile(SCR_DIR + 'checkGain.py')
        antFile = prefix + '.Ant.npy'
        timeFile = prefix + '-SPW' + `spw` + '.TS.npy'
        GainFile = prefix + '-SPW' + `spw` + '.GA.npy'
        execfile(SCR_DIR + 'plotGain.py')

[GA_uid___A002_Xbec3cb_X1f4e-SPW18.GA.npy.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/GA_uid___A002_Xbec3cb_X1f4e-SPW18.GA.npy.pdf)
[GA_uid___A002_Xbec3cb_X1f4e-SPW20.GA.npy.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/GA_uid___A002_Xbec3cb_X1f4e-SPW20.GA.npy.pdf)
[GA_uid___A002_Xbec3cb_X1f4e-SPW22.GA.npy.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/GA_uid___A002_Xbec3cb_X1f4e-SPW22.GA.npy.pdf)
[GA_uid___A002_Xbec3cb_X1f4e-SPW24.GA.npy.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/GA_uid___A002_Xbec3cb_X1f4e-SPW24.GA.npy.pdf)

You can identify unavailable antennas that show significantly lower gain amplitudes compared with other antennas, or that show very poor phase stability.

## 4. checkBP
Execute [checkBP.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/checkBP.py) to generate antenna-based complex bandpass tables. Specify the BPscan that is suggested by checkPolCalScans.

    SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
    R_DIR = '/usr/bin/'  # Path to R 
    wd = './'        # Path to the ASDM file
    BPPLOT   = True
    antFlag = ['DV03']
    PLOTFMT  = 'pdf'
    QUMODEL = True
    prefix = 'uid___A002_Xbec3cb_X1f4e'
    if 'spwNames' in locals(): del(spwNames)
    #-------- Bandpass table
    BPscan = 66
    spwList  = [17, 19, 21, 23]
    execfile(SCR_DIR + 'checkBP.py')

Then, check PDF files to see antenna-based bandpass table.

[BP_uid___A002_Xbec3cb_X1f4e_REFDA59_Scan68.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/BP_uid___A002_Xbec3cb_X1f4e_REFDA59_Scan68.pdf)

## 5. solveDterm
Execute [solveDterm.py](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/solveDterm.py) to determine D-term spectra.


    SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
    R_DIR = '/usr/bin/'  # Path to R 
    wd = './'        # Path to the ASDM file
    antFlag = ['DV03']
    PLOTFMT  = 'pdf'
    QUMODEL = True
    prefix = 'uid___A002_Xbec3cb_X1f4e'
    if 'spwNames' in locals(): del(spwNames)
    #-------- D-term solutions
    BPscan = 66
    scanList = range(8, 18) + range(21, 41) + range(44,64) + range(68,78) + range(81, 101) + range(105,125) + range(128,148) + range(152,162)
    refantName = 'DA59'
    BPprefix = prefix
    XYprefix = prefix
    XYprefix = prefix
    spwList = [17,19,21,23]; execfile(SCR_DIR + 'solveDterm.py')
    os.system('mkdir NPY')
    os.system('mkdir PDF')
    os.system('mkdir LOG')
    os.system('mv *.npy NPY')
    os.system('mv *.pdf PDF')
    os.system('mv *.log LOG')
    os.system('mv *.dic LOG')
    os.system('mv *.listobs LOG')

It also generates cross-correlation plots, XY-response plots, and Stokes spectra.
In the case you meet a memory space problem, you can reduce the spectral resolution by setting the bunchNum parameter like this.

    bunchNum = 4.   # spectral channel binning by 4 channels


### D-term 
[D_uid___A002_Xbec3cb_X1f4e-REFDA59-Dspec.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/D_uid___A002_Xbec3cb_X1f4e-REFDA59-Dspec.pdf)

### cross correlation as a function of parallactic angle 
[uid___A002_Xbec3cb_X1f4e-SPW17-DA59QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/uid___A002_Xbec3cb_X1f4e-SPW17-DA59QUXY.pdf)
[uid___A002_Xbec3cb_X1f4e-SPW19-DA59QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/uid___A002_Xbec3cb_X1f4e-SPW19-DA59QUXY.pdf)
[uid___A002_Xbec3cb_X1f4e-SPW21-DA59QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/uid___A002_Xbec3cb_X1f4e-SPW21-DA59QUXY.pdf)
[uid___A002_Xbec3cb_X1f4e-SPW23-DA59QUXY.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/uid___A002_Xbec3cb_X1f4e-SPW23-DA59QUXY.pdf)

### XY responses 
[XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW17.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW17.pdf)
[XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW19.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW19.pdf)
[XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW21.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW21.pdf)
[XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW23.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/XY_uid___A002_Xbec3cb_X1f4e-REFDA59-SPW23.pdf)

### Stokes spectra
* For J0006-0623
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW17.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW17.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW19.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW19.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW21.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW21.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW23.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0006-0623-SPW23.pdf)

* For J0132-1654
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW17.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW17.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW19.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW19.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW21.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW21.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW23.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0132-1654-SPW23.pdf)

* For J0241-0815
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW17.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW17.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW19.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW19.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW21.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW21.pdf)
[SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW23.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/PDF/SP_uid___A002_Xbec3cb_X1f4e-REFDA59-J0241-0815-SPW23.pdf)

Stokes parameters are also stored in a dictionary files.
[Stokes.SPW17.dic](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/LOG/Stokes.SPW17.dic)
[Stokes.SPW19.dic](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/LOG/Stokes.SPW19.dic)
[Stokes.SPW21.dic](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/LOG/Stokes.SPW21.dic)
[Stokes.SPW23.dic](https://github.com/kamenoseiji/ALMA_SV/wiki/VLBI/LOG/Stokes.SPW23.dic)
