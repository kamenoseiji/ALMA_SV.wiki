Session = 'Xc20718_X3af7'
BBList = ['BB1','BB2','BB3','BB4']
SCR_DIR = '/users/skameno/ALMA_SV/'  # Script Directory
R_DIR = '/usr/bin/'
wd = './'
antFlag = ['DA61','DA65', 'DV22']
spwList = [0]
bunchNum = 1
scanList = [3,7,24,28,42,49]
BPscan = 49
refantName = 'DA41'
for BB in BBList:
    prefix = BB
    BPprefix = BB
    XYprefix = BB
    execfile(SCR_DIR + 'solveDterm.py')
#
os.system('rm -rf ' + Session)
os.system('mkdir ' + Session)
os.system('mkdir ' + Session + '/Dterm')
os.system('mkdir ' + Session + '/Scripts')
os.system('mkdir ' + Session + '/PDF')
os.system('mkdir ' + Session + '/NPY')
os.system('mkdir ' + Session + '/LOG')
os.system('mv *DSpec.npy ' + Session + '/Dterm/')
os.system('mv *.pdf ' + Session + '/PDF/')
os.system('mv *.py ' + Session + '/Scripts/')
os.system('mv *.npy ' + Session + '/NPY/')
os.system('mv *.log ' + Session + '/LOG/')
os.system('mv *.listobs ' + Session + '/LOG/')
os.system('mv *.dic ' + Session + '/LOG/')
