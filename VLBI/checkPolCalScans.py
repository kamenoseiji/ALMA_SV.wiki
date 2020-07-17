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
if 'spwNames' in locals(): del(spwNames)
#-------- Check Tsys and scans
atmSPWs = [9, 11, 13, 15]
execfile(SCR_DIR + 'checkPolCalScans.py')
