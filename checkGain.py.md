# Feature
Generate antenna-based gain solutions of bandpass and phase-cal scans.

# Usage
Prepare a running script (e.g. checkGainExec.py) that describes for example:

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
then, run with a command:

    casa -c checkGainExec.py

# Outputs
* PDF (e.g. [GA_BB1-SPW0.GA.npy.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/GA_BB1-SPW0.GA.npy.pdf) )
* npy (Gain table)
