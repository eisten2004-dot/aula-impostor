// Ejecutar con node --test test_web.cjs
const test = require('node:test')
const assert = require('node:assert/strict')
const vm = require('node:vm')
const script = require('node:fs').readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
function setup(n,k) {
  function element(){return {children:[],append(...a){this.children.push(...a)},add(){},focus(){},replaceChildren(){this.children=[]}}}
  const fields={}
  const getElementById=id=>fields[id]??=element()
  vm.runInNewContext(script,{document:{getElementById,createElement:element,addEventListener(){}},Option:class{},window:{print(){}}})
  fields.topic.value='Comida · A1'
  getElementById('count').valueAsNumber=n
  getElementById('spies').valueAsNumber=k
  return fields
}
test('Roles, privacidad y ocho palabras sin repetir',()=>{
 for(const [n,k] of [[3,1],[8,1],[12,3],[40,19]]){
  const f=setup(n,k),seen=new Set()
  f.start.onclick()
  for(let r=0;r<8;r++){
   const cards=[]
   for(let i=0;i<n;i++){
    assert.equal(f.secret.textContent,'?')
    f.next.onclick()
    cards.push(f.secret.textContent)
    f.next.onclick()
   }
   assert.equal(cards.filter(x=>x==='IMPOSTOR').length,k)
   f.next.onclick()
   assert.equal(cards.filter(x=>x===f.secret.textContent).length,n-k)
   seen.add(f.secret.textContent)
   f.next.onclick()
  }
  assert.equal(seen.size,8)
 }
})
test('Impresión y validación',()=>{
 const f=setup(8,1)
 f.print.onclick()
 assert.equal(f.paper.children.length,6)
 for(const page of f.paper.children)assert.equal(page.children.length,8)
 for(const [n,k] of [[8,4],[2,1],[8,0],[41,1],[8,1.5]]){
  const bad=setup(n,k)
  bad.start.onclick()
  assert.ok(bad.error.textContent)
 }
})
