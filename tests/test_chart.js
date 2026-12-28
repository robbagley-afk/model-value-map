// Exercise the actual chart data selection logic embedded in the public page.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('docs/index.html','utf8');
const script=html.match(/<script>\s*(const DATA = .*?)<\/script>/s)[1];
const data=script.match(/const DATA = (.*);\n/)[1],catalog=script.match(/const CATALOG = (.*);\n/)[1];
const logic=script.slice(script.indexOf('function matchingEvaluationCost'),script.indexOf('// A model missing'));
const context={console};vm.createContext(context);
vm.runInContext(`const DATA=${data}; const CATALOG=${catalog};const BENCH=CATALOG.benchmarks;let st={bench:'hlediamond'};function currentXMode(){return 'cost'};${logic};`,context);
assert.equal(vm.runInContext('points().length',context),72);
assert.equal(vm.runInContext('points().filter(p=>p.cost!==null).length',context),0);
assert.equal(vm.runInContext("st.bench='hlediamond_reasoning';points().length",context),0);
assert.equal(vm.runInContext("st.bench='briefcase';points().length",context),72);
assert.equal(vm.runInContext('points().filter(p=>p.cost!==null).length',context),0);
assert.equal(vm.runInContext("observation({aa_version:'v5.1.1',hlediamond:70},'hlediamond_reasoning')",context),null);
assert.equal(vm.runInContext("observation({aa_version:'v5.1.1',briefcase:1500,cost:0.5},'briefcase').cost",context),null);
assert.equal(vm.runInContext("observation({aa_version:'v5.1.1',briefcase:1500,cost:0.5,evaluation_costs:{briefcase:{version:'1.1',usd_per_task:0.21,checked:'2026-12-28',source:'https://artificialanalysis.ai/evaluations/aa-briefcase'}}},'briefcase').cost",context),.21);
assert.equal(vm.runInContext("observation({aa_version:'v5.0.2',hlediamond:90},'hlediamond')",context),null);
assert.equal(vm.runInContext("st.bench='tb';points().length",context),72);
assert.equal(vm.runInContext("st.bench='index';points().length",context),72);
assert.equal(vm.runInContext("st.bench='hle';points().length>0",context),true);
console.log('Embedded chart logic: all 12 assertions passed.');

const formatting=script.match(/function fmtScore\([^\n]+/)[0];
vm.runInContext(formatting,context);
for(const [n,unit,expected] of [[37.5,'','37.50'],[64.8,'','64.80'],[56.76666667,'','56.77'],[-51,'','-51.00'],[68.6,'%','68.60%'],[1490.71,' Elo','1490.71 Elo']]){
 assert.equal(vm.runInContext('fmtScore('+n+','+JSON.stringify(unit)+')',context),expected);
}
console.log('Score display: six assertions passed.');

vm.runInContext(script.match(/function metricHeader\([^\n]+/)[0],context);
for(const [key,label] of [['index','Index points'],['omni','Net-score points'],['briefcase','Elo rating'],['ab','Completion score (%)'],['tb','Pass@1 (%)'],['hlediamond','Correct answers (%)'],['gdppdf','All-pass rate (%)'],['frontierphysics','Gated rubric score (%)'],['time','Minutes per Index task']]){
 assert.ok(vm.runInContext('metricHeader(BENCH['+JSON.stringify(key)+'])',context).includes(label));
}
console.log('Metric headers: nine assertions passed.');
