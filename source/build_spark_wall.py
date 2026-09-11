"""Twin Spark wall shelves. All structure PETG, ordinary metal fasteners.
Millimetres. Digital prototype: no certified load or cooling rating.

Regeneration writes STLs into ../print/ and the geometry report plus
reference GLB into ../docs/. Slice reports, previews, the drilling
template and SHA256SUMS are not produced here and go stale on any
geometry change.
"""
from pathlib import Path
import math,json
import numpy as np
import trimesh
import manifold3d as md
ROOT=Path(__file__).resolve().parent.parent
PRINT=ROOT/'print'; DOCS=ROOT/'docs'
PRINT.mkdir(parents=True,exist_ok=True); DOCS.mkdir(exist_ok=True)
M=md.Manifold; C=md.CrossSection; N=96
W=190.;D=320.;SHIFT_Y=60.4;RISE=14.;DECK_TOP=69.;CASE_Y=298.4
PAIR_CENTRES=[-110.,110.]
def box(x,y,z,at=(0,0,0)):return M.cube((x,y,z),True).translate(at)
def cyl(r,h,at=(0,0,0),n=N):return M.cylinder(h,r,r,n).translate(at)
def ext(s,h,z=0):return M.extrude(s,h).translate((0,0,z))
def rr(w,h,r=4):return C.square((w-2*r,h-2*r),True).offset(r,circular_segments=48)
def un(ps):return M.batch_boolean(ps,md.OpType.Add)
def tm(p):
    t=p.to_mesh();return trimesh.Trimesh(np.array(t.vert_properties)[:,:3],np.array(t.tri_verts),process=True)
def on_bed(p):return p.translate((0,0,-tm(p).bounds[0,2]))
def axis_cyl(r,h,at,axis='z',n=N):
    p=M.cylinder(h,r,r,n,True)
    if axis=='x':p=p.rotate((0,90,0))
    if axis=='y':p=p.rotate((90,0,0))
    return p.translate(at)
def mounts(c=0):return [(sx*52.5,c+sy*52.5) for sx in [-1,1] for sy in [-1,1]]
def bore(c=0):return C.circle(58.5,N).translate((0,c))

# Base coordinates before the 60.4 mm wall offset. Two deep load-bearing beams.
base=un([ext(rr(20,D,4),20).translate((x,D/2,0)) for x in [-62,62]])
base=base+ext(rr(W,50,6),6).translate((0,25,0))
for y in [176,300]:base=base+box(W,18,6,(0,y,3))
leg_centres=[(x,y) for x in [-62,62] for y in [176,300]]
for x,y in leg_centres:
    base=base+cyl(4,8,(x,y,20),64)
    base=base-axis_cyl(1.7,26,(x,y,24.5),'x',48)
for x in [-75,75]:
    clamp=box(16,16,40,(x,26,26))
    clamp=clamp-box(18,4.6,30,(x,26,35))
    clamp=clamp-axis_cyl(2.25,22,(x,26,33),'y',48)
    base=base+clamp
# Four vertical M5 connections. Broad bracket shoulders, not bolts, bear weight.
base_bolts=[(x,y) for x in [-62,62] for y in [40,120]]
for x,y in base_bolts:base=base-cyl(2.75,24,(x,y,-2),48)

# Factory-foot deck; wider solid margins accept removable retention features.
deck=ext(rr(220,156,6),6,63).translate((0,238,0))
for x in range(-64,65,16):
    for dy in range(-56,57,16):
        deck=deck-ext(rr(10,10,2),8,62).translate((x,238+dy,0))
cradle=deck
for x,y in leg_centres:
    leg=box(16,16,43,(x,y,41.5))
    leg=leg-cyl(4.3,9.2,(x,y,19.9),64)
    leg=leg-axis_cyl(1.7,22,(x,y,24.5),'x',48)
    cradle=cradle+leg
for x in [-101,101]:cradle=cradle-cyl(2.25,10,(x,222,61),48)

# Fan/cassette and guard interfaces retain the confirmed 105 mm square pattern.
panel=ext(rr(166,154,3),4).translate((0,77,0))
panel=panel-ext(bore(74),6,-1)
for x,y in mounts(74):panel=panel-cyl(2.25,6,(x,y,-1),48)
for x in [-75,75]:panel=panel-cyl(2.25,6,(x,13,-1),48)
outer=M.extrude(C.circle(61.3,N),35,scale_top=(76.8/61.3,49.8/61.3))
inner=M.extrude(C.circle(58.5,N),35.2,scale_top=(74/58.5,47/58.5)).translate((0,0,-.1))
cassette=panel+(outer-inner).translate((0,74,4))
gcs=rr(132,132,6)-bore();bars=C()
for x in range(-54,55,9):bars=bars+C.square((2,132),True).translate((x,0))
bars=bars+C.square((132,2),True)
guard=ext(gcs+(bars ^ C.circle(59.1,N)),2.4)
for x,y in mounts():
    guard=guard+cyl(5.7,6.2,(x,y,2.2),64)
    guard=guard-cyl(2.25,11,(x,y,-1),48)

# Bracket profile in (wall depth Y, vertical Z). Print this side profile on bed.
# The outward wall flange leaves all three wall screws accessible to a driver.
profile=C([[(0,-220),(0,0),(320,0),(320,-12),(20,-220)][::-1]])
window=C([[(22,-181),(22,-18),(276,-18)][::-1]]).offset(-6).offset(6,circular_segments=48)
profile=profile-window
web=ext(profile,16).rotate((0,90,0)).rotate((90,0,0))
# Map original profile(u,v) to world (x,y,z)=(extrusion,u,v).
# The two rotations above yield (extrusion,profile_u,profile_v).
flange=box(44,16,240,(22,8,-100))
bracket=web+flange
wall_holes=[(24,z) for z in [-25,-115,-205]]
for x,z in wall_holes:bracket=bracket-axis_cyl(2.75,20,(x,8,z),'y',48)
for y in [40+SHIFT_Y,120+SHIFT_Y]:
    bracket=bracket-cyl(2.75,32,(8,y,-25),48)
right=bracket.translate((54,0,0))
left=right.mirror((1,0,0))

# Removable top capture: 2 mm above solid top, 1.5 mm lateral/end play.
# Four local lips descend only 3 mm below the nominal solid upper edge.
retainer=box(214,12,12,(0,238,127.5))
for x in [-69.5,69.5]:
    retainer=retainer+box(20,159,12,(x,238,127.5))
for sx in [-1,1]:
    for sy in [-1,1]:
        retainer=retainer+box(20,3,5,(sx*69.5,238+sy*78,119))
        retainer=retainer+box(3,20,5,(sx*78,238+sy*69.5,119))
for x in [-101,101]:
    retainer=retainer+box(12,12,58.5,(x,238,98.25))
    retainer=retainer+box(14,32,6,(x,230,72))
    ramp=ext(C([[(214,75),(232,93),(232,75)][::-1]]),14).rotate((0,90,0)).rotate((90,0,0)).translate((x-7,0,0))
    retainer=retainer+ramp
    retainer=retainer-cyl(2.25,10,(x,222,67),48)
    retainer=retainer-cyl(5.1,65,(x,222,75),48)

coupon=ext(rr(132,132,6)-bore(),2)
for x,y in mounts():coupon=coupon-cyl(2.25,4,(x,y,-1),48)
fit_male=box(26,26,3,(0,0,1.5))+cyl(4,8,(0,0,3),64)
fit_male=fit_male-axis_cyl(1.7,20,(0,0,7.5),'x',48)
fit_female=box(26,26,3,(0,0,1.5))+box(16,16,9,(0,0,7.5))
fit_female=fit_female-cyl(4.3,9.1,(0,0,3),64)
fit_female=fit_female-axis_cyl(1.7,22,(0,0,7.5),'x',48)
corner_coupon=box(30,30,3,(15,15,1.5))+box(3,30,3,(28.5,15,4.5))+box(30,3,3,(15,28.5,4.5))

def wall(p):return p.translate((0,SHIFT_Y,0))
def cassette_position(p):return p.rotate((90,0,0)).rotate((0,0,180)).translate((0,24+SHIFT_Y,20))
def guard_position(p):return p.rotate((90,0,0)).rotate((0,0,180)).translate((0,60,94))
PRINT={
 '00_fan_fit_coupon':coupon,'00_fit_male':fit_male,'00_fit_female':fit_female,'00_upper_corner_coupon':corner_coupon,
 '01_left_wall_bracket_print_two':on_bed(left.rotate((0,90,0))),
 '02_right_wall_bracket_print_two':on_bed(right.rotate((0,-90,0))),
 '03_base_print_two':base,
 '04_cradle_print_two':on_bed(cradle.translate((0,-238,0)).rotate((180,0,0))),
 '05_guided_fan_cassette_print_two':cassette,
 '06_inlet_guard_print_two':guard,
 '07_top_retainer_print_two':on_bed(retainer.translate((0,-238,0)).rotate((180,0,0))),
}
STATS={}
for name,p in PRINT.items():
    m=tm(p)
    assert p.status()==md.Error.NoError,(name,p.status())
    assert m.is_watertight and m.is_winding_consistent and m.volume>0,name
    assert len(m.split(only_watertight=False))==1,name
    assert abs(m.bounds[0,2])<1e-4,name
    assert min(m.extents[:2])<=320 and max(m.extents[:2])<=340 and m.extents[2]<=340,(name,m.extents)
    m.export(PRINT/(name+'.stl'))
    STATS[name]={'dimensions_mm':m.extents.tolist(),'bounds_mm':m.bounds.tolist(),'closed_single_solid':True,'cad_volume_cm3':m.volume/1000,'faces':len(m.faces)}
ASSEMBLY=[('bracket_left',left),('bracket_right',right),('base',wall(base)),('cradle',wall(cradle)),('cassette',cassette_position(cassette)),('guard',guard_position(guard)),('retainer',wall(retainer))]
checks=[]
for i,(a,p) in enumerate(ASSEMBLY):
    for b,q in ASSEMBLY[i+1:]:
        v=(p^q).volume();checks.append({'pair':[a,b],'intersection_mm3':v});assert v<.001,(a,b,v)
device=box(150,150,50.5,(0,CASE_Y,94.25))
fan=box(120,16,120,(0,16+SHIFT_Y,94))
for name,p in ASSEMBLY:
    for tag,env in [('Spark_envelope',device),('fan_envelope',fan)]:
        v=(p^env).volume();checks.append({'pair':[name,tag],'intersection_mm3':v});assert v<.001,(name,tag,v)
# Corner lips occupy the upper 3 mm at the outer ends of the front face.
# Verify the full lower zone and full-height central zone remain empty.
front_air=box(150,100,47.5,(0,173.4,92.75))
for name,p in ASSEMBLY:
    v=(p^front_air).volume();assert v<.001,('front_air_zone',name,v)
    v=(p^box(118,100,50.5,(0,173.4,94.25))).volume();assert v<.001,('central_front_air',name,v)
STATS['assembly']={'pair_width_mm':440,'projection_mm':380.4,'height_mm':394,'case_gap_mm':70,
 'fan_guard_to_wall_mm':60,'guide_to_case_mm':100,'case_rear_from_wall_mm':373.4,
 'rear_clearance_mm':400,'room_clearance_boundary_from_wall_mm':773.4,
 'wall_hole_centres_per_module_x_z_mm':[[x,z] for x in [-78,78] for z in [-25,-115,-205]],
 'wall_hole_diameter_mm':5.5,'wall_contact_flange_thickness_mm':16,'intersection_checks':checks,
 'retention_fit_note':'Upper-corner lips descend 3 mm below nominal top and locally enter front/side/rear clearance volumes. Confirm actual solid rim contact; central front 118 mm and lower 47.5 mm stay clear in CAD.',
 'physical_validation':'Unprinted. No physical fit, proof load, creep or thermal measurements; no certified structural rating.'}
(DOCS/'geometry_validation.json').write_text(json.dumps(STATS,indent=2))
scene=trimesh.Scene();VIEWS=[]
for i,dx in enumerate(PAIR_CENTRES):
    for name,p in ASSEMBLY:
        m=tm(p.translate((dx,0,0)));scene.add_geometry(m,node_name=f'{name}_{i}',geom_name=f'{name}_{i}');VIEWS.append((f'{name}_{i}',m))
    case=ext(rr(150,150,9),50.5,69).translate((dx,CASE_Y,0))
    fm=(ext(rr(120,120,5),15)-cyl(56,17,(0,0,-1)))+cyl(18,15)
    fm=fm.rotate((90,0,0)).translate((dx,23.5+SHIFT_Y,94))
    for label,p in [('Spark_reference',case),('fan_reference',fm)]:
        m=tm(p);scene.add_geometry(m,node_name=f'{label}_{i}',geom_name=f'{label}_{i}');VIEWS.append((f'{label}_{i}',m))
scene.export(DOCS/'twin_spark_wall_assembly.glb')
print(json.dumps({n:s['dimensions_mm'] for n,s in STATS.items() if n!='assembly'},indent=2))
print('Closed solids, assembly fit, fan/case envelopes and front-air-zone checks PASS')
