# Feature
Produce antenna-based complex bandpass table.

# Usage
Prepare a running script (e.g. checkBPexec.py). For a polarization MS, set BPscan obtained by [checkPolCalScans.py](https://github.com/kamenoseiji/ALMA_SV/wiki/checkPolCalScans.py).

    SCR_DIR = '/users/skameno/ALMA_SV/'  # Path to the directory where you deployed git clone
    wd = './'
    DELAYCAL = False
    BPPLOT   = True
    antFlag  = ['DA42']
    PLOTFMT  = 'pdf'
    polName = ['XX', 'YY']     # for full-polarization EB, describe ['XX', 'XY', 'YX', 'YY']
    #---- DelayCal Scan
    spwList  = [5, 7, 9, 11]
    BPscan = 3
    prefix = 'uid___A002_Xdf15dc_X307'
    execfile(SCR_DIR + 'checkBP.py')

then, run with a command:

    casa -c checkBPexec.py

# Outputs
- PDF file (e.g. [BP_BB1_REFDA61_Scan49.pdf](https://github.com/kamenoseiji/ALMA_SV/wiki/Xc20718_X3af7/PDF/BP_BB1_REFDA61_Scan49.pdf) )
- npy (bandpass table)