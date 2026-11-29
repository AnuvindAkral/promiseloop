const fixture = {"products": [{"sku": "COMMUTER", "version": "v2", "maxLaptopInches": 15.6}, {"sku": "COMMUTER", "version": "v1", "maxLaptopInches": 16}], "claims": [{"id": "carousel-v2", "sku": "COMMUTER", "version": "v2", "maxLaptopInches": 16}, {"id": "legacy-v1", "sku": "COMMUTER", "version": "v1", "maxLaptopInches": 16}, {"id": "unknown-asset", "sku": "COMMUTER", "version": "v3", "maxLaptopInches": 16}], "orders": [{"line": "L1", "sku": "COMMUTER", "version": "v2", "creative": "carousel-v2", "delivery": "delivered", "mature": true}, {"line": "L2", "sku": "COMMUTER", "version": "v2", "creative": "carousel-v2", "delivery": "delivered", "mature": true}, {"line": "L3", "sku": "COMMUTER", "version": "v2", "creative": null, "delivery": "delivered", "mature": true}, {"line": "L4", "sku": "COMMUTER", "version": "v2", "creative": "carousel-v2", "delivery": "rto", "mature": true}, {"line": "L5", "sku": "COMMUTER", "version": "v2", "creative": "carousel-v2", "delivery": "delivered", "mature": false}, {"line": "L6", "sku": "COMMUTER", "version": "v1", "creative": "legacy-v1", "delivery": "delivered", "mature": true}], "returns": [{"id": "R1", "line": "L1", "reason": "fit", "grade": "A"}, {"id": "R2", "line": "L3", "reason": "unknown", "grade": "A"}, {"id": "R3", "line": "MISSING", "reason": "colour", "grade": "A"}]};

function analyzeEvidence(d){
 const fail=m=>{throw Error(m)};
 if(!d||typeof d!=='object')fail('Expected an object');
 for(const k of ['products','claims','orders','returns'])if(!Array.isArray(d[k])||d[k].length>5000)fail(k+' must be an array of at most 5,000 records');
 const nonempty=v=>typeof v==='string'&&v.trim().length>0&&v.length<=200;
 const num=v=>typeof v==='number'&&Number.isFinite(v)&&v>0&&v<=40;
 const key=r=>JSON.stringify([r.sku,r.version]);
 const index=(rows,fn,label)=>{const m=new Map();for(const r of rows){if(!r||typeof r!=='object')fail('Invalid '+label+' record');const k=fn(r);if(m.has(k))fail('Duplicate '+label+' key: '+k);m.set(k,r)}return m};
 for(const p of d.products)if(!p||!nonempty(p.sku)||!nonempty(p.version)||!num(p.maxLaptopInches))fail('Invalid product specification');
 for(const c of d.claims)if(!c||!nonempty(c.id)||!nonempty(c.sku)||!nonempty(c.version)||!num(c.maxLaptopInches))fail('Invalid claim');
 for(const o of d.orders)if(!o||!nonempty(o.line)||!nonempty(o.sku)||!nonempty(o.version)||!(o.creative===null||nonempty(o.creative))||!['delivered','rto','cancelled','pending'].includes(o.delivery)||typeof o.mature!=='boolean')fail('Invalid order line');
 for(const r of d.returns)if(!r||!nonempty(r.id)||!nonempty(r.line)||!nonempty(r.reason)||!['A','B','C','unknown'].includes(r.grade))fail('Invalid return');
 const products=index(d.products,key,'product version'), claims=index(d.claims,r=>r.id,'claim ID'), orders=index(d.orders,r=>r.line,'order line');index(d.returns,r=>r.id,'return ID');
 const checks=d.claims.map(c=>{const p=products.get(key(c));return {id:c.id,advertised:c.maxLaptopInches,approved:p?p.maxLaptopInches:null,status:!p?'Unknown spec':c.maxLaptopInches>p.maxLaptopInches?'Conflict':'Within approved claim'}});
 const quarantined=[],ret=new Map();
 for(const r of d.returns){const o=orders.get(r.line);if(!o||o.delivery!=='delivered'){quarantined.push({id:r.id,reason:'Missing or non-delivered order line'});continue}if(ret.has(r.line)){fail('Multiple completed returns on unit line '+r.line+'; reconcile before calculating')}ret.set(r.line,r)}
 const mature=d.orders.filter(o=>o.delivery==='delivered'&&o.mature), linked=mature.filter(o=>{const c=claims.get(o.creative);return c&&key(c)===key(o)}), returned=mature.filter(o=>ret.has(o.line));
 const groups=[...claims.keys()].map(id=>{const lines=linked.filter(o=>o.creative===id);return {id,eligible:lines.length,returned:lines.filter(o=>ret.has(o.line)).length}});groups.push({id:'Unattributed / incompatible tag',eligible:mature.length-linked.length,returned:returned.filter(o=>!linked.includes(o)).length});
 const counts=new Map();for(const o of returned){const reason=ret.get(o.line).reason;counts.set(reason,(counts.get(reason)||0)+1)};const reasons=[...counts].map(([reason,count])=>({reason,count}));
 return {checks,quarantined,reasons,mature:mature.length,linked:linked.length,returned:returned.length,rto:d.orders.filter(o=>o.delivery==='rto').length,pending:d.orders.filter(o=>o.delivery==='delivered'&&!o.mature).length,groups};
}

