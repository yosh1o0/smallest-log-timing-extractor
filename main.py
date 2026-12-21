# Golfed after testing the readable draft (47 on the public near-miss
# case, exact 30-digit sums): one regex over the whole input.
from os import getenv,makedirs
from re import*
from glob import*
f=glob(getenv('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0]
makedirs(o:=getenv('MAKEFUN_OUTPUT_DIR','/output'),exist_ok=1)
open(o+'/'+f.split('/')[-1][:-2]+'out','w').write(str(sum(map(int,findall(r'took=(\d{1,30})ms',open(f).read())))))
