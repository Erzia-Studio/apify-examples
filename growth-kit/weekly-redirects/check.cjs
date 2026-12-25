const assert = require('node:assert/strict')
const workflow = require('./redirect-regression-slack.json')
const nodes = Object.fromEntries(workflow.nodes.map(n=>[n.name,n.parameters]))
assert.equal(workflow.active,false)
assert.equal(nodes['Monday 09 UTC'].rule.interval[0].expression,'0 9 * * 1')
let data={}, settings, run, result
function execute(name,input){
  const lookup = key=>({first:()=>({json:({'Settings':settings,'Require succeeded run':run,'Compare to durable complete scan':result})[key]})})
  return Function('$input','$','$getWorkflowStaticData',nodes[name].jsCode)(
    {first:()=>({json:input})},lookup,()=>data)[0].json
}
settings=execute('Settings')
assert.equal(settings.mode,'fixture')
assert.deepEqual(execute('Run zero-network demo',settings),require('./expected.json'))
const rows=settings.map.map(m=>({url:m.old_url,status:200,finalUrl:m.expected_url}))
function scan(day,body,ok=true){
  data=JSON.parse(JSON.stringify(data))
  run={id:'week'+day,status:'SUCCEEDED',finishedAt:new Date(Date.UTC(2026,0,day)).toISOString()}
  result=execute('Compare to durable complete scan',{headers:{'x-apify-pagination-total':'2'},body})
  if(result.outcome==='NEW_ISSUES') execute('Require Slack confirmation',{ok})
  return execute('Commit only accepted state',result).outcome
}
assert.equal(scan(5,rows),'SEEDED')
rows[0].finalUrl='https://new.example/wrong'
assert.throws(()=>scan(12,rows,false),/Slack rejected/)
assert.equal(scan(12,rows),'NEW_ISSUES')
assert.equal(scan(19,rows),'QUIET')
for(const bad of [[],rows.slice(1),[{},{}],[rows[0],rows[0]]]) assert.equal(scan(26,bad),'HOLD')
rows[0].finalUrl=settings.map[0].expected_url
assert.equal(scan(26,rows),'RECOVERED')
assert.equal(scan(26,rows),'HOLD')
console.log('Offline code checks passed')
