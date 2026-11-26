from copy import replace
import re

def zawiera_ds(a):
    if 'data science' in a:
        print('True')
    else:
        print('False')

zawiera_ds('data science')
zawiera_ds('ghbxgndata sciencebn')
def zawiera_d_lub_s(a):
    if 'data' in a or 'science' in a:
        print('True')
    else:
        print('False')

zawiera_d_lub_s('kfdndata.bmf')
zawiera_d_lub_s('vfbndsciencencgbxdfb')


def five(a):
    print(re.search('5',a))
five('kfjcgh5fdkhg')
a='kfjcgh5fd5khg'
print(re.search('5',a),
re.match('5',a),
re.fullmatch('5',a),
re.findall('5',a),
re.finditer('5',a))
#re.sub('','',string)
print(re.split('5',a))