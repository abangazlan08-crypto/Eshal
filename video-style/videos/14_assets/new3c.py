import sys,os,concurrent.futures as cf
sys.path.insert(0,'..');import series
with cf.ThreadPoolExecutor(2) as x:
    for r in x.map(series.go,[('osman',n) for n in (11,12,13,14)]):print(*r)
