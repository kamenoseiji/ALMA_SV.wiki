# Feature
solveDterm.py accepts a single MS. To process multiple ExecBlocks that form a polarization session, it is necessary to split and concatenate MSs into one. Here is an example script to split and concatenate using CASA.
If a session consists of a single MS (e.g. VLBI single ExecBlock), skip this process.

# Usage
Prepare a running script (e.g. BBsplit.py) that describes for example:

    #---- Import ASDMs
    prefixList = ['uid___A002_Xc20718_X3af7', 'uid___A002_Xc20718_X3d29']
    for prefix in prefixList:
        importasdm(prefix)
        listobs(prefix+'.ms', spw='', scan='', verbose=True, listfile=prefix+'.listobs')
    #---- Split SPWs used in atmCal and Polarization
    # format : [[SPWs for BB1 of ASDM1, SPWs for BB1 of ASDM2], [SPWs for BB2 of ASDM1, SPWs for BB2 of ASDM2], … ]
    BB_spw = [['17','5'],['19','7'],['21','9'],['23','11']]
    for BB_index in range(4):
        comvis = []
        BBSPW = BB_spw[BB_index]
        for file_index in range(len(prefixList)):
            prefix = prefixList[file_index]
            split(prefix+'.ms', outputvis=prefix+'BB' + `BB_index + 1` + '.ms', spw=BBSPW[file_index], datacolumn='DATA')
            comvis.append(prefix + 'BB' + `BB_index + 1` + '.ms')
        #
        concat(vis=comvis, freqtol='0.5MHz', dirtol='0.1arcsec', concatvis='BB' + `BB_index + 1` + '.ms')
    #
    for BB_index in range(4):
        prefix = 'BB' + `BB_index + 1`
        listobs(prefix+'.ms', spw='', scan='', verbose=True, listfile=prefix+'.listobs')
    #
    for BB_index in range(4):
        for file_index in range(len(prefixList)):
            prefix = prefixList[file_index]
            os.system('rm -rf ' + prefix+'.ms')
            os.system('rm -rf ' + prefix + 'BB' + `BB_index + 1` + '.ms')
        #
    #


then, run with a command:

    casa -c BBsplit.py

# Outputs
- BB1.ms, BB2.ms, BB3.ms, BB4.ms