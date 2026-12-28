"""run in vs/: four new whole Osman takes with the changed 6a line"""
import sys,concurrent.futures as cf
sys.path.insert(0,'..');import series
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(series.go,[('osman',n) for n in (31,32,33,34)]):print(*r)
