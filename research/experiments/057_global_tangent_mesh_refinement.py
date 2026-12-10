#!/usr/bin/env python3
"""B057 mesh-refinement audit of the B056 synthetic tangent.
Python >=3.10; NumPy only. Not biological validation.
"""
import itertools, json
import numpy as np
PAR=(.12,.05,10.,3.,5.,0.)
F=np.array([[1.08,.07,.01],[.025,.96,.03],[0.,.02,1.02]])
def stress(X):
    mu,nu,K,k,b,T=PAR; J=np.linalg.det(X); D=X.T@X
    i1=np.trace(D); i2=.5*(i1*i1-np.trace(D@D)); H=np.linalg.inv(X).T
    lam=np.linalg.norm(X[:,0]); d=max(lam-1,0)
    P=mu*J**(-2/3)*(X-i1*H/3)+nu*J**(-4/3)*(i1*X-X@D-2*i2*H/3)+K*np.log(J)*H
    P[:,0]+=((k*d*np.exp(b*d*d)+T)/lam)*X[:,0]
    return P
def mesh(n):
    Xn=np.array(list(itertools.product(np.linspace(0,1,n+1),repeat=3)))
    N=n+1; idx=lambda a:(a[0]*N+a[1])*N+a[2]
    cells=[]; eye=np.eye(3,dtype=int)
    for cell in itertools.product(range(n),repeat=3):
        a=np.array(cell)
        for perm in itertools.permutations(range(3)):
            b=a+eye[perm[0]]; c=b+eye[perm[1]]
            cells.append([idx(a),idx(b),idx(c),idx(a+1)])
    cells=np.asarray(cells); D=Xn[cells[:,1:]]-Xn[cells[:,0,None]]
    vol=np.abs(np.linalg.det(D))/6
    G=np.zeros((len(cells),4,3)); G[:,1:]=np.linalg.inv(D).transpose(0,2,1); G[:,0]=-G[:,1:].sum(1)
    assert np.allclose(np.einsum('eai,eaj->eij',Xn[cells],G),np.eye(3))
    return Xn,cells,vol,G
def main():
    h=1e-5; C=np.zeros((3,3,3,3))
    for k,l in itertools.product(range(3),repeat=2):
        E=np.zeros((3,3)); E[k,l]=h
        C[:,:,k,l]=(stress(F+E)-stress(F-E))/(2*h)
    out=[]
    for n in (2,3,4,5):
        X,cells,vol,G=mesh(n)
        ke=np.einsum('ijkl,eaj,ebl,e->eaibk',C,G,G,vol,optimize=True).reshape(-1,12,12)
        dof=(cells[:,:,None]*3+np.arange(3)).reshape(-1,12); nd=X.size
        rows=np.broadcast_to(dof[:,:,None],ke.shape).ravel()
        cols=np.broadcast_to(dof[:,None,:],ke.shape).ravel()
        K=np.zeros((nd,nd)); np.add.at(K,(rows,cols),ke.ravel())
        free=np.flatnonzero(np.repeat(X[:,0]>0,3)); Kff=K[np.ix_(free,free)]
        vals=np.linalg.eigvalsh((Kff+Kff.T)/2)
        out.append(dict(n=n,tetrahedra=len(cells),nodes=len(X),free_dofs=len(free),
                        min_eigenvalue=float(vals[0]),negative_modes_below_1e_8=int((vals < -1e-8).sum()))))
    print(json.dumps(dict(experiment="B057",scope="same homogeneous synthetic F, fixed x=0 face, natural incremental boundary elsewhere",results=out),indent=2))
    assert all(x["min_eigenvalue"] < -1e-4 for x in out)
if __name__=="__main__": main()
