# Feature
Produce cross power spectra (amplitude and phase as functions of frequency) in all baselines.

# Usage
Prepare a running script (e.g. checkXspecExec.py) that describes for example:

    SCR_DIR = '/home/skameno/ALMA_SV/'   # Path to the directory where you deployed git clone
    wd = './'                            # Path where the MS file exists
    startTime = '2018-11-13T00:07:14'    # if omitted, start time is set to the beginning of the scan
    integTime = 20                       # in [sec]. if omitted, whole scan will be integrated
    spwList  = [7,9]                     # List of spectral windows to plot
    BPscan = 4                           # scan number
    prefix = 'uid___A002_Xd51939_X1384'  # prefix of the MS file
    execfile(SCR_DIR + 'checkXspec.py')  # execution command

Parameters of startTime and integTime can be omitted. Additional parameters are
* refant : list of antenna numbers to be used (e.g. [0,1,3,4,5]).
* plotMax : maximum amplitude in the plot
* chBunch : channel binning factor

then, run with a command:

    casa -c checkXspecExec.py

# Outputs
* PNG files of cross power spectra 
![Cross power spectra of all baselines](https://github.com/kamenoseiji/ALMA_SV/wiki/BP_uid___A002_Xd51939_X1384_Scan4_SPW7.png)
