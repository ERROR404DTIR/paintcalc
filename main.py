#!/usr/bin/env python3
import argparse,math
p=argparse.ArgumentParser(description="Wall paint estimator");p.add_argument("--length",type=float,required=True);p.add_argument("--width",type=float,required=True);p.add_argument("--height",type=float,required=True);p.add_argument("--openings",type=float,default=0);p.add_argument("--coats",type=int,default=2);p.add_argument("--coverage",type=float,default=10);p.add_argument("--waste",type=float,default=10);a=p.parse_args()
if min(a.length,a.width,a.height,a.coverage)<=0 or a.coats<1 or a.openings<0 or a.waste<0:p.error("Invalid dimensions, coats or allowances")
area=2*(a.length+a.width)*a.height-a.openings
if area<=0:p.error("Openings exceed wall area")
litres=area*a.coats/a.coverage*(1+a.waste/100)
print(f"Net area: {area:.2f} m²\\nPaint: {litres:.2f} L\\nBuy at least: {math.ceil(litres)} L")
