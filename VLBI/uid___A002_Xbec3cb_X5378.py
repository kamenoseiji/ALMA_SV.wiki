SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
R_DIR = '/usr/bin/'  # Path to R 
wd = './'        # Path to the ASDM file
BPPLOT   = True
antFlag = ['DV03', 'DV04', 'DV08', 'DV17']
PLOTFMT  = 'pdf'
PLOTTAU  = False
PLOTTSYS  = False
QUMODEL = True
prefix = 'uid___A002_Xbec3cb_X5378'
if 'spwNames' in locals(): del(spwNames)
#-------- Import ASDM to generate MS
'''
importasdm(prefix)
#-------- Modify source name
browsetable(tablename = prefix +'.ms')  # Edit the FIELD table to modify the source names for ICRF standard (e.g. QSO B0003-066 -> J0006-0623).
listobs(prefix+'.ms', scan='', spw='', verbose=True, listfile=prefix+'.listobs')
#-------- Check Tsys and scans
atmSPWs = [9, 11, 13, 15]
execfile(SCR_DIR + 'checkPolCalScans.py')
#-------- Bandpass table
BPscan = 42
spwList  = [17, 19, 21, 23]
execfile(SCR_DIR + 'checkBP.py')
'''
#-------- Check gain solutions
BPscan = 42
scanList = range(29, 39) + range(42,52) + range(56,76) + range(79, 99) + range(103,123) + range(126,146) + range(150,160)
#for spw in spwList:
for spw in range(17,18):
    PolList = ['Pol X', 'Pol Y']
    execfile(SCR_DIR + 'checkGain.py')
    antFile = prefix + '.Ant.npy'
    timeFile = prefix + '-SPW' + `spw` + '.TS.npy'
    GainFile = prefix + '-SPW' + `spw` + '.GA.npy'
    execfile(SCR_DIR + 'plotGain.py')
#
'''
AprioriDic = {
'J0132-1654': [0.6275,  0.0100,  0.006,  0.0],
'J0243-0550': [0.3,     0.0,     0.0,    0.0],
'J0241-0815': [0.5,     0.0,     0.0,    0.0],
'J0319+4130': [13.5,    0.0,     0.0,    0.0],
'J0006-0623': [2.2795,  0.2363,  0.1619, 0.0]
}
#-------- D-term solutions
BPscan = 42
scanList = range(8, 25) + range(29, 39) + range(42,52) + range(56,76) + range(79, 99) + range(103,123) + range(126,146) + range(150,160)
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

'''
