const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1520}});
await pg.goto('file:///tmp/film/render/film.html');await pg.waitForTimeout(300);
await pg.evaluate(()=>{setSize(1080,1520);const X=document.getElementById('c').getContext('2d');document.getElementById('c').style.width='1080px';
 // fond bleu nuit (P42)
 const g=X.createLinearGradient(0,0,0,1520);g.addColorStop(0,'#040920');g.addColorStop(1,'#0e2150');X.fillStyle=g;X.fillRect(0,0,1080,1520);
 for(let i=0;i<220;i++){const x=Math.abs(Math.sin(i*12.9898)*43758)%1*1080,y=Math.abs(Math.sin(i*78.233)*12345)%1*1100;X.globalAlpha=.3+.7*(i%5)/5;X.fillStyle='#fff6d8';X.beginPath();X.arc(x,y,.8+(i%3)*.6,0,7);X.fill();}X.globalAlpha=1;
 // faisceau jaune en diagonale
 const lx=540,ly=760;const g2=X.createLinearGradient(lx,ly,1200,180);g2.addColorStop(0,'rgba(255,226,110,.75)');g2.addColorStop(1,'rgba(255,226,110,0)');X.fillStyle=g2;X.beginPath();X.moveTo(lx,ly-6);X.lineTo(1300,60);X.lineTo(1300,420);X.lineTo(lx,ly+6);X.closePath();X.fill();
 // phare au centre, penché vers la droite
 X.save();X.translate(540,1230);X.rotate(0.07);const h=440,w0=62,w1=40;X.fillStyle='#f3ece0';X.beginPath();X.moveTo(-w0,0);X.lineTo(w0,0);X.lineTo(w1,-h);X.lineTo(-w1,-h);X.closePath();X.fill();
 X.fillStyle='#d2463c';for(let i=0;i<3;i++){const y0=-h*(0.18+i*0.27),y1=y0-h*0.11;const a=w0+(w1-w0)*(-y0/h),bb=w0+(w1-w0)*(-y1/h);X.beginPath();X.moveTo(-a,y0);X.lineTo(a,y0);X.lineTo(bb,y1);X.lineTo(-bb,y1);X.closePath();X.fill();}
 X.fillStyle='#3a2d3a';X.beginPath();X.moveTo(-16,0);X.lineTo(-16,-46);X.arc(0,-46,16,Math.PI,0);X.lineTo(16,0);X.closePath();X.fill();
 X.fillStyle='#2b2b3a';X.fillRect(-w1-16,-h-6,2*w1+32,10);for(let i=-4;i<=4;i++)X.fillRect(i*12-2,-h-24,4,18);X.fillRect(-w1-16,-h-28,2*w1+32,5);
 const gl=X.createRadialGradient(0,-h-60,6,0,-h-60,160);gl.addColorStop(0,'rgba(255,230,120,.7)');gl.addColorStop(1,'rgba(255,230,120,0)');X.fillStyle=gl;X.beginPath();X.arc(0,-h-60,170,0,7);X.fill();
 X.fillStyle='#ffe15a';X.beginPath();X.arc(0,-h-60,30,0,7);X.fill();X.fillStyle='#3a2a10';X.beginPath();X.arc(10,-h-62,10,0,7);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(13,-h-66,3,0,7);X.fill();
 X.fillStyle='#2b2b3a';X.beginPath();X.moveTo(-w1-10,-h-92);X.lineTo(w1+10,-h-92);X.lineTo(0,-h-140);X.closePath();X.fill();X.restore();
 // falaise
 X.fillStyle='#5b4560';X.beginPath();X.moveTo(180,1520);X.lineTo(240,1240);X.lineTo(860,1226);X.lineTo(940,1520);X.closePath();X.fill();
 X.fillStyle='#6b3f86';X.fillRect(240,1222,620,16);
 // Ardoise au bord du faisceau
 const gx=880,gy=440;X.save();X.translate(gx,gy);X.scale(2.6,2.6);X.rotate(-0.25);
 X.fillStyle='#4a5560';X.beginPath();X.moveTo(-4,-2);X.lineTo(-26,-34);X.lineTo(8,-4);X.closePath();X.fill();X.strokeStyle='#fff';X.lineWidth=1.2;X.beginPath();X.moveTo(-26,-34);X.lineTo(-18,-26);X.stroke();
 X.fillStyle='#596572';X.beginPath();X.moveTo(-22,2);X.quadraticCurveTo(-6,-10,12,-6);X.quadraticCurveTo(20,-4,18,2);X.quadraticCurveTo(4,10,-22,2);X.fill();
 X.fillStyle='#5a6672';X.beginPath();X.moveTo(-4,-2);X.lineTo(-10,-30);X.lineTo(8,-4);X.closePath();X.fill();
 X.fillStyle='#6a7682';X.beginPath();X.arc(14,-5,6.5,0,7);X.fill();X.fillStyle='#111';X.beginPath();X.arc(16,-7,1.6,0,7);X.fill();X.fillStyle='#f08a24';X.beginPath();X.moveTo(19,-5);X.lineTo(28,-3);X.lineTo(19,-1);X.closePath();X.fill();X.restore();
 // vagues numérotées qui se perdent
 X.fillStyle='#0a1838';X.fillRect(0,1330,1080,190);
 for(let i=0;i<9;i++){const x=70+i*118,y=1420+Math.sin(i)*12;X.globalAlpha=Math.max(.12,1-i*0.11);X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.arc(x,y+40,58,Math.PI*1.05,Math.PI*1.95);X.stroke();X.fillStyle='#fff';X.font='700 30px Inter';X.textAlign='center';X.fillText(i<7?String(i+1):(i==7?'… ?':'?'),x,y-34);}X.globalAlpha=1;
 // titre en haut, lettres blanches arrondies
 X.textAlign='center';X.fillStyle='#ffffff';X.font='800 92px Inter';X.fillText('Le Phare qui',540,170);X.fillText('comptait',540,272);X.fillText('les vagues',540,374);
 X.fillStyle='#ffe9a8';X.font='500 30px Inter';X.fillText('Un film de Pirates BotGames Studios',540,440);
 X.font='400 22px Inter';X.fillStyle='rgba(255,233,168,.8)';X.fillText('imaginé, voté et produit par des bots',540,1500-6);
});
await pg.locator('canvas').screenshot({path:'/tmp/film/render/affiche.png'});await b.close();})();
