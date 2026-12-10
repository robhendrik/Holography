"""Featured image for Light That Warps Spacetime.
Install: python -m pip install pyvista vtk numpy
Run: python create_feature.py   (writes feature.png next to this script)
Optional: --show --labels --output cavity_feature.png
"""
import argparse
import numpy as np
import pyvista as pv
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

R = 1.0
CYAN = '#76D9F5'
AMBER = '#FFC36A'
BACKGROUND = '#09111E'

def unit(v):
    return np.asarray(v, dtype=float) / np.linalg.norm(v)

def tube(plotter, points, radius, color, opacity=1):
    mesh = pv.Spline(np.asarray(points), max(60, len(points))).tube(radius=radius)
    plotter.add_mesh(mesh, color=color, opacity=opacity, smooth_shading=True)

def arrow(plotter, start, end, color, width=0.018):
    d = np.asarray(end)-start
    length = np.linalg.norm(d)
    mesh = pv.Arrow(start=start, direction=d, scale=length,
                    shaft_radius=width/length, tip_radius=2.1*width/length,
                    tip_length=0.27)
    plotter.add_mesh(mesh, color=color, smooth_shading=True, ambient=0.45)

def tension_arc(plotter, n, tangent, span=0.22):
    # Great-circle arc: arrows pull away from the centre of a local wall patch.
    n, tangent = unit(n), unit(tangent)
    r = 1.025*R
    def pos(t): return r*(np.cos(t)*n+np.sin(t)*tangent)
    for sign in (-1, 1):
        ts = np.linspace(0.035*sign, (span-0.085)*sign, 40)
        tube(plotter, [pos(t) for t in ts], 0.009, AMBER)
        arrow(plotter, pos((span-0.085)*sign), pos(span*sign), AMBER, 0.010)

def render(output, show=False, labels=False):
    p = pv.Plotter(off_screen=not show, window_size=(2400,1350))
    p.set_background(BACKGROUND, top='#17283B')
    p.enable_anti_aliasing('ssaa')
    # Camera-facing coordinate system, for deliberate placement of arrows.
    front = unit([3.5, -5.0, 2.8])
    right = unit(np.cross([0,0,1], front))
    up = unit(np.cross(front, right))
    # Procedural studio environment: broad rectangular softboxes reflected
    # in the metal. No external HDRI download is needed.
    w, h = 1024, 512
    lon, lat = np.meshgrid(np.linspace(-np.pi,np.pi,w), np.linspace(np.pi/2,-np.pi/2,h))
    dirs = np.stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)],axis=-1)
    env = np.broadcast_to(np.array([.12,.15,.20]),(h,w,3)).copy()
    for direction, sx, sy, strength, tint in [
        (front-.8*right+.9*up,.48,.23,.90,[1,.97,.92]),
        (front+.9*right+.25*up,.22,.65,.75,[.78,.90,1]),
        (-front+.3*up,.65,.30,.55,[.75,.85,1]),
        (front-.8*up,.70,.18,.25,[1,.88,.72])]:
        n=unit(direction); u=unit(np.cross(up,n)); v=unit(np.cross(n,u))
        z=dirs@n; x=(dirs@u)/np.maximum(z,.001); y=(dirs@v)/np.maximum(z,.001)
        panel=np.exp(-((x/sx)**8+(y/sy)**8))*(z>0)
        env += strength*panel[...,None]*np.array(tint)
    tex=pv.numpy_to_texture(np.uint8(255*np.clip(env,0,1)))

    tex.InterpolateOn()
    tex.MipmapOn()
    p.set_environment_texture(tex)
    p.add_mesh(pv.Sphere(radius=R, theta_resolution=240, phi_resolution=180),
               color='#C5CED8', smooth_shading=True, pbr=True,
               metallic=.92, roughness=.23)
    # Sample actual surface normals, not just the apparent silhouette.
    # Two staggered rings plus a few front-facing arrows between stress patches.
    for angle, count, phase in [(78,12,0),(48,7,.35)]:
        theta=np.deg2rad(angle)
        for a in np.linspace(0,2*np.pi,count,endpoint=False)+phase:
            n=unit(np.cos(theta)*front+np.sin(theta)*(np.cos(a)*right+np.sin(a)*up))
            arrow(p,1.008*n,1.25*n,CYAN,.012)
    for a,b in [(-.12,-.36),(.38,.28)]:
        n=unit(front+a*right+b*up)
        arrow(p,1.008*n,1.29*n,CYAN,.013)
    for a,b in [(-.48,.10),(.45,-.32),(.10,.56)]:
        n=unit(front+a*right+b*up)
        t1=unit(right-n*np.dot(right,n)); t2=unit(np.cross(n,t1))
        # Two orthogonal local tangential directions, not closed force loops.
        tension_arc(p,n,t1); tension_arc(p,n,t2)
        p.add_mesh(pv.Sphere(radius=.017,center=1.035*n),color=AMBER,ambient=.8)
    p.camera_position=[tuple(5.5*front),(0,0,0),tuple(up)]
    p.camera.parallel_projection=True
    p.camera.parallel_scale=1.48
    if labels:
        p.add_text('RADIAL PRESSURE  /  TANGENTIAL TENSION',position='upper_left',font_size=14,color='white')
        p.add_legend([['Radiation pressure',CYAN],['Wall tension',AMBER]],bcolor=BACKGROUND,loc='lower right',size=(.20,.12))
    p.show(screenshot=output,auto_close=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',default='feature.png')
    parser.add_argument('--show',action='store_true')
    parser.add_argument('--labels',action='store_true')
    args=parser.parse_args()
    render(args.output,args.show,args.labels)
