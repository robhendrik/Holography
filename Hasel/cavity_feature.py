"""Conceptual feature illustration: radiation pressure and tensile confinement.
Install: python -m pip install pyvista numpy
Run: python cavity_feature.py [--preview]
Not a finite-element stress calculation. Colors and mirror bowing are illustrative.
"""
import argparse
from pathlib import Path
import numpy as np
import pyvista as pv

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--preview', action='store_true')
parser.add_argument('--output', type=Path, default=Path(__file__).with_name('cavity_feature.png'))
args = parser.parse_args()

L, R = 4.8, 1.25
BOW = 0.045  # Set to zero for perfectly flat mirrors.
p = pv.Plotter(off_screen=not args.preview, window_size=(2400, 1350))
p.set_background('#080d18', top='#19283c')

def tube(points, radius, color, opacity=1., emissive=False):
    mesh = pv.Spline(np.asarray(points), max(40, len(points))).tube(radius=radius, n_sides=24)
    p.add_mesh(mesh, color=color, opacity=opacity, lighting=not emissive,
               smooth_shading=True, specular=0.65 if not emissive else 0.)

def cylinder(center, radius, height, color, **kwargs):
    p.add_mesh(pv.Cylinder(center=center, direction=(1,0,0), radius=radius,
                           height=height, resolution=128), color=color,
               smooth_shading=True, **kwargs)

# Mirror backs and reflective faces, with a small illustrative outward bow.
for sign in (-1, 1):
    x = sign*L/2
    cylinder((x+sign*.10,0,0), R, .20, '#526578', metallic=.75, roughness=.27)
    rr, tt = np.meshgrid(np.linspace(0,R*.91,45), np.linspace(0,2*np.pi,145))
    xx = x+sign*BOW*(1-(rr/(R*.91))**2)
    face = pv.StructuredGrid(xx,rr*np.cos(tt),rr*np.sin(tt))
    p.add_mesh(face.extract_surface(), color='#b6d6ef', metallic=.8,
               roughness=.16, smooth_shading=True)
    theta=np.linspace(0,2*np.pi,220)
    tube(np.c_[np.full_like(theta,x),R*np.cos(theta),R*np.sin(theta)],.045,'#9bafc2')

# Optical field: translucent envelopes and stylized luminous standing-wave traces.
# These are visual motifs, not literal photon paths or a Maxwell solution.
cylinder((0,0,0), .57,L-.06,'#218dff',opacity=.035,lighting=False)
cylinder((0,0,0), .30,L-.06,'#55bfff',opacity=.09,lighting=False)
x=np.linspace(-L/2,L/2,1200)
for j,angle in enumerate(np.linspace(0,2*np.pi,6,endpoint=False)):
    r=.12+.22*np.sin(2*np.pi*7*(x+L/2)/L)**2
    pts=np.c_[x,r*np.cos(angle),r*np.sin(angle)]
    tube(pts,.075,'#187cff',.055,True)
    tube(pts,.035,'#39aaff',.20,True)
    tube(pts,.012,'#b7edff',.92,True)

# Four load-bearing rods. Uniform warm color denotes tensile loading, not a
# stress gradient: this is a stationary cavity in an inertial rest frame.
for angle in np.deg2rad([45,135,225,315]):
    y,z=1.10*np.cos(angle),1.10*np.sin(angle)
    pts=np.array([[-L/2-.16,y,z],[L/2+.16,y,z]])
    # Layered translucent halos approximate a soft stress glow.
    for radius, opacity in [(0.19,.018),(0.155,.028),(0.12,.045),(0.09,.075),(0.065,.13)]:
        tube(pts,radius,'#ff5424',opacity,True)
    tube(pts,.043,'#ff9b42',1.,True)
    for sign in (-1,1):
        cylinder((sign*(L/2+.14),y,z),.115,.22,'#ba7442',metallic=.65,roughness=.28)
        cylinder((sign*(L/2+.28),y,z),.085,.10,'#f1ae68',metallic=.55,roughness=.25)

# Studio lighting and a three-quarter view; no text in the image.
for pos,col,intensity in [((2,-5,6),'#b6dfff',1.0),((-5,3,2),'#ffb87b',.65),((0,5,-4),'#608eff',.55)]:
    light=pv.Light(position=pos,focal_point=(0,0,0),color=col,intensity=intensity)
    p.add_light(light)
p.camera_position=[(7.7,-10.8,5.2),(0,0,0),(0,0,1)]
p.camera.parallel_projection=True
p.camera.parallel_scale=2.65
p.enable_anti_aliasing('ssaa')
args.output.parent.mkdir(parents=True,exist_ok=True)
p.show(screenshot=str(args.output),auto_close=True)
print(f'Saved {args.output}')
