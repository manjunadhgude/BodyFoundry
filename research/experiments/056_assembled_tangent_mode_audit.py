#!/usr/bin/env python3
"""B056: independently assemble the B003 homogeneous tangent and inspect its lowest mode.
Python >=3.10; NumPy and SciPy. Synthetic material only; no tissue validation.
"""
import itertools, json
import numpy as np
from scipy.sparse import coo_matrix

PAR=(.12,.05,10.,3.,5.,0.)
F=np.array([[1.08,.07,.01],[.025,.96,.03],[0.,.02,1.02]])

def energy(X):
    mu,nu,K,k,b,T=PAR; J=np.linalg.det(X)
    if J<=0: raise ValueError("det(F) <= 0")
    C=X.T@X; i1=np.trace(C); i2=.5*(i1*i1-np.trace(C@C)); lam=np.linalg.norm(X[:,0])
    return mu/2*(i1/J**(2/3)-3)+nu/2*(i2/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(lam-1,0)**2)+T*(lam-1)

def stress(X):
    mu,nu,K,k,b,T=PAR; J=np.linalg.det(X); D=X.T@X
    i1=np.trace(D); i2=.5*(i1*i1-np.trace(D@D)); H=np.linalg.inv(X).T
    lam=np.linalg.norm(X[:,0]); d=max(lam-1,0)
    P=mu*J**(-2/3)*(X-i1*H/3)+nu*J**(-4/3)*(i1*X-X@D-2*i2*H/3)+K*np.log(J)*H
    P[:,0]+=((k*d*np.exp(b*d*d)+T)/lam)*X[:,0]
    return P

def mesh(n=2):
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
    grad=np.zeros((len(cells),4,3))
    grad[:,1:]=np.linalg.inv(D).transpose(0,2,1)
    grad[:,0]=-grad[:,1:].sum(1)
    dof=(cells[:,:,None]*3+np.arange(3)).reshape(-1,12)
    assert np.allclose(np.einsum('eai,eaj->eij',Xn[cells],grad),np.eye(3))
    return Xn,cells,vol,grad,dof

def main():
    # C[i,j,k,l] = dP[i,j]/dF[k,l], central difference of stress.
    h=1e-5; C4=np.zeros((3,3,3,3))
    for k,l in itertools.product(range(3),repeat=2):
        E=np.zeros((3,3)); E[k,l]=h
        C4[:,:,k,l]=(stress(F+E)-stress(F-E))/(2*h)
    major=float(np.max(np.abs(C4.reshape(9,9)-C4.reshape(9,9).T)))
    rng=np.random.default_rng(20261210)
    dirs=rng.normal(size=(4096,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    qmins=[]
    for n in dirs:
        Q=np.einsum('ijkl,j,l->ik',C4,n,n)
        qmins.append(np.linalg.eigvalsh((Q+Q.T)/2)[0])
    Xn,cells,vol,G,dof=mesh(2)
    ke=np.einsum('ijkl,eaj,ebl,e->eaibk',C4,G,G,vol,optimize=True).reshape(-1,12,12)
    nd=Xn.size; rows=np.broadcast_to(dof[:,:,None],ke.shape).ravel()
    cols=np.broadcast_to(dof[:,None,:],ke.shape).ravel()
    K=coo_matrix((ke.ravel(),(rows,cols)),shape=(nd,nd)).toarray()
    free=np.flatnonzero(np.repeat(Xn[:,0]>0,3))
    Kff=K[np.ix_(free,free)]
    vals,vecs=np.linalg.eigh((Kff+Kff.T)/2)
    mode=np.zeros(nd); mode[free]=vecs[:,0]
    grad_mode=np.einsum('eai,eaj->eij',mode.reshape(-1,3)[cells],G)
    non_rankone=[]
    for A in grad_mode:
        sv=np.linalg.svd(A,compute_uv=False)
        non_rankone.append(float(np.linalg.norm(sv[1:])))
    result={
      "experiment":"B056","scope":"Independent reassembly of B003 synthetic tendon_ligament state-3 homogeneous tangent, mesh n=2",
      "parameters":PAR,"F":F.tolist(),"mesh":{"tetrahedra":len(cells),"nodes":len(Xn),"free_dofs":len(free)},
      "material_tangent":{"central_difference_step":h,"major_symmetry_max_abs":major},
      "rank_one_screen":{"seed":20261210,"directions":len(dirs),"minimum_sampled_acoustic_eigenvalue":float(min(qmins)),"negative_directions":int(np.sum(np.asarray(qmins)<-1e-8))},
      "assembled_tangent":{"minimum_eigenvalue":float(vals[0]),"negative_eigenvalues_below_-1e-8":int(np.sum(vals < -1e-8)),"mode_max_abs_nodal_component":float(np.max(np.abs(mode.reshape(-1,3)))),"element_gradient_singular_value_tail_median":float(np.median(non_rankone)),"element_gradient_singular_value_tail_max":float(max(non_rankone))}
    }
    print(json.dumps(result,indent=2,allow_nan=False))
    assert major < 1e-7 and min(qmins)>0 and vals[0]<-1e-4

if __name__=="__main__": main()
