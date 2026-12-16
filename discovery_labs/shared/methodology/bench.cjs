'use strict'
const {execFileSync}=require('node:child_process')
const tasks=['router/test.cjs','forge/committee/test.cjs','redtest.cjs','compare.cjs',...require('./registry.json').modules.filter(([d])=>d!=='production').map(([d])=>d+'/test.cjs'),'evaluation/test.cjs','evaluation/committee/test.cjs','evaluation/round3/test.cjs','external.cjs','pilot.cjs']
for(const task of tasks){
 const result=execFileSync(process.execPath,[task],{cwd:__dirname,timeout:20000,encoding:'utf8'})
 console.log(task,result.trim())
}
