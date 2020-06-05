SCR_DIR = '/users/skameno/ALMA_SV/'
R_DIR = '/usr/bin/'
wd = './'
PLOTTAU = False
PLOTTSYS = False
QUMODEL = True
if 'spwNames' in locals(): del(spwNames)
prefix = 'BB1'; execfile(SCR_DIR + 'checkPolCalScans.py')
#prefix = 'BB2'; execfile(SCR_DIR + 'checkPolCalScans.py')
#prefix = 'BB3'; execfile(SCR_DIR + 'checkPolCalScans.py')
#prefix = 'BB4'; execfile(SCR_DIR + 'checkPolCalScans.py')
