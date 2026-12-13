"""Firefly at dusk. A tiny snail gathers courage to greet the visitor."""
def scene(kind):
 random.seed(62)
 R=random.uniform
 s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.025,.067,.125,1)
 s.view_settings.exposure=.05
 skin=mat('Cream velvet','FFE4A8',.51,.18,115,'FFF3D6',4,sss=.09)
 spots=mat('Freckles','BC703B',.58);cheek=mat('Blush','FE8878',.52)
 eyes=mat('Iris','351A13',.26,coat=.3);ink=mat('Soot','140F1C',.22,coat=.32)
 smile=mat('Smile','4C2021',.45)
 white=mat('Glint','FFFBD8',.2,emit=.9)
 clay=mat('Amber shell','A8330B',.33,.19,125,'F07918',4,coat=.23)
 band=mat('Shell swirl','81250E',.4,.09,63,'AD4010',7);rim=mat('Ochre','FF9A32',.48,.15,110)
 body=ob('Snail',None);body.location=(-.28,0,0)
 shell=ob('Spiral',None,body);shell.location=(-.65,.09,.878)
 ball('Shell',(0,0,0),(.945,.768,.94),clay,shell,80)
 for k,col,size in [(0,band,.046),(.073,rim,.023)]:
  path=[]
  for i in range(220):
   u=i/219;r=.011+.956*u;a=-.84+tau*1.61*(1-u)+k
   x=.939*r*cos(a);z=.932*r*sin(a)
   path.append((x,-.77*sqrt(1-r*r)+.005,z,size*(.5+.5*sm(0,.3,u))))
  tube('Growth rings',[path],col,shell,3)
 for i in range(36):
  a=i*.048+.7
  ball('Pearl inlay',(.831*cos(a),-.351,.822*sin(a)),(.035,.023,.042) if i%3==0 else .018,rim,shell)
 ball('Foot',(-.24,-.077,.208),(1.72,.59,.304),skin,body,64)
 ball('Tail',(-1.36,.02,.174),(.79,.42,.217),skin,body,40)
 head=ob('Look',None,body);head.location=(.608,-.37,.963)
 ball('Neck',(.554,-.234,.608),(.524,.49,.676),skin,body,48)
 ball('Face',(0,0,0),(.712,.618,.662),skin,head,64)
 for d in [-1,1]:
  ball('Peach',(.451*d,-.47,-.061),(.144,.039,.078),cheek,head,36).rotation_euler.z=.68*d
  for x,z in [(.343,.087),(.449,.093),(.389,.163)]:
   ball('Freckle',(d*x,-.62*sqrt(1-(x/.712)**2-(z/.662)**2),z),.022,spots,head,14)
 tube('Smile',[[(.22*u,-.62*sqrt(1-(.22*u/.712)**2-((-.137+.115*u*u)/.662)**2),-.137+.115*u*u,.027) for u in np.linspace(-1,1,40)]],smile,head,4)
 for d in [-1,1]:ball('Dimple',(d*.22,-.589,-.022),.027,smile,head)
 ball('Nose',(0,-.611,.111),(.071,.064,.058),skin,head,32)
 stalks=[]
 for d in [-1,1]:
  a=ob('Feelers',None,head);a.location=(d*.282,0,.432)
  tube('Stalk',[[(0,0,0,.119),(.001,-.021,.17,.093),(.028*d,-.041,.39,.081),(.068*d,-.06,.608,.092)]],skin,a,5)
  e=ob('Eyestalk',None,a);e.location=(d*.077,-.066,.67)
  ball('Eyeball',(0,0,0),(.249,.235,.257),skin,e,48)
  b=ob('Eyes',None,e)
  ball('Iris',(0,-.191,0),(.149,.066,.167),eyes,b,36)
  ball('Pupil',(0,-.223,0),(.12,.054,.136),ink,b,40)
  ball('Window',(-.046,-.272,.061),.037,white,b,18)
  ball('Light',(.059,-.272,-.026),.018,white,b,14)
  stalks.append((d,a,b))
 dirt=mat('Moss bed','0D3827',.88,.65,80,'5B7927',3)
 box('Forest floor',(0,1,-.17),(38,40,.32),dirt,None,.05)
 tree=mat('Night wood','0B2429',.9,.42,102,'183A49',4)
 foliage=[mat('Fern hue',col,.68,.14,73) for col in ['424F1E','527C23','175B43','8DAD23','226956','0F3433']]
 night=mat('Sky','1B484B',.8,emit=.26)
 box('Distant air',(0,26,6),(120,1,32),night)
 for i in range(39):
  x=R(-19,19);y=R(6,24)
  q=ball('Trees',(x,y,5),(R(.3,1.6),.6,12),tree,None,16);q.rotation_euler.y=R(-.36,.36)
 for i in range(145):
  x=R(-16,16);y=R(3.8,22)
  ball('Slope',(x,y,.01),(R(1,2.6),R(1,2),R(.1,1.57)),random.choice(foliage),None,16)
 def fern(i,x,y,z,size):
  a=R(-pi,pi);h=size*R(.61,1.32)
  lean=R(.16,1);w=R(.09,.26)
  forw=V((sin(a),cos(a),0));side=V((cos(a),-sin(a),0))
  rows=[]
  for u in np.linspace(0,1,9):
   mid=V((x,y,z+h*(1.3*u-.49*u*u)))+forw*lean*h*u**1.5
   rows.append([mid+side*(d*h*w*sin(pi*u)**.81)+V((0,0,.05*abs(d)*h*sin(pi*u))) for d in [-1,0,1]])
  grid('Blade',rows,random.choice(foliage))
 for i in range(1350):
  x=R(-5.3,5.3);y=R(-3.4,4.7)
  h=R(.12,.83) if abs(x)>2.21 or y>1.14 or y< -2.2 else R(.044,.174)
  if abs(x)>.3 and y< -2.19:h*=.83 if abs(x)<1.82 else 1.31
  fern(i,x,y,-.02,h)
 petal=mat('Chamomile','FFF6D8',.55);pollen=mat('Pollen','FF9D12',.6,.44,12)
 for x,y,sz in [(-2.27,.3,.97),(-2.84,.92,1.49),(2.69,.38,1.35),(2.12,-.24,.54),(1.74,-.38,.4),(-1.88,-1.1,.31),(-2.65,-1.34,.5),(3.29,.44,1.05),(3.4,2.64,1.75),(-3.76,1.4,2.08),(3.39,-1.64,.76)]:
  a=R(-.085,.085)
  tube('Stem',[[(x+a*u*u,y,sz*u,.019) for u in np.linspace(0,1,9)]],foliage[1])
  g=ob('Daisy',None);g.location=(x+a,y,sz);g.rotation_euler=(R(.47,1.08),R(-.55,.55),R(-.47,.47));g.scale=(min(1,sz+.12),)*3
  ball('Pollen',(0,0,.037),(.118,.118,.074),pollen,g)
  for j in range(12):
   u=tau*j/12
   v=ball('Bloom',(.211*cos(u),.211*sin(u),0),(.181,.061,.036),petal,g,18)
   v.rotation_euler=(0,R(-.16,.16),u)
 gold=mat('Firefly','FFBE22',.29,emit=6);spark=mat('Tiny firelight','FFD955',.34,emit=5.1)
 azure=mat('Blue pollen','6DDDD4',.42,emit=1.4)
 motes=[]
 for j in range(320):
  x=R(-13,13);y=R(2.9,15.3);z=R(.04,6.33)
  dot=ball('Pollen glow',(x,y,z),R(.008,.042),spark if j%3 else azure,None,12)
  motes.append((dot,x,y,z,R(0,tau)))
 bug=ob('Lantern',None)
 ball('Glow',(.024,0,0),(.109,.099,.11),gold,bug,36)
 ball('Thorax',(-.057,0,.041),(.081,.087,.068),smile,bug,24)
 wings=[]
 for d in [-1,1]:
  w=ob('Wings',None,bug);w.location=(-.012,0,.071)
  ball('Wing',(.029,.082*d,.069),(.054,.05,.126),white,w,22).rotation_euler.x=-d*.74
  wings.append((d,w))
 data=bpy.data.lights.new('Honey','POINT');data.energy=12;data.color=rgb('FFBA40');data.shadow_soft_size=.32
 src=ob('Glow',data,bug)
 k=light('Sunset',(-2,-3.6,5.9),'FFE1BB',287,3.7)
 light('Halo',(2.3,3.4,4.26),'FFD06A',960,3)
 light('Twilight',(-4,3,4.2),'72B6FF',990,3.4)
 light('Fill',(3.82,-3,2.92),'89C2FF',145,2.3)
 def frame(t):
  jump=exp(-((t-4.51)/.18)**2);tuck=exp(-((t-4.1)/.24)**2)
  relax=sm(4.52,5.78,t);leave=sm(6.55,9.65,t)
  q=sm(.2,3.65,t)
  pos=V((2.137-1.307*q+.11*sin(3*t)+1.29*leave+.641*relax,-1.44+.1*sin(t*2),1.47+.51*sin(t*1.25)*(1-q)+.14*sin(4*t)*(1-sm(3.7,4.2,t))-.24*q+.68*relax+.29*sin(t*3)*relax+.36*leave))
  bug.location=pos;bug.rotation_euler.y=.23*sin(3.6*t);data.energy=20+10*cos(6.28*t)**2
  for d,w in wings:w.rotation_euler.x=d*.72*sin(6.35*tau*t+.1)
  for o,x,y,z,a in motes:
   o.location=(x+.3*sin(t*.71+a),y,z+.34*sin(a+t*.61))
  for d,a,b in stalks:
   a.rotation_euler=(.19*q-.19*relax+.035*sin(t*4+d)-.32*jump,d*(.165+.035*sin(t*3.3+d)+.29*jump)+.079*sin(t*1.3),0)
   close=max(exp(-((t-u)/.081)**2) for u in [1.41,4.19,4.53,7.09])
   b.scale.z=1-.941*close
   b.rotation_euler=(.12+.34*q-.57*relax+.045*sin(t*3),0,.25+.12*leave-.25*q-.10*d+.123*relax)
  body.location.x=-.29+.064*sin(1.88*t)
  head.location=(.595+.183*q-.244*jump,-.365-.128*q,.958+.039*sin(2.96*t)-.122*tuck+.108*jump+.061*relax)
  head.rotation_euler=(.047+.147*q-.25*relax,-.122+.179*sin(1.91*t)+.15*jump,.526-.226*q+.113*leave)
  shell.rotation_euler=(.036,.046*sin(2*t)-.083*jump,.051)
  if t<3.5:
   u=t/3.5;orient(cam,(-1.45+1.6*u,-9.92+.52*u,2.12-.32*u),(.079,-.46,1.108),51+7*sm(0,1,u),-.022, .52)
  elif t<6.5:
   u=(t-3.5)/3;orient(cam,(2.24-.76*u,-7.36,1.858+.27*u),(.52,-.675,1.321+.193*relax),58+2.6*sin(u*pi),.018,.65)
  else:
   u=(t-6.5)/3.5;orient(cam,(1.4+u*1.16,-8.07-u*1.57,2.37-.67*u),(.2,-.455,1.164),55-6*sm(0,1,u),.022,.51)
 return frame
