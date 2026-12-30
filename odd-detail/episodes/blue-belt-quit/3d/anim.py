import sys,time,os;sys.path.insert(0,'.');from scene import *
N=60;sc,cam=build();settings(sc,720,1280,28);sc.render.use_persistent_data=True;sc.cycles.seed=1
L=lambda a,b,e:tuple(p+(q-p)*e for p,q in zip(a,b))
for i in range(N):
    fp=os.path.abspath('f/%03d.png'%i)
    if os.path.exists(fp): continue
    x=i/(N-1);e=x*x*(3-2*x)*.75+x*.25;t=time.time()
    aim(cam,L((.10,-.66,.33),(-.035,-.36,.17),e),L((.0,.17,.055),(-.004,.06,.045),e),(0,-.05,.035));sc.render.filepath=fp;bpy.ops.render.render(write_still=True);print('F',i,round(time.time()-t,1),flush=True)
