SCR_DIR = '/users/skameno/ALMA_SV/'
wd = './'
DELAYCAL = False
BPPLOT   = True
antFlag = ['DA61', 'DA65','DV22']
PLOTFMT  = 'pdf'
polName = ['XX', 'XY', 'YX', 'YY']
#---- DelayCal Scan
refant = 'DA41'
spwList  = [0]
BPscan = 49
prefix = 'BB1'; execfile(SCR_DIR + 'checkBP.py')
prefix = 'BB2'; execfile(SCR_DIR + 'checkBP.py')
prefix = 'BB3'; execfile(SCR_DIR + 'checkBP.py')
prefix = 'BB4'; execfile(SCR_DIR + 'checkBP.py')
