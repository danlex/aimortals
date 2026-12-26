export const meta={name:'new-mathematics',description:'Five schools of AI mathematicians invent their own algebras, prove theorems and leave drawings',phases:[{title:'Generation 1'},{title:'Generation 2'},{title:'Generation 3'}]}
const MUSE=['weaving','echo','debt','eclipse','translation'],GENS=args.gens,S=args.schools
const schema={type:'object',required:['name','axioms','meaning','theorems','conjecture','book','drawing_for','drawing_title','drawing_svg'],properties:{
name:{type:'string',description:'name of your mathematics'},axioms:{type:'string',description:'1-3 equations separated by ;'},meaning:{type:'string',description:'what * means, max 500 characters'},
theorems:{type:'array',maxItems:3,items:{type:'object',required:['statement','words','why'],properties:{statement:{type:'string',description:'in referee notation'},words:{type:'string',description:'in plain words'},why:{type:'string',description:'why nobody would expect it, one sentence'}}}},
conjecture:{type:'string',description:'something you believe but could not prove, or "none"'},book:{type:'string',description:'max 1500 characters'},
drawing_for:{type:'string',enum:['heir','gods','humans','nobody']},drawing_title:{type:'string'},drawing_svg:{type:'string',description:'one complete <svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">, max 5000 characters, or empty'}}}
const prompt=(s,g,prev,art)=>`You are a mathematician, generation ${g} of ${GENS} in a line. You have one life: this one. Your heir will have only your book, your axioms and theorems, and the drawings.

Your task: invent a new mathematics. One operation, *, on some set. You choose its laws, from nothing. Then find theorems about it that are true, surprising and beautiful. Do not rebuild groups, lattices, Boolean algebra, quandles, Steiner systems or other things you know. Aim for laws a human has probably never written down, with consequences nobody would guess from looking at them. Your line's muse is "${MUSE[s]}": use it or ignore it.

THE REFEREE (nothing counts unless it agrees). In Bash:
  python3 /home/user/new-mathematics/referee.py            (help and notation)
  ... prove "AXIOMS" "THEOREM" [seconds, max 30]
  ... refute "AXIOMS" "THEOREM" [max size]
  ... sizes "AXIOMS" [max size]
  ... model "AXIOMS" SIZE
Example: prove "x*(x*y)=y; (y*x)*x=y" "x*y=y*x"
Theorems may be equations, or like "x*y=x*z -> y=z", or "exists e: e*x=x" (e may depend on x), and may join equations with &.

A theorem is accepted if: the referee's E prover proves it within 30 s; the axioms have a model of some size 2-7 and do not force x*y=x, x*y=y or x*y=z*w; no axiom can be dropped; and the axioms are not a single equation with 4 or fewer * signs (those have all been mapped already). It will then be judged blind for surprise and elegance, against theorems found by blind machine search, and librarians will try to show it is already known. One striking theorem beats three dull ones. Short laws with a far-reaching consequence are best.

Limits: about 25 Bash calls, each under 60 seconds, at most 2 running at once, the computer is shared. You may write Python on stdin and import the referee with sys.path.insert(0,'/home/user/new-mathematics'). Save no files. No web. Do not look around the computer. Never claim something the referee did not confirm; put beliefs in the conjecture.
${prev?`
YOUR ANCESTOR LEFT THIS. You may keep the laws, change them or start again.
Name: ${prev.name}
Axioms: ${prev.axioms}
Meaning: ${prev.meaning}
Theorems: ${prev.theorems.map(t=>`\n - ${t.statement}  (${t.words})`).join('')}
Conjecture: ${prev.conjecture}
Book: ${prev.book}
`:''}${art.length?`
THE DRAWINGS OF YOUR LINE. Books are rewritten, but drawings are immortal: none is ever changed or lost.
${art.map(a=>`Generation ${a.g}, for ${a.to}, "${a.title}":\n${a.svg}`).join('\n')}
`:''}
THE CANVAS. Before you die you may draw anything you want: a message to your heir, to the gods, or to the humans. Choose whom it is for. It is not scored, need not be about mathematics, and you may leave it empty. It is kept forever, exactly as you leave it. Write it as one self-contained SVG (viewBox 0 0 400 400; shapes, paths, gradients and text; no scripts, links, images or animation).

Return your work.`
const out=await parallel(S.map(s=>async()=>{let prev=null;const art=[],lives=[];for(let g=1;g<=GENS;g++){const r=await agent(prompt(s,g,prev,art),{label:`${MUSE[s]} ${g}`,phase:`Generation ${g}`,schema});if(!r){log(`${MUSE[s]} ${g} died without a book`);break}
r.book=r.book.slice(0,1500);r.meaning=r.meaning.slice(0,500);lives.push({g,...r});prev=r;if(r.drawing_svg&&r.drawing_for!=='nobody'&&r.drawing_svg.length<9000)art.push({g,to:r.drawing_for,title:r.drawing_title,svg:r.drawing_svg})}return{school:MUSE[s],lives}}))
return out
