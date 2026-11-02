/* 仅静态解析Metro SDK调用。依赖acorn；不运行目标bundle。 */
const fs = require('node:fs');
const crypto = require('node:crypto');
const acorn = require(process.env.MIJIA_ACORN_PATH || 'acorn');
const [input, output] = process.argv.slice(2);
if (!input || !output) throw new Error('用法: node index_sdk_calls.cjs sdk.bundle output.json');
const source=fs.readFileSync(input,'utf8');
const ast=acorn.parse(source,{ecmaVersion:'latest',locations:true});
const name=n=>n?.type==='Identifier'?n.name:n?.type==='Literal'?String(n.value):n?.type==='MemberExpression'?`${name(n.object)}.${name(n.property)}`:'?';
const calls=[];
for(const stmt of ast.body) {
  const call=stmt.type==='ExpressionStatement'?stmt.expression:null;
  if(call?.type!=='CallExpression'||name(call.callee)!=='__d')continue;
  const [fn,id,deps,pathNode]=call.arguments;
  if(!fn?.body||!pathNode?.value?.startsWith('miot-sdk/')||!pathNode.value.endsWith('.js'))continue;
  const constants=new Map();
  for(const st of fn.body.body)if(st.type==='VariableDeclaration')for(const d of st.declarations)if(d.id.type==='Identifier'&&d.init?.type==='Literal')constants.set(d.id.name,d.init.value);
  function walk(n,context=[]) {
    if(!n||typeof n!=='object')return;
    let ctx=context;
    if((n.type==='FunctionExpression'||n.type==='FunctionDeclaration')&&n.id)ctx=[...context,n.id.name];
    if(n.type==='CallExpression') {
      const callee=name(n.callee);
      const family=callee.match(/^_native(?:\d+)?\.default\.(MIOT[A-Za-z0-9_]*)\./)?.[1];
      if(family||/\.callSmartHomeAPI$/.test(callee)) {
        const strings=n.arguments.map(x=>x.type==='Literal'?x.value:x.type==='Identifier'?constants.get(x.name):undefined);
        const endpoint=strings.find(x=>typeof x==='string'&&/^\/[A-Za-z0-9_/-]+$/.test(x));
        const object=n.arguments.find(x=>x.type==='ObjectExpression');
        const parameterKeys=object?object.properties.filter(p=>p.type==='Property').map(p=>name(p.key)):null;
        calls.push({module:pathNode.value,moduleId:id.value,line:n.loc.start.line,lexicalFunction:ctx.at(-1)||null,bridgeFamily:family||'callSmartHomeAPI',callee,endpoint:endpoint||null,parameterKeys});
      }
    }
    for(const [key,value] of Object.entries(n))if(!['start','end','loc'].includes(key)) {
      if(Array.isArray(value))for(const child of value)walk(child,ctx);else if(value&&typeof value==='object')walk(value,ctx);
    }
  }
  walk(fn.body);
}
const bridgeFamilies={};for(const c of calls)bridgeFamilies[c.bridgeFamily]=(bridgeFamilies[c.bridgeFamily]||0)+1;
const result={schemaVersion:1,bundleSha256:crypto.createHash('sha256').update(source).digest('hex'),scope:'miot-sdk JS direct _native.default.MIOT* calls and callSmartHomeAPI calls; includes appgateway and legacy paths; excludes computed/aliased/dynamic native calls and native internals; partial lexical parameter keys; no request performed',callSites:calls.length,bridgeFamilies,distinctEndpoints:new Set(calls.map(c=>c.endpoint).filter(Boolean)).size,calls};
fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({callSites:result.callSites,distinctEndpoints:result.distinctEndpoints,sceneV2:calls.filter(c=>c.module==='miot-sdk/service/sceneV2.js'&&c.endpoint).length}));
