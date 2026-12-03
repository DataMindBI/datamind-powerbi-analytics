const fs=require('node:fs'), path=require('node:path');
const from=(p)=>path.resolve(__dirname,'..',p);
const html=fs.readFileSync(from('frontend/index.html'),'utf8');
const ledger=JSON.parse(fs.readFileSync(from('frontend/ledger.json'),'utf8'));
if(html.split('__LEDGER_DATA__').length!==2)throw Error('Expected one ledger marker');
fs.mkdirSync(from('dist'),{recursive:true});
fs.writeFileSync(from('dist/index.html'),html.replace('__LEDGER_DATA__',JSON.stringify(ledger).replaceAll('<','\\u003c')));
