from glob import glob
from re import findall
path=glob('/input/*')[0]
total=sum(map(int,findall(r'took=(\d+)ms',open(path).read())))
open('/output/'+path[7:-3]+'.out','w').write(str(total))
