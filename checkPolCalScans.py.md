# Feature
Browse polarization calibration scans in a MS and find the best scans for bandpass calibration that has the highest XY cross correlation response. The script also generates Tsys table.

# Requirements
* Scans for polarization calibrators with full-polarization products. Stokes parameters of the calibrators must be a priori known via [Grid Monitoring](http://www.alma.cl/~skameno/AMAPOLA/).
* [R statistical language](https://cran.r-project.org) version 3.5.4 or later.
# Usage
Prepare a running script (e.g. checkPol.py) that describes for example:

    SCR_DIR = '/users/skameno/ALMA_SV/'
    R_DIR = '/usr/bin/'
    wd = './'
    PLOTTAU = False
    PLOTTSYS = False
    QUMODEL = True
    if 'spwNames' in locals(): del(spwNames)
    prefix = 'BB1'; execfile(SCR_DIR + 'checkPolCalScans.py')

then, run with a command:

    casa -c checkPol.py

# Outputs
List of scans with azimuth, elevation, parallactic angle (PA), PA range, XY cross correlation, and qualities for bandpass calibration and equalization as

    Scan08 : J0006-0623 AZ= -56.9 EL=62.0 PA= 299.1 dPA= 0.02 pRes= 0.20 BPquality=180.3676 EQquality=    19
    Scan10 :     Uranus AZ=  -5.1 EL=58.0 PA= 345.3 dPA= 0.06 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan16 :    Neptune AZ= -78.3 EL=44.8 PA= 284.4 dPA= 0.00 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan18 :      Ceres AZ=  19.8 EL=63.5 PA=   8.2 dPA= 0.07 pRes= 0.00 BPquality=-9999.9000 EQquality=-10000
    Scan24 : J2253+1608 AZ= -53.2 EL=30.2 PA= 299.9 dPA= 0.01 pRes=-0.36 BPquality=183.0559 EQquality=  -294
    Scan26 : J0519-4546 AZ= 132.2 EL=44.0 PA=  92.3 dPA= 0.00 pRes= 0.00 BPquality= 0.5512 EQquality=    17
    Scan32 : J0635-7516 AZ= 164.7 EL=28.1 PA=  96.8 dPA= 0.00 pRes= 0.01 BPquality= 4.5149 EQquality=   -18
    Scan34 : J0538-4405 AZ= 129.5 EL=42.6 PA=  88.7 dPA= 0.00 pRes=-0.06 BPquality=37.2993 EQquality=    96
    Scan40 : J0237+2848 AZ=   5.6 EL=37.9 PA=  -4.1 dPA= 0.04 pRes=-0.03 BPquality=17.6087 EQquality=    -5
    Scan42 : J0334-4008 AZ= 141.8 EL=66.9 PA= 121.9 dPA= 0.04 pRes=-0.02 BPquality=21.3816 EQquality=     4
    Scan48 : J0238+1636 AZ=   4.1 EL=50.2 PA=  -6.0 dPA= 0.05 pRes= 0.06 BPquality=48.6094 EQquality=    76
    Scan50 : J0522-3627 AZ= 119.9 EL=50.5 PA=  87.5 dPA= 0.00 pRes= 0.05 BPquality=37.9195 EQquality=    30
    Scan56 : J2258-2758 AZ=-107.7 EL=40.6 PA= 267.4 dPA= 0.00 pRes=-0.01 BPquality= 6.3901 EQquality=     3
    Scan58 : J0510+1800 AZ=  45.1 EL=34.9 PA=  33.2 dPA= 0.03 pRes= 0.13 BPquality=74.3672 EQquality=   -13
    Scan64 : J0423-0120 AZ=  50.4 EL=58.2 PA=  35.2 dPA= 0.03 pRes=-0.01 BPquality= 7.5876 EQquality=    15
    Scan66 : J0319+4130 AZ=   6.4 EL=25.0 PA=  -2.1 dPA= 0.04 pRes= 0.30 BPquality=128.6690 EQquality=  -671
    Scan72 : J2357-5311 AZ=-143.4 EL=44.8 PA= 236.1 dPA= 0.02 pRes= 0.00 BPquality= 1.1335 EQquality=   196
    Use J2253+1608 [Scan24 EL=30.2 deg] 2016/08/19/08:37:46 as Bandpass Calibrator
    Use J2357-5311 [Scan72 EL=44.8 deg] 2016/08/19/09:36:10 as Gain Equalizer

In this case, scan 24 is the best scan (with highest BPquality) for bandpass calibration.