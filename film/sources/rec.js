const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const FPS=25;const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:720}});
await pg.goto('file:///tmp/film/render/film.html');await pg.waitForTimeout(300);const END=await pg.evaluate('END');
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','/tmp/film/render/video.mp4'],{stdio:['pipe','ignore','inherit']});
const N=Math.round(END*FPS);for(let f=0;f<N;f++){const t=f/FPS;
  const d=await pg.evaluate(`(render(${t}),document.getElementById('c').toDataURL('image/png'))`);
  const buf=Buffer.from(d.split(',')[1],'base64');if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
  if(f%250==0)console.log('frame',f,'/',N);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done');})();
