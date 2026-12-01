from math import cos, sin, pi
from itertools import product
title='A genus-two degeneration'
subtitle='Q4184'
formula='Two cut pieces and their cover data'
alt='The two circles represent pants components. The bridge is a separating pinched curve. A loop at each component marks a pinched nonseparating curve. To avoid splitting either piece, choose a character taking value one on both loop classes.'
notes=['The two circles represent pants components.', 'The bridge is a separating pinched curve. A', 'loop at each component marks a pinched', 'nonseparating curve. To avoid splitting either', 'piece, choose a character taking value one on', 'both loop classes.']
lines=[]
dots=[]
labels=[]
for side, name in [(-1,"a"),(1,"b")]:
    x=.62*side
    circle=[(x+.31*cos(2*pi*i/36),.30*sin(2*pi*i/36),.08)
            for i in range(37)]
    loop=[(x+.27*cos(2*pi*i/36),.08*side,.58+.27*sin(2*pi*i/36))
          for i in range(37)]
    lines.extend([("curve",circle),("tangent",loop),
                  ("grid",[(x,0,.08),(x,.08*side,.31)])])
    labels.extend([(name,(x,.08*side,.86),4,-11),
                   ("P"+name,(x,0,.08),4,1)])
lines.append(("axis",[(-.31,0,.08),(.31,0,.08)]))
labels.append(("c",(0,0,.08),2,-18))
