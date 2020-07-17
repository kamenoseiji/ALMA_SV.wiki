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
#AprioriDic = {
#'J0132-1654': [0.6275,  0.0100,  0.006,  0.0],
#'J0243-0550': [0.3,     0.0,     0.0,    0.0],
#'J0241-0815': [0.5,     0.0,     0.0,    0.0],
#'J0006-0623': [2.2795,  0.2363,  0.1619, 0.0]
#}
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
