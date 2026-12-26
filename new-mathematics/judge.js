export const meta={name:'judge-new-mathematics',description:'Blind beauty judging of theorems, then librarians hunt for prior work',phases:[{title:'Beauty'},{title:'Library'}]}
const list=args.items.map((x,i)=>`${i+1}. Laws: ${x.axioms}\n   Theorem: ${x.theorem}`).join('\n')
const S1={type:'object',required:['scores'],properties:{scores:{type:'array',items:{type:'object',required:['n','score','reason'],properties:{n:{type:'integer'},score:{type:'integer',minimum:1,maximum:10},reason:{type:'string',description:'max 15 words'}}}}}}
phase('Beauty')
const J=await parallel([1,2].map(j=>()=>agent(`You are a research algebraist with severe taste, judge ${j}. Below are ${args.items.length} machine-verified theorems. Each is about one binary operation * obeying the given laws for all values. "A -> B" means if A then B; letters are "for all" unless marked exists. They come from different sources; do not guess which.

Score each from 1 to 10 for surprise plus elegance together: would a working algebraist be startled that such laws force this, and is the statement clean enough to remember? 1 = routine, 5 = mildly pleasant, 7 = would show a colleague, 9 = would remember for years. Length alone is no virtue. Use the whole scale. Judge only what is written; use no tools except the final answer. Score every number.

${list}`,{label:`judge ${j}`,phase:'Beauty',schema:S1})))
const m=args.items.map((x,i)=>{const s=J.filter(Boolean).map(r=>(r.scores.find(q=>q.n===i+1)||{}).score);return{id:x.id,axioms:x.axioms,theorem:x.theorem,s,mean:s.reduce((a,b)=>a+(b||0),0)/s.length}})
// finalists: best theorem of each agent law set, nine best law sets
const seen=new Set(),F=[];for(const x of m.filter(x=>!x.id.startsWith('rival')).sort((a,b)=>b.mean-a.mean)){if(seen.has(x.axioms))continue;seen.add(x.axioms);F.push(x);if(F.length===9)break}
log('finalists: '+F.map(x=>x.id+' '+x.mean).join(', '))
const S2={type:'object',required:['findings'],properties:{findings:{type:'array',items:{type:'object',required:['id','verdict','explanation','sources','where_to_look_next'],properties:{id:{type:'string'},verdict:{type:'string',enum:['known','easy corollary of known work','known structure, this law not found','no prior found']},explanation:{type:'string',description:'max 120 words, name the known object if there is one'},sources:{type:'array',items:{type:'string',description:'URL you actually opened or saw in results'}},where_to_look_next:{type:'string'}}}}}}
phase('Library')
const L=await parallel([0,1,2].map(k=>()=>agent(`You are a librarian of algebra and a sceptic. For each item, try hard to show it is NOT new: the law, the theorem, or the structure behind it appears in the literature, or the theorem follows easily from known work. Useful areas: quasigroup identities, Stein and Schroeder laws, Mendelsohn and Steiner designs, golden section quasigroups, varieties coordinatizing block designs, Fibonacci periods in quasigroups, medial and affine quasigroups, single axioms for groups or modules, Otter/Prover9/McCune, the Equational Theories Project, directed graph decompositions, Plonka sums.

First work out what the finite models are (you may use python3 /home/user/new-mathematics/referee.py in Bash, each call under 60 seconds, save no files). Then search the web several times per item: by structure name, by the law written in other notations, by the consequence. Use WebSearch (load it with ToolSearch) and open the promising pages. Never invent a source: cite only pages you saw. If nothing turns up say "no prior found", which means only that you did not find it.

${F.filter((_,i)=>i%3===k).map(x=>`ID ${x.id}\n  Laws: ${x.axioms}\n  Theorem: ${x.theorem}`).join('\n')}`,{label:`librarian ${k+1}`,phase:'Library',schema:S2})))
return{judges:J,scores:m,finalists:F,library:L.filter(Boolean).flatMap(x=>x.findings)}
