const c=document.getElementById('c'),x=c.getContext('2d'),Y='#FFC93C',B='#8FD0FF',R='#F0503C',C='#FFF6E3',N='#161D3A',G='#2FA66A',O='#C97B3D';
let D;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),back=p=>{p=cl(p);return 1+2.7*(p-1)**3+1.7*(p-1)**2},ease=p=>{p=cl(p);return 1-(1-p)**3};
function at(X,Y_,s,r,f){x.save();x.translate(X,Y_);x.rotate(r);x.scale(Math.max(.001,s),Math.max(.001,s));f();x.restore()}
function rr(a,b,w,h,r,f,l=14){x.beginPath();x.roundRect(a,b,w,h,r);x.fillStyle=f;x.fill();if(l){x.lineWidth=l;x.strokeStyle=N;x.stroke()}}
function ci(a,b,r,f,l=14){x.beginPath();x.arc(a,b,r,0,7);if(f){x.fillStyle=f;x.fill()}if(l){x.lineWidth=l;x.strokeStyle=N;x.stroke()}}
function tx(s,a,b,z,f=N,o=0){x.font=z+'px M';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';if(o){x.lineWidth=o;x.strokeStyle=N;x.strokeText(s,a,b)}x.fillStyle=f;x.fillText(s,a,b)}
function ln(p,w=14,col=N){x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.lineWidth=w;x.strokeStyle=col;x.lineCap=x.lineJoin='round';x.stroke()}
function rays(t,col){x.save();x.translate(540,1150);x.rotate(t*.12);x.fillStyle=col;for(let i=0;i<14;i++){x.rotate(Math.PI/7);x.beginPath();x.moveTo(0,0);x.lineTo(1700,-170);x.lineTo(1700,170);x.fill()}x.restore()}
function sign(p,fr,frS=1,h='GAS'){rr(-330,-230,660,460,40,C);rr(-330,-230,660,130,[40,40,0,0],R);tx(h,0,-163,88,'#fff');
 tx(p,fr?-60:0,75,200);if(fr)at(238,40,frS,0,()=>{tx('9',0,-38,82,R);ln([[-34,8],[34,8]],10,R);tx('10',0,56,68,R)})}
function post(){rr(-250,200,50,700,0,'#8b93ad');rr(200,200,50,700,0,'#8b93ad')}
function coin(r,f,lab,z){ci(0,0,r,f,16);ci(0,0,r*.8,null,7);tx(lab,0,8,z)}
function man(t,mood,shirt=G){const b=Math.sin(t*5)*5;x.save();x.scale(.82,.82);
 ln([[-95,175],[-165,330]],78);ln([[95,175],[165,330]],78);ln([[-95,175],[-165,330]],50,shirt);ln([[95,175],[165,330]],50,shirt);ci(-170,350,30,'#C98A5B',11);ci(170,350,30,'#C98A5B',11);
 rr(-80,400,72,170,16,'#3E5C9A');rr(8,400,72,170,16,'#3E5C9A');rr(-105,115,210,310,[70,70,24,24],shirt);
 at(0,b,1,Math.sin(t*2.4)*.05,()=>{ci(0,0,118,'#C98A5B');x.beginPath();x.arc(0,-8,122,Math.PI*1.02,-.02*Math.PI);x.quadraticCurveTo(0,-88,-122,-14);x.fillStyle='#15131a';x.fill();x.lineWidth=12;x.strokeStyle=N;x.stroke();
 const bl=(t%2.6)<.1?.15:1,up=mood=='up'?-9:0;for(const s of[-40,40])at(s,6+up,1,0,()=>{x.scale(1,bl);ci(0,0,12,N,0)});
 if(mood=='o')ci(0,58,13,N,0);else{x.beginPath();x.arc(0,38,mood=='happy'?38:28,.2,Math.PI-.2);x.lineWidth=11;x.lineCap='round';x.strokeStyle=N;x.stroke()}});x.restore()}
function cap(t){let l=D.lines.filter(l=>l.start-.05<=t).pop();if(!l)return;const z=l.words.length<=2?170:l.words.length<=6?116:98;x.font=z+'px M';const rows=[[]];let w=0,sp=z*.27;
 for(const q of l.words){const m=x.measureText(q.w).width;if(w&&w+m>880){rows.push([]);w=0}rows.at(-1).push([q,m]);w+=m+sp}
 const top=430-(rows.length-1)*z*.58;rows.forEach((r,i)=>{let X=540-(r.reduce((a,q)=>a+q[1],0)+sp*(r.length-1))/2;for(const[q,m]of r){const p=(t-q.t+.05)/.16;if(p>0)at(X+m/2,top+i*z*1.14,.5+.5*back(p),0,()=>{const g=BG[l.scene],dk=g==N||g==R||g==G;tx(q.w,0,0,z,q.k?(g==R?N:dk?Y:R):dk?C:N)});X+=m+sp}})}
window.draw=t=>{let s=0;D.scenes.forEach((a,i)=>{if(t>=a)s=i});const u=t-D.scenes[s];const ls=D.lines.filter(l=>l.scene==s);x.setTransform(1,0,0,1,0,0);x.fillStyle=BG[s];x.fillRect(0,0,1080,1920);rays(t,BG[s]==N?'#232d57':'rgba(255,255,255,.2)');S[s](t,u,ls.length>1?ls.at(-1).start-D.scenes[s]:9);cap(t);x.fillStyle='rgba(22,29,58,.18)';x.fillRect(0,1908,1080,12);x.fillStyle=R;x.fillRect(0,1908,1080*t/D.T,12);if(u<.1&&s){x.fillStyle=`rgba(255,255,255,${.6*(1-u/.1)})`;x.fillRect(0,0,1080,1920)}};
window.init=async d=>{D=d;await document.fonts.load('90px M');if(window.PRE)await PRE()}
