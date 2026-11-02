/* 静态 AST 取值；不 eval、不 require 目标 bundle。依赖 acorn。 */
const fs = require('node:fs');
const crypto = require('node:crypto');
const acorn = require(process.env.MIJIA_ACORN_PATH || 'acorn');
const [input, output] = process.argv.slice(2);
if (!input || !output) throw new Error('用法: node extract_bundle.cjs sdk.bundle output.json');
const text = fs.readFileSync(input, 'utf8');
const ast = acorn.parse(text, {ecmaVersion: 'latest', locations: true});
const getName = n => n?.type === 'Identifier' ? n.name : n?.type === 'Literal' ? String(n.value) : n?.type === 'MemberExpression' ? getName(n.object) + '.' + getName(n.property) : '?';
const modules = [];
const isScalar = v => v === null || ['string','number','boolean'].includes(typeof v);
function analyze(call) {
  const [fn, id, deps, pathNode] = call.arguments;
  if (!fn?.body || pathNode?.type !== 'Literal') return;
  const source = pathNode.value;
  if (!/^(miot-sdk\/|node_modules\/mhui-rn\/)/.test(source) || /\.(png|jpg|json)$/.test(source)) return;
  const symbols = new Map();
  const exports = new Map();
  for (const stmt of fn.body.body) {
    if (stmt.type === 'VariableDeclaration') for (const d of stmt.declarations) if (d.id.type === 'Identifier') symbols.set(d.id.name, d.init);
    if (stmt.type === 'ExpressionStatement' && stmt.expression.type === 'AssignmentExpression') {
      const e = stmt.expression;
      if (e.left.type === 'MemberExpression' && getName(e.left.object) === 'exports') exports.set(getName(e.left.property), e.right);
    }
  }
  function val(n, seen=new Set(), depth=0) {
    if (!n || depth > 20) return {$unresolved:'depth-or-missing'};
    if (n.type === 'Literal') return n.value;
    if (n.type === 'Identifier') {
      if (n.name === 'undefined') return {$unresolved:'undefined'};
      if (symbols.has(n.name) && !seen.has(n.name)) return val(symbols.get(n.name), new Set([...seen,n.name]), depth+1);
      return {$ref:n.name};
    }
    if (n.type === 'ObjectExpression') {
      const out = {};
      for (const p of n.properties) if (p.type === 'Property' && !p.method && p.kind === 'init') out[getName(p.key)] = val(p.value,seen,depth+1);
      return out;
    }
    if (n.type === 'ArrayExpression') return n.elements.map(e=>val(e,seen,depth+1));
    if (n.type === 'UnaryExpression' && n.operator === '-') {const x=val(n.argument,seen,depth+1); if(typeof x==='number') return -x;}
    if (n.type === 'MemberExpression') {
      const obj=val(n.object,seen,depth+1), key=getName(n.property);
      if (obj && Object.prototype.hasOwnProperty.call(obj,key)) return obj[key];
      return {$ref:getName(n)};
    }
    if (n.type === 'ConditionalExpression') return {$conditional: {when:val(n.consequent,seen,depth+1),otherwise:val(n.alternate,seen,depth+1)}, $runtime:true};
    if (n.type === 'BinaryExpression') {
      const left=val(n.left,seen,depth+1),right=val(n.right,seen,depth+1);
      if(typeof left==='number' && typeof right==='number') {
        if(n.operator==='+')return left+right; if(n.operator==='-')return left-right; if(n.operator==='*')return left*right; if(n.operator==='/' && right!==0)return left/right;
      }
      return {$operation:n.operator,left,right};
    }
    if (n.type === 'NewExpression' || n.type === 'CallExpression') {
      const callee=n.callee.type === 'SequenceExpression' ? n.callee.expressions.at(-1) : n.callee;
      const name=getName(callee), args=n.arguments.map(x=>val(x,seen,depth+1));
      if(/objectSpread/.test(name) && args.every(x=>x && typeof x==='object' && !Array.isArray(x) && !Object.keys(x).some(k=>k.startsWith('$'))))return Object.assign({},...args);
      if(/DynamicColor/.test(name)) return {$dynamicColor:{light:args[0],dark:args[1]}};
      if(/adjustSize/.test(name)) return {$scale:'adjustSize',designValue:args[0]};
      return {$call:name,arguments:args};
    }
    return {$unresolved:n.type};
  }
  const tokenModule = /(?:styles\/(?:color|radius|space|fonts)|utils\/(?:fonts|colors|sizes)|styles\/themes|resources\/Styles|themeMiHome)/i.test(source);
  const values = {};
  if (tokenModule) for (const [key,expr] of exports) { const v=val(expr); if(!v?.$unresolved) values[key]=v; }
  const metrics = [];
  const apiCalls = [];
  const styleKey=/^(?:.*[Cc]olor|fontSize|fontWeight|fontFamily|lineHeight|letterSpacing|opacity|borderRadius|borderWidth|.*[Rr]adius|padding.*|margin.*|width|height|minWidth|minHeight|maxWidth|maxHeight|elevation|duration|delay|friction|tension|speed|bounciness|damping|stiffness|mass|allowFontScaling|unlimitedHeightEnable|activeOpacity|hitSlop)$/;
  function walk(n, trail=[]) {
    if(!n || typeof n!=='object')return;
    if(n.type==='CallExpression') {
      const callee=getName(n.callee);
      const endpoint=n.arguments.map(x=>val(x)).find(x=>typeof x==='string' && /^\/(?:v\d+\/|miotspec\/|home\/|device\/|scene\/)/.test(x));
      if(endpoint || /MIOT(?:RPC|Host|Device|Service|Spec|File|Bluetooth)\./.test(callee)) {
        const params=n.arguments.find(x=>x.type==='ObjectExpression');
        apiCalls.push({line:n.loc.start.line,callee,...(endpoint?{endpoint}:{}),...(params?{parameterKeys:params.properties.filter(p=>p.type==='Property').map(p=>getName(p.key))}:{})});
      }
    }
    if(n.type==='Property' && !n.method) {
      const key=getName(n.key);
      // Metrics can occur inside functions with shadowing local variables. Resolve literals
      // and color constructors only; keep identifiers symbolic rather than guessing scope.
      if(styleKey.test(key)) {const v=val(n.value,new Set(symbols.keys())); if(!v?.$unresolved)metrics.push({path:[...trail,key].join('.'),line:n.loc.start.line,value:v});}
      walk(n.value,[...trail,key]);return;
    }
    const next=n.type==='VariableDeclarator' ? [...trail,getName(n.id)] : trail;
    for(const [key,v] of Object.entries(n)) if(!['loc','start','end'].includes(key)) {
      if(Array.isArray(v))for(const x of v)walk(x,next);else if(v && typeof v==='object')walk(v,next);
    }
  }
  walk(fn.body);
  modules.push({path:source,id:id.value,startLine:fn.loc.start.line,endLine:fn.loc.end.line, ...(tokenModule?{tokenExports:values}:{}),metrics,apiCalls});
}
for (const stmt of ast.body) {
  if(stmt.type==='ExpressionStatement' && stmt.expression.type==='CallExpression' && getName(stmt.expression.callee)==='__d')analyze(stmt.expression);
}
const result={bundleSha256:crypto.createHash('sha256').update(text).digest('hex'),method:'acorn AST; no target execution; static exports and style candidates, runtime expressions retained as unresolved references',moduleCount:modules.length,metricCount:modules.reduce((a,m)=>a+m.metrics.length,0),modules};
fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({moduleCount:result.moduleCount,metricCount:result.metricCount,tokenModules:modules.filter(m=>m.tokenExports).map(m=>m.path)}));
