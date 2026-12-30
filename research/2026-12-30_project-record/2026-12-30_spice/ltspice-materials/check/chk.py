"""Reads every drawing back into a netlist: no loose pins, no joints in the middle of a wire, no double names"""
import sys,glob; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from sch import *
for f in sorted(glob.glob(KIT+'*.asc')):
    try: n=netlist(f); print('ok ',f.split('/')[-1],len(n.splitlines()),'lines')
    except Exception as e: print('BAD',f.split('/')[-1],repr(e)[:300])
