"""Nocturne 01. Exploded layers, cut-away enamel dial, oscillating balance.
The exposed mechanism is a visual design study, not a calibrated escapement.
Units are centimetre-like studio units. Twelve o'clock points along positive Y.
"""
def scene(kind):
    titanium=mat('Sandblasted navy','1E2737',.305,.075,198,metal=.84)
    steel=mat('Satin titanium','596576',.234,.055,224,metal=.96)
    white=mat('Mirror chamfer','DFECF7',.135,metal=.99)
    ink=mat('Engraving','050812',.43,metal=.36)
    gold=mat('Pink gold','F5B375',.19,metal=.94)
    brass=mat('Cut wheel','D89046',.27,.046,132,metal=.91)
    gilt=mat('Champagne','FFCF93',.192,metal=.91)
    blue=mat('Heat blue','103B78',.205,metal=.85)
    ruby=mat('Ruby','BC063C',.142,metal=.41,coat=.82,emit=.13)
    pearl=mat('Lume','C1EDEE',.29,emit=.38)
    printmat=mat('Foil','FEE1AC',.34,metal=.41,emit=.21)
    vermilion=mat('Tip','FF5013',.23,coat=.42,emit=.28)
    enamel=mat('Midnight','082342',.299,.07,276,coat=.21,metal=.5)
    bg=mat('Darkroom','050811',.5,metal=.31)
    s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.098,.129,.206,1)
    nodes=s.world.node_tree.nodes
    link=s.world.node_tree.links.new
    path=nodes.new('ShaderNodeLightPath')
    mixnode=nodes.new('ShaderNodeMixRGB')
    mixnode.inputs[1].default_value=(.098,.129,.206,1)
    mixnode.inputs[2].default_value=(.005,.008,.014,1)
    link(path.outputs['Is Camera Ray'],mixnode.inputs[0])
    link(mixnode.outputs[0],nodes.get('Background').inputs[0])
    s.cycles.max_bounces=4
    s.cycles.glossy_bounces=3
    group=[ob(name) for name in ['Casing','Clockwork','Enamel','Chapter','Hands','Bezel']]
    case,engine,face,scale,hands,bezel=group
    def r(p,z,a,b,d,m,x=0,y=0,edge=.007,N=160):
        return dial('Lathe',(x,y,z),a,d,m,p,edge,False,N,b)
    def rad(p,a,R,z,w,l,h,m,edge=.003,x=0,y=0):
        obj=box('Inset',(x+R*sin(a),y+R*cos(a),z),(w,l,h),m,p,edge,3)
        obj.rotation_euler.z=-a
        return obj
    def gem(p,x,y,z,dim=1):
        r(p,z,.077*dim,.043*dim,.023,gold,x,y,.003,48)
        ball('Jewel',(x,y,z+.006),(.054*dim,.054*dim,.026*dim),ruby,p,36)
        r(p,z+.03*dim,.013*dim,0,.01,ink,x,y,.002,32)
    def screw(p,x,y,z,dim=.05):
        r(p,z-.01,dim*1.21,0,.025,ink,x,y,.004,40)
        r(p,z,dim,0,.022,white,x,y,.004,40)
        rad(p,x*4+y,0,z+.012,dim*.24,dim*1.74,.003,ink,.0009,x,y)
    def gear(p,x,y,z,rad0,teeth,arms,col,phase):
        rotor=ob('Gear %d'%teeth,None,p);rotor.location=(x,y,z)
        R=rad0
        # One manifold toothed rim. Small bevels break the flat specular reflection.
        v=[];faces=[]
        for i in range(teeth):
            for fract,rho in [(0,R-.018),(.22,R+.019),(.52,R+.019),(.78,R-.018)]:
                a=tau*(i+fract)/teeth+phase
                for d,h in [(rho,-.026),(rho,.026),(R*.742,.026),(R*.742,-.026)]:
                    v.append((cos(a)*d,sin(a)*d,h))
        for i in range(teeth*4):
            j=(i+1)%(teeth*4)
            for k in range(4):
                b=(k+1)%4;faces.append((i*4+k,j*4+k,j*4+b,i*4+b))
        o=geom('Teeth',v,faces,col,rotor,smooth=False)
        mod=o.modifiers.new('Tooth polish','BEVEL');mod.width=.0028;mod.segments=2
        r(rotor,0,.112 if R>.4 else .072,0,.052,col,N=64)
        for k in range(arms):rad(rotor,k*tau/arms,.413*R,0,.112*R,R*.722,.044,col,.008)
        r(rotor,.026,R*.84,R*.816,.009,gilt,edge=.0016,N=96)
        r(rotor,.032,.063,0,.048,steel,N=48)
        gem(rotor,0,0,.063,.66)
        return rotor
    r(case,-.27,2.031,0,.18,steel,edge=.071)
    r(case,-.085,2.134,1.829,.36,titanium,edge=.066)
    r(case,-.209,2.144,2.08,.041,gold,edge=.013)
    r(case,.106,2.103,1.818,.103,steel,edge=.029)
    r(case,.152,2.07,1.852,.045,white)
    r(case,-.145,1.94,0,.064,ink)
    # Fitted bracelet. Each row wraps away from the lens.
    for sg in (-1,1):
        for side in [-1,1]:
            o=box('Lug',(side*1.057,sg*1.813,-.139),(.342,1.109,.452),steel,case,.123,7)
            o.rotation_euler=(sg*-.18,0,sg*side*.18)
            box('Lug inlay',(side*1.057,sg*1.966,.057),(.16,.69,.026),gold,case,.012).rotation_euler=o.rotation_euler
        for i in range(9):
            link=ob('Bracelet',None,case);d=i*.475
            link.location=(0,sg*(2.183+3.65*sin(d/3.65)),-.169-3.65*(1-cos(d/3.65)))
            link.rotation_euler.x=-sg*d/3.65
            for x,w,shift,col in [(-.658,.463,0,steel),(.658,.463,0,steel),(0,.522,.202,titanium),(-.344,.13,.175,gold),(.344,.13,.175,gold)]:
                box('Link',(x,sg*shift,.013 if x==0 else 0),(w,.462,.327),col,link,.058 if w>.2 else .036,5)
    crown=ob('Crown',None,case);crown.location=(2.064,0,-.021);crown.rotation_euler.y=pi/2
    r(crown,.169,.221,0,.293,gold,edge=.039,N=96)
    r(crown,.32,.184,0,.047,titanium,edge=.009,N=96)
    r(crown,.355,.124,.098,.022,gold,N=72)
    for i in range(34):rad(crown,i*tau/34,.221,.176,.024,.022,.22,gilt,.005)
    for side in [-1,1]:
        box('Crown guard',(2.067,side*.347,-.041),(.357,.174,.297),steel,case,.072,5)
    r(engine,-.062,1.906,0,.091,titanium)
    for i in range(15):r(engine,-.008,1.829-i*.113,1.8-i*.113,.016,steel,edge=.003)
    wheels=[]
    for j,(x,y,R,Z,tz,arms,spd) in enumerate([
        (-.778,.34,.538,.06,54,6,1),(0,.416,.249,.061,25,5,-54/25),(.667,.285,.433,.061,43,6,54/43),
        (-.777,-.493,.302,.067,30,5,-1.8),(.694,-.383,.23,.068,23,5,-54/23),
        (.058,1.174,.481,.059,48,8,1.12),(-.41,-1.132,.217,.068,22,4,1.63),
        (.28,-1.28,.297,.066,30,4,-1.29),(1.337,-.451,.352,.059,35,7,.73),
        (-1.39,-.354,.316,.063,32,5,1.48),(.098,-.694,.342,.047,34,6,-.98)]):
        w=gear(engine,x,y,Z,R,tz,arms,gold if j%3 else brass,.037*j);wheels.append((w,spd))
    for j in range(12):
        a=j*tau/12;r(engine,.062,.103,0,.156,steel,1.702*sin(a),1.702*cos(a),N=48)
        screw(engine,1.702*sin(a),1.702*cos(a),.151)
    # Miniature open heart with a coiled hairspring and two jewel pivots.
    Y=-.827
    balance=ob('Balance',None,engine);balance.location=(0,Y,.159)
    r(balance,0,.46,.398,.05,gold)
    r(balance,.024,.45,.438,.009,gilt,edge=.002)
    for i in range(3):rad(balance,i*tau/3,.219,0,.052,.391,.051,gilt,.008)
    for i in range(12):screw(balance,.426*cos(tau*i/12),.426*sin(tau*i/12),.029,.019)
    spiral=[]
    for j in range(641):
        a=j*tau/80;D=.059+j*.000477
        spiral.append((D*sin(a),D*cos(a),.048,.007))
    tube('Blued hairspring',[spiral],blue,balance,1)
    r(engine,.217,.103,0,.101,steel,0,Y,N=72)
    gem(engine,0,Y,.274)
    for side in [-1,1]:
        rad(engine,side*pi*.5,.293,.24,.049,.416,.038,gold,.006,0,Y)
        screw(engine,side*.468,Y,.266,.036)
    # Construct the off-centre aperture directly, without a render-time boolean.
    rows=[]
    for Z,D,B in [(.18,.529,Y),(.18,1.754,0),(.292,1.754,0),(.292,.529,Y),(.18,.529,Y)]:
        rows.append([(D*cos(j*tau/256),B+D*sin(j*tau/256),Z) for j in range(256)])
    o=grid('Open heart dial',rows,enamel,face,closed=True)
    o.data.polygons.foreach_set('use_smooth',np.zeros(len(o.data.polygons),dtype=bool))
    # Engine-turned arcs around the aperture, clipped to the face.
    tracks=[]
    for i in range(156):
        line=[]
        for j in range(101):
            D=.21+j*.01384;A=tau*i/156+D*.333
            x,y=D*sin(A),D*cos(A)
            if x*x+(y-Y)**2 < .566**2:
                if len(line)>1:tracks.append(line)
                line=[]
            else:line.append((x,y,.292,.0028))
        if len(line)>1:tracks.append(line)
    tube('Sunray cut',tracks,mat('Brushed facets','164269',.233,metal=.76),face,0)
    r(face,.294,.567,.519,.05,gold,0,Y)
    r(face,.302,.597,.584,.014,gilt,0,Y,.002)
    for i in range(48):
        a=i*tau/48
        rad(face,a,.633,.302,.011,.068 if i%4==0 else .029,.009,printmat,.001,0,Y)
    r(face,.304,1.49,1.478,.015,gold,edge=.003)
    r(face,.313,1.751,1.606,.042,titanium)
    r(face,.335,1.637,1.63,.014,gold,edge=.002)
    for i in range(60):
        a=i*tau/60
        rad(face,a,1.68,.345,.028 if i%5==0 else .014,.093 if i%5==0 else .07,.019,printmat,.002)
        if i%5==0:
            for off in ([-.045,.045] if i==0 else [0]):
                rad(face,a+off,1.468,.354,.095 if i else .082,.279,.077,gold,.017)
                rad(face,a+off,1.469,.395,.045 if i else .034,.194,.014,pearl,.004)
    box('Insignia',(0,.765,.307),(1.151,.207,.019),gold,face,.008)['stamp']=4
    box('Nameplate',(0,.765,.322),(1.123,.184,.012),enamel,face,.005)['stamp']=5
    label('UncleSnail',(0,.77,.332),.177,printmat,face,0,False)['stamp']=6
    label('N O C T U R N E',(0,.591,.306),.071,pearl,face,0,False)
    for i in range(3):
        rad(face,(i-1)*.539,.11,.313,.033,.159,.017,gold,.004,0,.925)
    for z,R,ri,d,m in [(.289,1.973,1.742,.24,steel),(.404,1.924,1.74,.044,gold),(.427,1.868,1.751,.021,ink)]:
        r(scale,z,R,ri,d,m)
    for i in range(60):
        a=i*tau/60
        if i%5==0:label('%02d'%(i or 60),(1.809*sin(a),1.809*cos(a),.443),.085,printmat,scale,-a,False)
        else:rad(scale,a,1.811,.445,.012,.049,.006,gilt,.001)
    for z,R,ri,d,m,edge in [(.284,2.116,1.969,.209,titanium,.039),(.381,2.111,1.944,.057,gold,.014),(.44,2.069,1.925,.081,steel,.023),(.479,2.041,1.935,.028,white,.01),(.489,2.025,1.946,.024,gold,.008)]:
        r(bezel,z,R,ri,d,m,edge=edge)
    for i in range(108):rad(bezel,tau*i/108,2.109,.274,.06,.04,.119,steel,.009)
    r(hands,.357,.124,0,.114,gold,N=80)
    for ang,z,L,w in [(-tau*(10+10/60)/12,.428,1.045,.148),(-tau*10/60,.49,1.438,.107)]:
        a=ob('Applied hand',None,hands);a.rotation_euler.z=ang
        rad(a,0,L*.415,z,w,L*1.084,.046,gilt,.016)
        rad(a,0,L*.532,z+.026,w*.53,L*.718,.017,pearl,.006)
    sweep=ob('Centre seconds',None,hands)
    rad(sweep,0,.617,.542,.021,2.046,.021,vermilion,.005)
    r(sweep,.545,.081,.052,.026,vermilion,0,-.389,.004,64)
    r(hands,.55,.102,0,.053,gold,N=80);r(hands,.584,.064,0,.017,blue,N=64)
    screw(hands,0,0,.603,.034)
    box('Backdrop',(0,0,-5.51),(520,520,.25),bg,None,0)
    def panel(p,c,w,h,power):
        o=light('Strip',p,c,power,w);o.data.shape='RECTANGLE';o.data.size_y=h;return o
    key=panel((-4,-3,6),'FFF1DE',2,7,610)
    panel((3.4,5,3.4),'FFD6A6',1.48,6,630)
    panel((-3,6,1.2),'9FC8FF',1.8,8,680)
    panel((5,-1,1.7),'ADC9FA',.85,5,340)
    panel((0,-1,8),'CADBFF',3.62,1.67,220)
    fill=panel((1,3,6),'FDF3E5',.38,7,240)
    def draw(t):
        for g,spd in wheels:g.rotation_euler.z=spd*t*.71
        balance.rotation_euler.z=1.04*sin(tau*1.5*t)
        sweep.rotation_euler.z=-tau*(16+t)/60
        for j,g in enumerate(group):
            u=sm(2.57-.084*j,3.88-.058*j,t)*(1-sm(4.65+.178*j,5.7+.18*j,t))
            g.location.z=[0,.67,1.28,1.74,2.23,2.77][j]*u
            g.rotation_euler.z=[0,-.24,.11,-.31,.18,-.31][j]*u
        for o,x,y,z in [(key,-4.2+2*sin(t*.85),-3.7,5.4),(fill,3.5*cos(t*.76),2.2+1.24*sin(t*1.7),5.3)]:
            o.location=(x,y,z);o.rotation_euler=(V((0,0,.33))-o.location).to_track_quat('-Z','Y').to_euler()
        if t<2.25:
            u=t/2.25
            tar=(.12-.18*u,Y+.09*u,.247)
            a=-.59+.85*u;el=.91+.34*u;dist=3.91+2.1*u
            lens=88;roll=-.15+.29*u;depth=1.48
        elif t<6.75:
            u=(t-2.25)/4.5
            q=sm(2.26,3.72,t)*(1-sm(5.42,6.6,t))
            tar=(0,0,.32+1.31*q+.45*sm(5.29,5.87,t)*(1-sm(5.87,6.62,t)))
            a=-1.104+1.83*u;el=.47-.18*q+.131*u;dist=10.9+5.49*q+1.3*sin(pi*u)
            lens=64;roll=-.16-.076*sin(pi*u);depth=5
        else:
            u=(t-6.75)/3.25
            ease=1-(1-u)**2
            tar=(.107*(1-ease),.2*(1-ease),.379)
            a=.515-.733*ease;el=.752+.488*ease;dist=8.74+6.82*ease
            lens=66;roll=.11+.17*ease;depth=4.5
        center=V(tar)
        orient(cam,center+dist*V((cos(el)*sin(a),-cos(el)*cos(a),sin(el))),tar,lens,roll,depth)
    return draw
