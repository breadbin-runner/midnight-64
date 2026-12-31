import uhr,fahrt

def render(name,t):
 if name=='uhr1':return uhr.clock(t)
 if name=='uhr2':return uhr.portal(t)
 if name=='fahrt':return fahrt.render(t)
 raise KeyError(name)
