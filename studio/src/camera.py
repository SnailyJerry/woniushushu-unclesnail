"""A fictional pocket camera. The mint edition changes one material only."""
def scene(kind):
 body_color = '#F55012' if kind=='camera' else '#27AAAA'
 coat=mat('Enamel',body_color[1:],.32,.28,125,coat=.18)
 silver=mat('Anodized','DDDAD3',.275,.11,202,metal=.72)
 edge=mat('Machined edge','F6F4EB',.19,metal=.88)
 dark=mat('Bakelite','191A1F',.34,.08,125)
 black=mat('Powder coat','28282B',.29,.04,100,metal=.44)
 slot=mat('Seal','0C0D12',.46)
 grey=mat('Ring','444549',.28,metal=.64)
 optic=mat('Indigo coating','141F35',.12,metal=.58,coat=.52)
 bblue=mat('Glass','1C3B47',.17,metal=.38,coat=.7)
 ivory=mat('Lettering','FFF4DA',.51)
 red=mat('Record','FF3615',.24,coat=.21)
 root=ob('US-01',None)
 def block(n,x,y,z,w,d,h,m,r=.01,par=root):
  return box(n,(x,y,z),(w,d,h),m,par,r,6)
 block('Body',0,0,0,3.85,1.06,2.29,dark,.205)
 block('Upper shell',0,0,.876,3.89,1.12,.59,silver,.161)
 block('Bottom rail',0,0,-.98,3.87,1.11,.405,silver,.13)
 block('Soft grip',0,0,-.096,3.906,1.14,1.505,coat,.132)
 block('Handgrip',-1.516,-.44,-.09,.735,.565,1.445,coat,.152)
 for i in range(7):
  block('Finger ribs',-1.753+.078*i,-.726,-.09,.020,.022,1.019,coat,.009)
 for x in [-1.75,1.75]:
  ring=dial('Strap eye',(x*1.118,-.016,.587),.129,.095,silver,root,.013,inner=.078)
  block('Lug',x*1.09,0,.587,.133,.125,.21,grey,.038)
 for x,z in [(-1.493,.136),(-.734,.126),(.751,.091)]:
  for r,h,c in [(.314,1.16,slot),(.306,1.192,edge),(.291,1.198+z,silver),(.258,1.199+z,edge),(.25,1.20+z,silver)]:
   dial('Control dial',(x,0,h),r,.053 if h<1.205 else .174,c,root,.009,False,72)
  for i in range(36):
   a=tau*i/36
   rib=block('Knurl',x+.289*cos(a),.289*sin(a),1.19+z,.016,.021,.126,silver,.005)
   rib.rotation_euler.z=a
  if x< -1:dial('Shutter',(x,0,1.307+z),.165,.09,red,root,.023,False,72)
  else:
   for i in range(12):
    a=tau*i/12
    block('Hash',x+.204*cos(a),.204*sin(a),1.29+z,.054,.012,.006,dark,.001).rotation_euler.z=a
   label('S', (x,0,1.293+z),.157,dark,root,0,False)
 block('Flash surround',-1.43,-.549,.913,.689,.121,.321,dark,.057)
 block('Flash diffuser',-1.43,-.613,.913,.618,.03,.257,ivory,.014)
 for i in range(19):block('Fresnel',-1.705+.03*i,-.632,.913,.014,.009,.219,silver,.002)
 block('Rangefinder',1.421,-.549,.906,.525,.152,.336,black,.067)
 block('Finder glass',1.421,-.629,.906,.406,.026,.239,bblue,.012)
 block('Finder centre',1.421,-.647,.906,.236,.011,.151,optic,.005)
 # The engraved name sits on the two enamel inlays, so it follows both axes.
 def mark(o,pigment):
  o['stamp']=pigment
  return o
 mark(block('Name rim',-.54,-.565,.929,.848,.025,.149,edge,.011),1)
 mark(block('Name plate',-.54,-.582,.929,.821,.012,.132,slot,.005),2)
 mark(label('UncleSnail',(-.54,-.591,.932),.115,ivory,root),3)
 label('01',(1.57,-.58,.145),.28,ivory,root)
 label('AUTO',(1.57,-.58,-.071),.078,ivory,root)
 for i in range(4):
  for j in range(3):dial('Mic',(1.47+.066*i,-.57,-.54+.065*j),.016,.009,slot,root,.002,True,12)
 for i,x in enumerate([-.896,-.721]):
  dial('LED',(x,-.572,.382),.057,.033,edge,root,.004)
  dial('LED',(x,-.596,.382),.047,.016,[red,slot][i],root,.003)
 # An optical stack on a common axis. Every module has its own travel.
 groups=[]
 for i in range(5):
  g=ob('Optic %d'%i,None,root);g.location=(.206,0,-.083);groups.append(g)
 def ring(i,y,r,h,m,inner=0,b=.008):
  return dial('Lens',(0,-y,0),r,h,m,groups[i],b,True,112,inner)
 ring(0,.606,1.035,.115,black);ring(0,.664,1.001,.074,edge);ring(0,.717,.97,.078,dark)
 ring(0,.764,.896,.035,grey);ring(0,.788,.846,.024,black);ring(0,.815,.584,.057,optic)
 for j in range(8):
  a=tau*j/8;dial('Screw',(.91*cos(a),-.762,.91*sin(a)),.028,.026,silver,groups[0],.004)
 ring(1,.881,.881,.216,black,.584);ring(1,.941,.885,.03,edge,.846)
 ring(1,.978,.856,.062,grey,.619);ring(1,.962,.611,.082,bblue)
 ring(2,1.112,.882,.266,dark,.642)
 for i in range(100):
  a=tau*i/100
  block('Focus rib',.88*sin(a),-1.116,.88*cos(a),.024,.207,.024,black,.007,groups[2]).rotation_euler.y=a
 ring(2,1.237,.881,.022,edge,.843);ring(2,1.246,.822,.031,slot,.638)
 ring(3,1.283,.674,.082,grey,.542);ring(3,1.337,.637,.04,black,.421)
 ball('Optical crown',(0,-1.313,0),(.531,.083,.531),optic,groups[3],64)
 ring(3,1.36,.491,.017,bblue,.431)
 ball('Aperture',(0,-1.385,0),(.291,.026,.291),slot,groups[3],48)
 ring(3,1.405,.237,.014,optic,.188)
 ball('Inner glass',(0,-1.402,0),(.181,.027,.181),bblue,groups[3],48)
 ring(4,1.368,.84,.22,black,.665)
 ring(4,1.471,.842,.028,grey,.61);ring(4,1.483,.82,.025,dark,.62)
 for r in [.868,.592,.566,.54,.514,.488,.462]:
  if r<.8:ring(4,1.482-.46*(.6-r),r,.028,slot,r-.028,.004)
 for j,(inner,outer,span,dep,color) in enumerate([(.643,.797,.73,1.502,edge),(.651,.789,.715,1.505,slot)]):
  arc=[[ (D*sin(a),-dep,D*cos(a)) for D in [inner,outer]] for a in np.linspace(-span,span,92)]
  mark(grid('Arc inlay',arc,color,groups[4]),[1,2][j])
 for phrase,start in [('UncleSnail',0),('3 5 m m     F 2 . 0',pi)]:
  for j,ch in enumerate(phrase):
   a=start+(j-(len(phrase)-1)*.5)*(.136 if start==0 else .086)
   if ch!=' ':
    letter=label(ch,(.719*sin(a),-1.511 if start==0 else -1.501,.719*cos(a)),.102 if start==0 else .086,ivory,groups[4],-a)
    if start==0:mark(letter,3)
 for side in (-1,1):
  ball('Index',(side*.739,-1.5,0),.023,red if side==1 else ivory,groups[4])
 # A seamless studio sweep.
 floor=mat('Warm paper','EADFC9',.68)
 rows=[]
 for j in range(30):
  a=max(0,j-1)*pi/56;y=-24 if not j else 2.5+3*sin(a)
  rows.append([(-45,y,-1.9+3*(1-cos(a))),(45,y,-1.9+3*(1-cos(a)))])
 rows.append([(-45,5.5,31),(45,5.5,31)])
 sweep=grid('Sweep',rows,floor)
 s.view_settings.exposure=-.44
 light('Key',(-4,-4,6),'FFF7EC',735,4);light('Rim',(3,3,5),'FFEACA',890,3.3)
 f=light('Strip',(5,-4,1),'E6F8FF',340,2);f.data.shape='RECTANGLE';f.data.size_y=5;f.data.size=.86
 light('Lens reflection',(-3,-5,1.8),'FDFBFF',160,1.22)
 def frame(t):
  burst=sm(2.53,4.3,t)*(1-sm(5.47,6.68,t))
  for i,g in enumerate(groups):g.location.y=-[0,.55,1.02,1.55,2.02][i]*burst
  groups[4].rotation_euler.y=-.64*burst
  groups[2].rotation_euler.y=t*.5+burst
  root.location.z=.038*sin(t*2.83)
  root.rotation_euler=(.04,0,0)
  if t<2.5:
   a=-.81+t*.235
   orient(cam,(4.7*sin(a),-4.7*cos(a)-.8,1.95-.645*t),(-.52+.305*t,-1.32,.384-.138*t),63-3.8*t,.151-.04*t,1.2)
  elif t<6.75:
   a=.28+1.08*sm(2.5,4.55,t)-.48*sm(4.7,6.75,t)
   target=(.05,-.33-1.13*burst,.07)
   orient(cam,(9.5*sin(a),target[1]-9.5*cos(a),2.65-.29*(t-2.5)),target,52-4*burst,-.07+.034*(t-2.5),5)
  else:
   u=(t-6.75)/3.25
   a=-.98+.79*(1-(1-u)**2)
   root.rotation_euler.y=.11*(1-sm(6.75,8.45,t))
   orient(cam,(-.15+9.6*sin(a),-.36-9.6*cos(a),2.43-.86*u),(0,-.34,.088),51+3*u,-.028*(1-u),4)
  sweep.rotation_euler.z=a
 return frame
