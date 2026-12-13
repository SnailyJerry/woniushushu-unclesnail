"""Pip and the apple. Original creature, five camera set-ups, two-sided fruit.
Live bite edges share their vertices with the flesh. Everything is a function of t.
"""
def scene(kind):
    random.seed(335)
    R=random.uniform
    s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.74,1.45,1.992,1)
    s.view_settings.exposure=-.46
    s.cycles.max_bounces=4
    s.cycles.sample_clamp_indirect=2.1
    Z=1.265
    sk=mat('Apple peel','A90224',.327,.168,143,'FF3914',3.81,coat=.19,sss=.048)
    fleck=mat('Lenticels','FFAF6B',.4,sss=.15)
    pulp=mat('Ivory pulp','FFE296',.51,.5,91,'FFF5CE',14,sss=.16)
    glint=mat('Window','FFFBDF',.21,emit=1.34)
    redchip=mat('Broken peel','E20B19',.31,coat=.26)
    wood=mat('Stem','47200B',.65,.42,32,'A04F10')
    vein=mat('Leaf vein','A8CF3B',.51)
    colors=[mat('Leaf','1E6629',.47,.24,88,'80B51C',4,sss=.055),
            mat('Apple leaf','10471C',.58,.21,63,'4FA23D',4,sss=.048),
            mat('Spring','2F771E',.55,.25,74,'B1D327',3,sss=.055)]
    # Project each hemisphere to a sphere with lobes and a dimple at each pole.
    def point(x,y,z):
        a=np.arctan2(y,x)
        r=1.455*(1+.136*z-.042*z*z+.013*np.cos(a*5+.31)*(1+1.6*z*z))
        h=Z+1.402*z-.399*np.exp(-20*(1-z*z))*z+.051*np.cos(5*a+.31)*z*(1-z*z)*np.exp(-5*(1-z*z))*11
        return x*r,y*r,h
    n=160
    phi=tau*np.arange(n)/n
    cs=np.cos(phi);sn=np.sin(phi)
    q=np.linspace(0,1,85)[:,None]
    def ring(side,size,push):
        dent=1+.049*np.cos(8*phi+side)+.022*np.cos(17*phi+.71)+.013*np.sin(29*phi)
        theta=np.arcsin(size*dent)*(1-q)+q*pi*.5
        v=point(side*np.cos(theta),cs*np.sin(theta),sn*np.sin(theta))
        mesh=np.stack(v,axis=-1)
        mesh[:,:,0]+=side*push*np.exp(-7*theta**2)
        return mesh
    def surf(name,arr,m,reverse=False):
        rows,cols,_=arr.shape
        v=arr.reshape((-1,3)).tolist()
        f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(rows-1) for j in range(n)]
        if reverse:f=[tuple(reversed(x)) for x in f]
        return geom(name,v,f,m)
    def sync(o,v):
        o.data.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
        o.data.update()
    left=surf('First mouthful',ring(-1,.02,0),sk)
    right=surf('Far cheek',ring(1,.02,0),sk,True)
    def bore(a,b):
        layers=[]
        for side,w in [(-1,a),(1,b)]:
            x=w[:,0];y=w[:,1];z=w[:,2]-Z
            seg=[]
            for d,sz in [(0,1),(.015,.954),(.085,.881),(.203,.908),(.34,.911),(.55,.897),(.74,.883),(1,.901)]:
                Y=y*sz*(1-d)+d*.43*cs
                H=z*sz*(1-d)+d*.427*sn
                seg.append(np.stack([x*(1-d),Y,Z+H],axis=-1))
            layers.extend(seg[:-1] if side<0 else seg[::-1])
        return np.array(layers)
    inside=surf('Bite marks',bore(ring(-1,.02,0)[0],ring(1,.02,0)[0]),pulp,True)
    # Stable freckles live outside the two cut zones.
    for j in range(554):
        z=R(-.86,.92);a=R(0,tau);r=sqrt(1-z*z);x=cos(a)*r;y=sin(a)*r
        if abs(x)>.91:continue
        h=R(.003,.012)
        ball('Freckle',point(x,y,z),h,fleck,None,8)
    tube('Stalk',[[(.143*u**1.6,.033*u,Z+1.001+.545*u,.068-.022*u) for u in np.linspace(0,1,22)]],wood,None,4)
    def leaf(root,start,forward,bend,lift,width,shade,detail=1):
        F=V(forward);a=V((-F.y,F.x,0)).normalized()
        def P(u,v):
            u,v=float(u),float(v)
            mid=V(start)+F*u+a*bend*sin(pi*u)+V((0,0,lift*sin(pi*u)))
            w=width*max(0,sin(pi*u))**.76*(1+.018*sin(116*u+v))
            curl=(-.19*abs(v)**1.75+.033*v*sin(u*pi*1.56)) if width>1 else (.15*abs(v)**1.5+.11*v*sin(u*pi*1.56))
            return mid+w*(v*a+V((0,0,curl)))
        grid('Silk leaf',[[P(u,v) for v in np.linspace(-1,1,11)] for u in np.linspace(0,1,55)],shade,root)
        if detail:
            veins=[[(*P(u,0),(.006+.012*width)*(1.1-.91*u)) for u in np.linspace(0,1,34)]]
            for i in range(11):
                u=.023+.073*i
                for h in (-1,1):
                    veins.append([(*P(u+.142*v,h*v),(.003+.004*width)*(1-v*.79)) for v in np.linspace(0,.96,15)])
            tube('Branching veins',veins,vein,root,1)
    stem=ob('Shaking leaf');stem.location=(.061,.016,Z+1.361)
    leaf(stem,(0,0,0),(-1.025,.747,.109),-.36,.146,.467,colors[1])
    leaf(None,(-.78,-.02,.769),(-5.379,.04,-.08),0,.205,1.205,colors[0])
    leaf(None,(.91,-.74,.751),(2.99,4.069,.19),-.094,.161,1.546,colors[0])
    leaf(None,(1.033,-.025,.628),(2.63,-1.666,-.34),-.08,.048,1.36,colors[1])
    drop=mat('Dew','ECFFFF',.116,trans=.84,coat=.3)
    for pt,h in [((-2.486,-.599,.869),.089),((-2.284,-.628,.822),.036),((2.15,1.129,.993),.052)]:
        ball('Dew drop',pt,(h,h,h*.774),drop,None,24)
    # A sunlit orchard of layered trees. Light passes through the completed aperture.
    moss=mat('Ground','526C14',.8,.53,71,'97A934',3)
    box('Floor',(0,0,-.23),(39,39,.43),moss,None,0)
    orchard=[mat('Orchard',m,.8,emit=.52) for m in ['84BD40','397E4E','A1C739','196550','73A832','EAED74','B7D967']]
    # Group foliage around tapered trunks. Leave a bright backlit gap behind the bore.
    sunfleck=mat('Sky flecks','FFEBB3',.7,emit=2.21)
    for j in range(39):
        a=j*tau/39;r=R(14.7,20.2);x=r*cos(a);y=r*sin(a)
        if cos(a)<-.958:continue
        H=R(2.51,4.88)
        tube('Trunk',[[(x+.26*sin(u*4.3),y+.19*u,H*u,.35-.238*u) for u in np.linspace(0,1,10)]],wood,None,0)
        ball('Shrubs',(x,y,.48),(2.42,2.54,R(.95,1.94)),random.choice(orchard),None,14)
        for i in range(16):
            a=R(0,tau);h=R(0,2.351)
            loc=(x+h*sin(a),y+h*cos(a),H+R(-.43,1.368))
            ball('Foliage',loc,(R(.86,2.23),R(.85,2.153),R(.711,1.64)),random.choice(orchard),None,14)
        for i in range(12):
            ball('Sun spot',(x*.838+R(-1.48,1.48),y*.838+R(-1.48,1.48),R(.63,4.747)),R(.027,.121),sunfleck,None,9)
    random.seed(620)
    for i in range(147):
        a=R(0,tau);r=R(1.53,5.6)
        leaf(None,(r*cos(a),r*sin(a),.005),(R(-.61,.61),R(-.51,.51),R(.04,.72)),.04,.16,R(.079,.264),random.choice(colors),0)
    flor=mat('Chalk white','FFFFEC',.48,emit=.21)
    sun=mat('Saffron','FFAE16',.47,.19,83)
    for i in range(45):
        a=R(0,tau);r=R(1.55,5.25);x,y=r*cos(a),r*sin(a);z=R(.2,.785)
        if abs(y)<.5:continue
        if y<0 and abs(x)<4:z*=.57
        fl=ob('Meadow bloom');fl.location=(x,y,z);fl.rotation_euler=(R(0,1.3),R(-.6,.6),R(-1,1))
        rod('Stem',(x,y,0),(x,y,z),.014,colors[1])
        for j in range(9):
            a=j*tau/9;ball('Petal',(.122*cos(a),.122*sin(a),0),(.103,.045,.028),flor,fl,12).rotation_euler.z=a
        ball('Centre',(0,0,.036),(.062,.062,.052),sun,fl,16)
    mote=mat('Pollen dust','FFED9B',.35,emit=3.6)
    specks=[]
    for i in range(145):
        x=R(-5.6,5.6);y=R(-3,7)
        specks.append((ball('Pollen',(x,y,0),R(.003,.016),mote,None,8),x,R(.2,4.4),R(0,tau)))
    # Pip. A sapphire back, butter-yellow feet, uneven velvet tufts and two amber pompons.
    down=mat('Turquoise velvet','007F9F',.64,.175,91,'21CEBA',6,sss=.096)
    sh=mat('Sea blue velvet','00638A',.51,.23,76,'17ABAE',4,sss=.081)
    fluff=mat('Fluff','62DECC',.72,sss=.12)
    # Give the head its own red velvet and lit tips. Keep body spots, feelers and feet independent.
    head_velvet=mat('Poppy velvet','D30026',.71,.175,91,'FF3322',6,sss=.085)
    head_fuzz=mat('Poppy fuzz','FF8053',.75,sss=.109)
    edge=head_velvet.node_tree.nodes.get('Principled BSDF').inputs
    edge['Sheen Weight'].default_value=.32
    edge['Sheen Tint'].default_value=C('FFBF91')
    edge['Sheen Roughness'].default_value=.46
    cream=mat('Vanilla','FFE6A1',.52,.12,72,sss=.083)
    black=mat('Iris','101424',.18,coat=.45)
    lip=mat('Smile','411D27',.42)
    tongue=mat('Tongue','FF7371',.53,sss=.16)
    blush=mat('Blush','FF9671',.5,sss=.19)
    def hairs(parent,r,count,H,fiber=fluff):
        tuft=[]
        for i in range(count):
            z=R(-.65,1);a=R(0,tau);d=sqrt(1-z*z)
            if d*sin(a)<-.492 and z<.63:continue
            v=V((d*cos(a),d*sin(a),z));h=H*R(.38,1.36)
            tuft.append([(*(v*(r-.004)),.0027),(*(v*(r+h*.63)),.0019),(*(v*(r+h)+V((-.006,.008,.001))),.00052)])
        tube('Soft fuzz',tuft,fiber,parent,0)
    head=ob('Pip')
    ball('Cheeks',(0,0,0),(.374,.351,.37),head_velvet,head,56)
    hairs(head,.365,628,.037,head_fuzz)
    ball('Muzzle',(0,-.253,-.086),(.292,.121,.207),cream,head,48)
    eyes=[];ears=[]
    for d in [-1,1]:
        b=ob('Blink',None,head);b.location=(d*.164,-.3,.06);b.rotation_euler.z=d*.278
        ball('Ink eye',(0,0,0),(.068,.053,.087),black,b,40)
        ball('Star',(-.017,-.047,.033),.016,glint,b,16)
        ball('Starlet',(.022,-.047,-.017),.0075,glint,b,12)
        eyes.append((d,b))
        ball('Rosy cheek',(.225*d,-.322,-.048),(.054,.017,.034),blush,head,32).rotation_euler.z=d*.59
        for x,z in [(.199,-.078),(.225,-.07),(.183,-.099)]:
            ball('Dot',(x*d,-.345,z),.008,sun,head,12)
        a=ob('Plume',None,head);a.location=(d*.128,-.056,.306)
        tube('Feeler',[[(d*.115*u,-.039*u*u,.228*u,.019-.008*u) for u in np.linspace(0,1,12)]],sh,a,3)
        ball('Gold tip',(d*.115,-.039,.23),(.056,.054,.06),sun,a,28)
        ears.append((d,a))
    smile=tube('Grin',[[(.092*u,-.376+.011*u*u,-.144+.048*u*u,.012) for u in np.linspace(-1,1,17)]],lip,head,3)
    mouth=ob('Bite',None,head);mouth.location=(0,-.367,-.109)
    ball('Mouth',(0,0,0),(.108,.024,.092),lip,mouth,38)
    ball('Tongue',(0,-.021,-.046),(.067,.011,.034),tongue,mouth,28)
    crumb=ob('Last bite',None,head); crumb.location=(.168,-.366,-.107)
    ball('Apple crumb',(0,0,0),(.056,.032,.038),pulp,crumb,15)
    ball('Red flake',(.016,-.024,.018),(.04,.014,.018),redchip,crumb,15).rotation_euler.y=-.29
    segs=[]
    for i in range(1,8):
        b=ob('Caterpillar');rad=[.282,.267,.26,.247,.238,.212,.164][i-1]
        ball('Tuft',(0,0,0),rad,sh if i%3==1 else down,b,36)
        hairs(b,rad,225,.03)
        for side in [-1,1]:
            ball('Spot',(.0,side*.866*rad,.484*rad),(.055,.019,.056),cream,b,16).rotation_euler.x=.54*side
            ball('Toe',(.022,side*.591*rad,-.775*rad),(.087,.082,.075),sun,b,18)
        segs.append(b)
    crumbs=[]
    for start,side,num,x0 in [(1.92,-1,12,1.444),(2.584,-1,18,1.414),(3.001,-1,9,1.375),(5.792,1,43,1.401)]:
        for i in range(num):
            r=R(.014,.072);d=R(0,tau)
            chip=ball('Juice' if i%5==0 else 'Flake',(0,0,0),(r,r*.77,r*.64),[drop,redchip,pulp,pulp,pulp][i%5],None,12)
            crumbs.append((chip,V(chip.scale),start+R(0,.038),V((side*x0,.227*cos(d),Z+.217*sin(d))),V((side*R(.39,2.16),R(-1.82,1.82),R(.28,2.98))),d))
    light('Morning',(-3.9,-4.76,6.14),'FFF1D6',641,3.28)
    light('Gold edge',(1.2,4.27,5.37),'FFE791',1248,2.31)
    light('Blue fill',(5.01,-2.56,3.74),'B8F1FF',347,3.74)
    light('Rim',(-4.7,3.14,3.72),'FFEFC6',577,2.62)
    def position(x):
        d=max(0,x-1.61);a=min(d/.904,1.19)
        return V((min(x,1.61)+.904*sin(a)+max(0,d-1.19*.904)*cos(a),
                  .904*(1-cos(a))+max(0,d-1.19*.904)*sin(a),Z)),a
    def pose(t):
        def pulse(at,d):return exp(-((t-at)/d)**2)
        bite=pulse(1.92,.082)+pulse(2.584,.109)+.46*pulse(3.004,.062)
        pop=sm(5.774,6.116,t);proud=sm(8.31,8.86,t)
        entry=sm(2.586,5.784,t)
        x=-3.271+1.33*sm(.097,1.544,t)-.142*pulse(1.64,.154)+.222*pulse(1.937,.115)-.16*pulse(2.262,.213)+.321*sm(2.378,2.622,t)+2.653*entry+.13*sin(14.3*t)*sin(pi*entry)**2+.847*pop+.083*pulse(6.11,.123)+2.296*sm(6.879,9.073,t)
        # Skin, pulp, shaking leaf and debris use the same bite instants.
        hole=.00001+.172*sm(1.902,2.023,t)+.19*sm(2.56,2.737,t)+.028*sm(2.977,3.079,t)
        exitSize=.00001+.39*sm(5.768,5.925,t)
        l=ring(-1,hole,-bite*.058)
        r=ring(1,exitSize,.054*pulse(5.204,.082)+.105*pulse(5.625,.101))
        sync(left,l);sync(right,r);sync(inside,bore(l[0],r[0]))
        kick=sum((sin((t-u)*23)*exp(-(t-u)*6) if t>u else 0) for u in [1.923,2.59,3.01,4.1,5.194,5.637,5.791])
        stem.rotation_euler=(-.295+.031*sin(t*2.9)+.51*kick,-.068*sin(t*2)+.441*kick,-.14+.065*sin(t*2.3))
        c,theta=position(x)
        c.z+=.039*sin(t*5.8)*(1-entry)+.085*pulse(1.566,.17)+.102*pulse(2.37,.14)+.15*pulse(6.156,.168)+.107*sm(7,8,t)+.069*proud+.031*sin(7*t)*pop
        head.location=c
        head.rotation_euler=(.081-.181*bite-.192*proud+.141*pulse(1.31,.142),.066*sin(t*4.6)+.18*pulse(6.645,.174)-.165*proud-.137*pulse(9.389,.203),
            1.004+.343*sm(.896,1.853,t)-.217*pulse(2.263,.216)+.109*sm(2.29,2.48,t)-.435*pop+.49*sm(6.755,8.703,t)+.076*sin(t*5)*proud+.042*pulse(9.41,.156))
        head.scale=(1+.091*bite,1-.073*bite,1+.045*bite)
        for i,b in enumerate(segs):
            u=i+1
            pos,a=position(x-.304-.232*i+.041*sin(8.48*t-u*1.249))
            h=sm(1.34,2.017,abs(pos.x))
            pos.z+=h*(-.039-.017*u-.045*sm(2.51,3.5,abs(pos.x))+.114*max(0,sin(8.48*t-u*.85))*sin(pi*u/8))+.081*proud*(1-i/6)
            if pos.x<-.785:
                v=(-pos.x-.78)/5.379
                floor=.769-.08*v+.205*sin(pi*v)
                foot=[.282,.267,.26,.247,.238,.212,.164][i]*.775+.077
                land=sm(1.15,1.833,-pos.x)
                pos.z=mix(pos.z,floor+foot+.119*max(0,sin(8.48*t-u*.85))**2*sin(pi*u/8)+.077*(i==0),land)
            b.location=pos;b.rotation_euler.z=a;b.scale=(1.071+.092*sin(8.48*t-u*1.26),1,1)
        close=max(pulse(f,.071) for f in [.568,1.943,2.606,5.9,6.421,8.931])
        for d,e in eyes:e.scale.z=1-.955*max(close,pulse(9.41,.095) if d<0 else 0)
        for d,e in ears:e.rotation_euler=(.186*sin(t*5.48+d)+.69*bite+.33*pulse(6.012,.205),.079*sin(6.2*t)+d*.052-.22*proud,0)
        opening=max(pulse(1.81,.094),pulse(2.461,.125),.96*sm(2.78,2.903,t)*(1-sm(3.41,3.6,t)),.86*pulse(6.096,.223),.65*pulse(8.644,.215))
        mouth.scale=(1,max(.0001,sm(.16,.32,opening)),max(.01,opening)) if opening>.16 else (.0001,)*3
        smile.scale=(.001,)*3 if opening>.16 else (1,1,1)
        crumb.scale=(sm(5.792,5.911,t),)*3
        for chip,size,start,p0,v,a in crumbs:
            dt=t-start
            chip.location=p0+dt*v+V((0,0,-5.67*dt*dt))
            chip.scale=size*(sm(0,.039,dt)*(1-sm(.381,.773,dt)))
            chip.rotation_euler=(dt*9,a+dt*11,dt*6)
        for pt,xx,zz,a in specks:
            pt.location.x=xx+.17*sin(t*1.73+a);pt.location.z=zz+.22*sin(t*1.3+a)
        if t<1.666:
            u=t/1.666
            orient(cam,(-2.07+.83*u,-10.13+1.17*u,2.892+.081*u),(-1.451+.522*u,0,1.459),50+5.1*u,-.028,.172)
        elif t<3.625:
            u=(t-1.666)/1.959
            k=sm(1.791,3.558,t)
            orient(cam,(-1.175-4.374*k,-5.743+2.19*k,1.965+.248*u),(-1.859+.409*u,0,1.314),73-7*u,-.033,.79)
        elif t<4.917:
            u=(t-3.625)/1.292
            orient(cam,(-6.57,-2.58+1.959*u,2.099-.73*u),(-1.29,0,Z),61+18*u,.025,.57)
        elif t<7.542:
            u=(t-4.917)/2.625
            orient(cam,(5.058-.795*u,-4.498-.332*u,1.745+.113*u),(1.313+.322*pop,0,1.333),62+4*pop-7*sm(6.98,7.55,t),-.038,.61)
        else:
            u=sm(7.542,9.75,t)
            orient(cam,(9.423+2.16*u,-3.281+3.394*u,2.213-.921*u),(1.09-.094*u,.513+.063*u,1.426),56+6*u,.027*(1-u),1.46)
            cam.data.dof.focus_distance=(cam.location-c.lerp(V((.17,0,Z)),.253)).length
    return pose
