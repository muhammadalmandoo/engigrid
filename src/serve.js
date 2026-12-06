const http=require('http'),fs=require('fs'),path=require('path');const root=process.argv[2]||'.';
const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.xml':'application/xml','.txt':'text/plain','.png':'image/png'};
http.createServer((q,r)=>{let u=q.url.split('?')[0];if(u==='/')u='/index';let f=path.join(root,u);if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');if(!path.extname(f)&&fs.existsSync(f+'.html'))f+='.html';
 if(fs.existsSync(f)&&fs.statSync(f).isFile()){r.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}else{r.writeHead(404);r.end('404')}}).listen(8099,()=>console.log('up'));
