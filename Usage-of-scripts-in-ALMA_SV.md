# Initial Setup
* All of scripts run on CASA. The scripts must be located in a directory accessible from CASA.
* Some of scripts require Analysis Utilities. See [the support page](https://casaguides.nrao.edu/index.php/Analysis_Utilities) to import analysisUtils.
* Polarization reduction of scripts require [R statistical language](https://www.r-project.org) version 3.5.4 or later. Install before running.
* To install ALMA_SV scripts, type "git clone https://github.com/kamenoseiji/ALMA_SV.git" at the directory where you want to put them. Hereafter, let us call the directory */ALMA_SV/ "SCR_DIR".
* Every time you run the scripts, it is recommended to update by the command "git pull" at the SCR_DIR.

# Usage
* Prepare a running script for each command (e.g. "checkBPexec.py" to run checkBP.py). Contents inside the running scripts will be described in each command instruction.
* Start CASA
* Execute the running script on CASA (e.g. "execfile('checkBPexec.py')").
* Or, you can directly run the script with a '-c' option (e.g. "casa -c checkBPexec.py").

# Command list
* [checkBP](https://github.com/kamenoseiji/ALMA_SV/wiki/checkBP.py) : generate antenna-based bandpass
* [checkXspec](https://github.com/kamenoseiji/ALMA_SV/wiki/checkXspec) : generate baseline-based cross power spectra
* [checkGain](https://github.com/kamenoseiji/ALMA_SV/wiki/checkGain.py) : generate antenna-based gain solutions
* [checkTsys]
* [checkPol](https://github.com/kamenoseiji/ALMA_SV/wiki/checkPol.py) : browse polarization calibration scans and select the best scans for bandpass and equalization
* [solveDterm](https://github.com/kamenoseiji/ALMA_SV/wiki/solveDterm.py) : determine Stokes parameters of the polarization calibrator and generate D-term spectra