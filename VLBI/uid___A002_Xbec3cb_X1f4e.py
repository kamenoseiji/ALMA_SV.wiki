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
#-------- Import ASDM to generate MS
'''
importasdm(prefix)
#-------- Modify source name
browsetable(tablename = prefix +'.ms')  # Edit the FIELD table to modify the source names for ICRF standard (e.g. QSO B0003-066 -> J0006-0623).
listobs(prefix+'.ms', scan='', spw='', verbose=True, listfile=prefix+'.listobs')
'''
#-------- Check Tsys and scans
atmSPWs = [9, 11, 13, 15]
execfile(SCR_DIR + 'checkPolCalScans.py')
'''
#-------- Bandpass table
BPscan = 68
spwList  = [17, 19, 21, 23]
execfile(SCR_DIR + 'checkBP.py')
#-------- Check gain solutions
BPscan = 68
scanList = [3   , 4   , 6   , 7   , 8   , 9   , 10  , 11  , 12  , 13  , 14  , 15  , 16  , 17  , 19  , 20  , 21  , 22  , 23  , 24  , 25  , 26  , 27  , 28  , 29  , 30  , 31  , 32  , 33  , 34  , 35  , 36  , 37  , 38  , 39  , 40  , 41  , 42  , 43  , 44  , 45  , 46  , 47  , 48  , 49  , 50  , 51  , 52  , 53  , 54  , 55  , 56  , 57  , 58  , 59  , 60  , 61  , 62  , 63  , 64  , 66  , 67  , 68  , 69  , 70  , 71  , 72  , 73  , 74  , 75  , 76  , 77  , 79  , 80  , 81  , 82  , 83  , 84  , 85  , 86  , 87  , 88  , 89  , 90  , 91  , 92  , 93  , 94  , 95  , 96  , 97  , 98  , 99  , 100 , 101 , 103 , 104 , 105 , 106 , 107 , 108 , 109 , 110 , 111 , 112 , 113 , 114 , 115 , 116 , 117 , 118 , 119 , 120 , 121 , 122 , 123 , 124 , 125 , 126 , 127 , 128 , 129 , 130 , 131 , 132 , 133 , 134 , 135 , 136 , 137 , 138 , 139 , 140 , 141 , 142 , 143 , 144 , 145 , 146 , 147 , 148 , 150 , 151 , 152 , 153 , 154 , 155 , 156 , 157 , 158 , 159 , 160 , 161 , 163 ]
for spw in spwList:
    PolList = ['Pol X', 'Pol Y']
    execfile(SCR_DIR + 'checkGain.py')
    antFile = prefix + '.Ant.npy'
    timeFile = prefix + '-SPW' + `spw` + '.TS.npy'
    GainFile = prefix + '-SPW' + `spw` + '.GA.npy'
    execfile(SCR_DIR + 'plotGain.py')
#
AprioriDic = {
'J0132-1654': [0.6275,  0.0100,  0.006,  0.0],
'J0243-0550': [0.3,     0.0,     0.0,    0.0],
'J0241-0815': [0.5,     0.0,     0.0,    0.0],
'J0006-0623': [2.2795,  0.2363,  0.1619, 0.0]
}
#-------- D-term solutions
BPscan = 68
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
'''
