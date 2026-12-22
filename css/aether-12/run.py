import sys,os;sys.path.insert(0,'/root/ae/r3');import scene
for st in (0,1):
    for i in range(st,151,2):
        p=f'/root/ae/r3/f/{i:03d}.png'
        if not os.path.exists(p): scene.shoot(i/30,p,1080,16)
