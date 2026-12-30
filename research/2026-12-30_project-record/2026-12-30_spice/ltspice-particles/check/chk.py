"""Reads every drawing back into a netlist: no loose pins, no joints in the middle of a wire, no double names"""
import sys,glob; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from sch import *
for f in sorted(glob.glob(KIT+'*.asc')):
    try: n=netlist(f); print('ok ',f.split('/')[-1],len(n.splitlines()),'lines')
    except Exception as e: print('BAD',f.split('/')[-1],repr(e)[:300])
