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
#-------- Check gain solutions
BPscan = 66
scanList = [3   , 4   , 6   , 7   , 8   , 9   , 10  , 11  , 12  , 13  , 14  , 15  , 16  , 17  , 19  , 20  , 21  , 22  , 23  , 24  , 25  , 26  , 27  , 28  , 29  , 30  , 31  , 32  , 33  , 34  , 35  , 36  , 37  , 38  , 39  , 40  , 41  , 42  , 43  , 44  , 45  , 46  , 47  , 48  , 49  , 50  , 51  , 52  , 53  , 54  , 55  , 56  , 57  , 58  , 59  , 60  , 61  , 62  , 63  , 64  , 66  , 67  , 68  , 69  , 70  , 71  , 72  , 73  , 74  , 75  , 76  , 77  , 79  , 80  , 81  , 82  , 83  , 84  , 85  , 86  , 87  , 88  , 89  , 90  , 91  , 92  , 93  , 94  , 95  , 96  , 97  , 98  , 99  , 100 , 101 , 103 , 104 , 105 , 106 , 107 , 108 , 109 , 110 , 111 , 112 , 113 , 114 , 115 , 116 , 117 , 118 , 119 , 120 , 121 , 122 , 123 , 124 , 125 , 126 , 127 , 128 , 129 , 130 , 131 , 132 , 133 , 134 , 135 , 136 , 137 , 138 , 139 , 140 , 141 , 142 , 143 , 144 , 145 , 146 , 147 , 148 , 150 , 151 , 152 , 153 , 154 , 155 , 156 , 157 , 158 , 159 , 160 , 161 , 163 ]
spwList  = [17, 19, 21, 23]
for spw in spwList:
    PolList = ['Pol X', 'Pol Y']
    execfile(SCR_DIR + 'checkGain.py')
    antFile = prefix + '.Ant.npy'
    timeFile = prefix + '-SPW' + `spw` + '.TS.npy'
    GainFile = prefix + '-SPW' + `spw` + '.GA.npy'
    execfile(SCR_DIR + 'plotGain.py')
#
