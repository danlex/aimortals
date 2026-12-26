const fs=require('fs');eval(fs.readFileSync(__dirname+'/world.js','utf8').replace(/^const /gm,'var '))
console.log(JSON.stringify([0,1,2].flatMap(w=>[true,false].map(l=>({w,law:l,T:table(w,l),deck:deck(w),gen:l?lawful(w):null})))))
