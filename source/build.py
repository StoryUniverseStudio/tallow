"""Rebuilds Tallow.blend.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py
"""
import bpy, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE))
def make(name,T=None):   # short names for adding nodes, in a new material or in a node group
    m=None
    if T is None: m=bpy.data.materials.new(name); T=m.node_tree
    N=T.nodes; L=T.links.new; b=N.get('Principled BSDF'); x=[0]
    class K: pass
    k=K(); k.m,k.b,k.L,k.N=m,b,L,N
    def n(t,**kw):
        q=N.new(('' if t.startswith('NodeGroup') else 'ShaderNode')+t); x[0]+=1; q.location=(-2400+(x[0]%8)*240,500-(x[0]//8)*330)
        for a,v in kw.items(): setattr(q,a,v)
        return q
    def put(v,s):
        if isinstance(v,(int,float)): s.default_value=v
        elif isinstance(v,tuple): s.default_value=(*v,1) if len(s.default_value)==4 else v
        else: L(v,s)
    def math(op,*a,clamp=False):
        q=n('Math',operation=op,use_clamp=clamp); [put(v,q.inputs[i]) for i,v in enumerate(a)]; return q.outputs[0]
    def rng(v,a,c,d,e): q=n('MapRange'); [put(w,q.inputs[i]) for i,w in enumerate((v,a,c,d,e))]; return q.outputs[0]
    def mix(f,a,c,mode='MIX'): q=n('Mix',data_type='RGBA',blend_type=mode); put(f,q.inputs[0]); put(a,q.inputs[6]); put(c,q.inputs[7]); return q.outputs[2]
    def att(a): q=n('Attribute',attribute_name=a); return q.outputs[2]
    def noise(v,sc,det=4,r=.6): q=n('TexNoise'); put(v,q.inputs['Vector']); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=r; return q.outputs[0]
    def mp(v,rot,sc): q=n('Mapping'); put(v,q.inputs[0]); q.inputs[2].default_value=(0,0,rot); q.inputs[3].default_value=sc; return q.outputs[0]
    def hsv(c,s,v): q=n('HueSaturation'); q.inputs['Saturation'].default_value=s; q.inputs['Value'].default_value=v; put(c,q.inputs['Color']); return q.outputs[0]
    def bump(h,dist,st=1.,nrm=None):
        q=n('Bump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=dist; put(h,q.inputs['Height'])
        if nrm is not None: L(nrm,q.inputs['Normal'])
        return q.outputs[0]
    k.n,k.put,k.math,k.rng,k.mix,k.att,k.noise,k.mp,k.hsv,k.bump=n,put,math,rng,mix,att,noise,mp,hsv,bump
    k.ob=n('TexCoord').outputs['Object']; k.uv=n('UVMap',uv_map='UVMap').outputs[0]; return k


def tools(k):   # short names for the sums
    M=k.math; mul=lambda a,*r:mul(M('MULTIPLY',a,r[0]),*r[1:]) if r else a; add=lambda a,*r:add(M('ADD',a,r[0]),*r[1:]) if r else a; return M,mul,add,(lambda *a:M('SUBTRACT',*a))


def tallow(name,pale,dull,dirt):
    """Candle fat: soft, slightly see-through and a little greasy. Reads the soot and grime attributes."""
    k=make(name); M,mul,add,sub=tools(k); p=k.ob; cloud=k.noise(p,38,5,.6); fine=k.noise(p,420,4,.6); band=k.noise(k.mp(p,0,(12,12,150)),1,3,.6)
    c=k.mix(k.rng(cloud,.32,.68,0.,1.),pale,dull); c=k.mix(k.rng(band,.45,.75,0.,.30),c,tuple(v*.80 for v in dull)); c=k.mix(mul(k.att('grime'),k.rng(k.noise(p,130,5,.7),.35,.7,.1,1.),dirt),c,(.20,.145,.085)); c=k.mix(mul(k.att('soot'),k.rng(fine,.25,.65,.45,1.)),c,(.055,.035,.018)); k.put(c,k.b.inputs['Base Color'])
    k.put(add(k.rng(cloud,.3,.7,.36,.52),mul(sub(fine,.5),.12)),k.b.inputs['Roughness']); b=k.b.inputs; b['Subsurface Weight'].default_value=.65; b['Subsurface Radius'].default_value=(1.,.62,.28); b['Subsurface Scale'].default_value=.0045; b['Specular IOR Level'].default_value=.45; b['IOR'].default_value=1.45; k.put(k.bump(add(mul(cloud,.7),mul(fine,.16)),.00022,.6),b['Normal']); k.m.diffuse_color=(*pale,1)


def wick():
    """Cotton wick, charred where the soot attribute is high."""
    k=make('Wick'); M,mul,add,sub=tools(k); p=k.ob; f=k.noise(p,2400,4,.7); burnt=k.rng(add(k.att('soot'),mul(sub(f,.5),.35)),.35,.75,0.,1.); c=k.mix(k.rng(f,.3,.7,0.,1.),(.56,.49,.37),(.36,.29,.19)); c=k.mix(burnt,c,k.mix(k.rng(f,.4,.7,0.,1.),(.007,.0065,.006),(.030,.026,.023))); k.put(c,k.b.inputs['Base Color']); k.b.inputs['Roughness'].default_value=.92; k.b.inputs['Specular IOR Level'].default_value=.15; k.put(k.bump(f,.00025,.9),k.b.inputs['Normal']); k.m.diffuse_color=(.05,.045,.04,1)


NAME = 'Tallow'
bpy.ops.wm.read_factory_settings(use_empty=True); tallow('Tallow',(.74,.635,.415),(.61,.475,.255),.55); tallow('New tallow',(.80,.73,.55),(.71,.61,.40),.35); tallow('Beeswax',(.66,.40,.115),(.50,.265,.060),.45); wick()


def save(name):
    for m in bpy.data.materials: m.asset_mark(); m.use_fake_user = True
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


save(NAME); print('MADE', NAME, [m.name for m in bpy.data.materials])
