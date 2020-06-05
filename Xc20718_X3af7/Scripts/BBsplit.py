prefixList = ['uid___A002_Xc20718_X3af7', 'uid___A002_Xc20718_X3d29']
for prefix in prefixList:
    importasdm(prefix)
    listobs(prefix+'.ms', spw='', scan='', verbose=True, listfile=prefix+'.listobs')
#
prefixList = ['uid___A002_Xc20718_X3af7', 'uid___A002_Xc20718_X3d29']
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
