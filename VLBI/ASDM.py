prefix = 'uid___A002_Xbec3cb_X1f4e'
#-------- Import ASDM to generate MS
importasdm(prefix)
#-------- Modify source name
browsetable(tablename = prefix +'.ms')  # Edit the FIELD table to modify the source names for ICRF standard (e.g. QSO B0003-066 -> J0006-0623).
listobs(prefix+'.ms', scan='', spw='', verbose=True, listfile=prefix+'.listobs')
