import glob,re
e,=glob. glob('/input/*')
open('/output/%sout'%e[7:-2],'w').write(str(sum(map(int,re.findall('took=(\d{1,30})ms',open(e).read())))))