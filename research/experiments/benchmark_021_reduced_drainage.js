// B021: dimensionless linear confined compression, cell-centered finite volume.
// H=M=k=1; instantaneous imposed strain=1; p(0)=1, drained top, sealed base.
// Backward Euler, exact Fourier cell averages; mass balance via boundary flux.
function run(n,dt){
 const dx=1/n, a=dt/dx**2; let p=Array(n).fill(1), loss=0, balance=0, out=[];
 const targets=[0.01,0.05,0.1,0.5,1];
 for(let step=1;step<=Math.round(1/dt);step++){
  let b=p.slice(), d=Array(n).fill(1+2*a);d[0]=1+a;d[n-1]=1+3*a;
  for(let i=1;i<n;i++){let m=-a/d[i-1];d[i]+=m*a;b[i]-=m*b[i-1];}
  let q=Array(n);q[n-1]=b[n-1]/d[n-1];for(let i=n-2;i>=0;i--)q[i]=(b[i]+a*q[i+1])/d[i];
  loss+=dt*2*q[n-1]/dx;p=q;
  let mean=p.reduce((s,x)=>s+x,0)/n;balance=Math.max(balance,Math.abs(mean+loss-1));
  let t=step*dt;if(targets.some(x=>Math.abs(x-t)<dt/10)){
   let exact=0, err=0;
   for(let i=0;i<n;i++){let v=0;for(let j=0;j<100;j++){let z=(j+.5)*Math.PI;v+=2*(-1)**j/z*Math.exp(-z*z*t)*(Math.sin(z*(i+1)*dx)-Math.sin(z*i*dx))/(z*dx);}exact+=v/n;err+=(v-p[i])**2/n;}
   out.push({t,force:1+mean,referenceForce:1+exact,pressureRMSE:Math.sqrt(err),forceError:Math.abs(mean-exact)});
  }
 }
 return {n,dt,balance,out};
}
const results=[run(20,.001),run(40,.00025),run(80,.0000625)];
// Fixed-displacement total stress = equilibrium solid stress + average pressure
// for this reduced model only; not a general mixed FE solution.

// Executed results (2026-12-07):
// [{"n":20,"dt":0.001,"balance":1.9984014443252818e-15,"out":[{"t":0.01,"force":1.8904536291760894,"referenceForce":1.8871620832904488,"pressureRMSE":0.008680862895977979,"forceError":0.0032915458856407342},{"t":0.05,"force":1.7491150924897831,"referenceForce":1.7476867478222453,"pressureRMSE":0.00257777253543042,"forceError":0.0014283446675378286},{"t":0.1,"force":1.644184585890211,"referenceForce":1.6431765995475458,"pressureRMSE":0.0014566601831949558,"forceError":0.0010079863426653013},{"t":0.5,"force":1.2366800916408276,"referenceForce":1.2360496692561511,"pressureRMSE":0.0006997534095068774,"forceError":0.0006304223846764767},{"t":1,"force":1.069072316428097,"referenceForce":1.0687403215366662,"pressureRMSE":0.0003686588301366583,"forceError":0.0003319948914306675}]},{"n":40,"dt":0.00025,"balance":2.886579864025407e-15,"out":[{"t":0.01,"force":1.8879618695541087,"referenceForce":1.8871620832904488,"pressureRMSE":0.002147189920371438,"forceError":0.0007997862636599518},{"t":0.05,"force":1.7480421186345367,"referenceForce":1.7476867478222453,"pressureRMSE":0.0006433428187961489,"forceError":0.0003553708122914223},{"t":0.1,"force":1.6434279638746865,"referenceForce":1.643176599547546,"pressureRMSE":0.00036363726181686933,"forceError":0.00025136432714045753},{"t":0.5,"force":1.236207298197392,"referenceForce":1.2360496692561513,"pressureRMSE":0.00017500184021098294,"forceError":0.00015762894124063398},{"t":1,"force":1.0688232780862437,"referenceForce":1.0687403215366664,"pressureRMSE":0.00009213563712771992,"forceError":0.00008295654957733711}]},{"n":80,"dt":0.0000625,"balance":1.1324274851176597e-14,"out":[{"t":0.01,"force":1.887360819874081,"referenceForce":1.8871620832904485,"pressureRMSE":0.0005355632242635708,"forceError":0.00019873658363245283},{"t":0.05,"force":1.7477754862282662,"referenceForce":1.7476867478222453,"pressureRMSE":0.00016076864208453725,"forceError":0.00008873840602097172},{"t":0.1,"force":1.643239401635896,"referenceForce":1.6431765995475462,"pressureRMSE":0.00009087623396480821,"forceError":0.00006280208834963386},{"t":0.5,"force":1.2360890779610116,"referenceForce":1.2360496692561511,"pressureRMSE":0.00004375443234149595,"forceError":0.000039408704860466326},{"t":1,"force":1.0687610580358222,"referenceForce":1.0687403215366662,"pressureRMSE":0.00002303208907998866,"forceError":0.00002073649915587672}]}]
console.log(JSON.stringify(results,null,2));
