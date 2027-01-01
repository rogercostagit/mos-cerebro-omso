function efeitos(ctx,t){
 const pi=Math.PI, tau=2*pi, s=Math.sin, c=Math.cos
 const gold='#D99B37',purple='#5148B5',lilac='#A5B4FC'
 let seed=271
 const rand=()=> (seed=seed*16807%2147483647)/2147483647
 function star(x,y,r,a){
  ctx.save();ctx.translate(x,y);ctx.rotate(a)
  ctx.beginPath();ctx.moveTo(0,-r)
  for(let i=0;i<4;i++){ctx.quadraticCurveTo(0,0,r,0);ctx.rotate(pi/2)}
  ctx.fillStyle='white';ctx.shadowColor='#FFDE91';ctx.shadowBlur=9;ctx.fill();ctx.restore()
 }
 for(const [x,y,r,start,col] of [[235,305,113,-.45,gold],[823,280,125,.76,purple],[541,265,143,2.07,gold],[124,691,89,3.3,purple],[926,690,98,4.47,gold]]){
  let u=((t-start+6)%6)/1.46
  if(u>1)continue
  ctx.save();ctx.lineCap='round'
  for(let i=0;i<42;i++){
   let a=tau*i/42+.07, l=r*(.69+.28*s(13*i)),v=Math.max(0,u-.09*(1+c(i)))
   let p=k=>[x+l*c(a)*(1-(1-k)**4),y+l*s(a)*(1-(1-k)**4)+k*k*52]
   ctx.globalAlpha=Math.max(0,1-v*v)*.91;ctx.strokeStyle=i%3?col:lilac;ctx.lineWidth=i%2?3.6:2.2
   ctx.beginPath();ctx.moveTo(...p(Math.max(0,v-.15*(1-v))));ctx.lineTo(...p(v));ctx.stroke()
   let [xx,yy]=p(v);ctx.fillStyle=ctx.strokeStyle;ctx.beginPath();ctx.arc(xx,yy,2.6,0,tau);ctx.fill()
  }
  star(x,y,22*(1-u)**4,0);ctx.restore()
 }
 for(let j=0;j<44;j++){
  let x=55+rand()*970,u=(rand()+t/6)%1,y=150+u*766,a=tau*(rand()+2*t/6)
  ctx.save();ctx.translate(x+22*s(a),y);ctx.rotate(a*.5);ctx.globalAlpha=s(pi*u)**.7*(x>185&&x<890&&y>390?.25:.85)
  ctx.scale(c(a),1);ctx.fillStyle=[gold,purple,lilac][j%3];ctx.fillRect(-3,-7,6,14);ctx.restore()
 }
 for(const [x,y,offset] of [[315,517,0],[434,595,1.7],[681,539,3.2],[814,422,4.8]]){
  let v=(t+offset)*tau/6
  star(x,y,30*((1+c(v))/2)**12,.45*s(v))
 }
}
