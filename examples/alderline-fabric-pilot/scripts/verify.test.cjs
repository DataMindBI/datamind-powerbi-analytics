const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const {test} = require('node:test');
const base = path.resolve(__dirname, '..');
const html = fs.readFileSync(path.join(base,'frontend/index.html'),'utf8');
const config = fs.readFileSync(path.join(base,'rayfin/rayfin.yml'),'utf8');
const rows = JSON.parse(fs.readFileSync(path.join(base,'frontend/ledger.json'),'utf8'));
const sum = (rows,key) => rows.reduce((a,r)=>a+(r[key]??0),0);
test('16 unique synthetic records and KPI totals match the native demo',()=>{
 assert.equal(rows.length,16); assert.equal(new Set(rows.map(r=>r.record)).size,16);
 assert.deepEqual([sum(rows,'sales'),sum(rows,'commission')],[304850,13975]);
});
test('direct and distribution totals reconcile separately',()=>{
 for(const [channel,sales,commission] of [['Direct',103850,6231],['Distribution',201000,7744]]){
 const q=rows.filter(r=>r.channel===channel);
 assert.deepEqual([sum(q,'sales'),sum(q,'commission')],[sales,commission]);
 }
});
test('unmapped transactions always stay on hold; a signed credit reduces totals',()=>{
 const q=rows.filter(r=>r.territory==='Unmapped');
 assert.equal(q.length,2); assert.equal(sum(q,'sales'),7400); assert(q.every(r=>r.commission===null));
 assert(rows.some(r=>r.sales===-1200&&r.commission===-48));
});
test('static hosting protected, SSO enabled, no external markup or write services',()=>{
 assert.match(config,/assetAccess: protected/); assert.match(config,/fabric:\n\s+enabled: true/);
 for(const name of ['data','functions','storage'])assert.match(config,new RegExp(name+':\\n\\s+enabled: false'));
 assert.doesNotMatch(html,/<(?:script|iframe|img|link)\b[^>]*(?:src|href)=["'](?:https?:)?\/\//i);
});
