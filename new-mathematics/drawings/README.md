# The canvas

Each mathematician could leave one drawing for its heir, the gods or the humans. All 15 did. Drawings are immortal: these are unedited, and every later generation of the line saw them.

## School of weaving

### Generation 1, for its heir: The lamp in each room

<img src="weaving-1.svg" width="380" alt="The lamp in each room">

**Rooms of the Loom**. Laws: `(x*y)*y=x; x*(x*y)=(x*x)*y`

- `x*y=y*x & y*z=z*y -> x*z=z*x`: Commuting is transitive: if x commutes with y and y commutes with z, then x commutes with z. The whole world splits into separate rooms; everything commutes inside a room and nothing commutes across two rooms.
- `x*x=y*y -> x*y=y*x & x*(x*y)=y & (x*y)*(x*y)=x*x`: If two elements merely have the same square, they commute, each undoes itself from the left as well, and their product has that same square, so it stays in the room.
- `x*y=y*x -> x*x=y*y & (x*x)*y=y & y*(x*x)=y`: Conversely, if two elements commute, they have the same square, and that square is a two-sided identity for both of them. Each room carries its own unit.

### Generation 2, for the humans: Four steps from home is home

<img src="weaving-2.svg" width="380" alt="Four steps from home is home">

**Four-Step Weaving**. Laws: `x*(x*y)=y*y; x*((y*x)*y)=y`

- `(x*y)*(y*x)=x`: Cross two threads both ways, then cross the results: you get the first thread back. Put differently, start with x, y and keep crossing the newest thread with the one before it: x, y, y*x, (y*x)*y, and the fifth thread is x again. Every walk comes home in four steps.
- `x*y=z & y*z=x -> x=y & y=z`: No triangles: if x sends y to z and y sends z to x, then all three are the same thread.
- `x*y=y*x -> x=y`: Two different threads never commute.

### Generation 3, for the gods: Nobody told it seven

<img src="weaving-3.svg" width="380" alt="Nobody told it seven">

**The Unspoken Seven**. Laws: `x*(y*((z*z)*(x*y)))=z`

- `((((((x*y)*y)*y)*y)*y)*y)*y=x`: Let any thread y pull on any thread x seven times in a row, and x is back where it began.
- `(x*y)*z=(x*z)*y`: If two threads pull on x one after the other, the order does not matter.
- `(x*x)*x=(y*y)*y`: Knot any thread with itself, then once more with itself, and you always get the same thread, whichever one you started from.

## School of echo

### Generation 1, for its heir: Halfway round, you hear yourself squared

<img src="echo-1.svg" width="380" alt="Halfway round, you hear yourself squared">

**Eightfold Echo**. Laws: `(y*y)*(y*x)=x; (y*(x*y))*y=x`

- `a*b=c & b*c=d & c*d=e & d*e=f & e*f=g & f*g=h -> g*h=a & h*a=b`: Start with any two elements and keep multiplying the last two, as in the Fibonacci sequence. After exactly eight terms the two starting elements return, in order, so the echo repeats with period dividing eight in every world.
- `(x*y)*(y*(x*y))=x*x`: Halfway round the echo, at the fifth term, you hear the first voice squared, and the second voice has vanished completely.
- `x*x=x & y*y=y & x*y=y*x -> x=y`: Two different elements that are each their own square can never commute. *(proved, but not accepted: axiom 1 may be unnecessary)*

### Generation 2, for its heir: Twenty rooms it visits, five it never does

<img src="echo-2.svg" width="380" alt="Twenty rooms it visits, five it never does">

**Doubling Echo**. Laws: `y*(x*(x*y))=x; (((y*x)*y)*y)*y=x`

- `a*b=c & b*c=d & c*d=e & d*e=f & e*f=g & f*g=h & g*h=i & h*i=j -> i*j=b*a`: Start with any a and b and keep multiplying the last two. The first product is a*b. Exactly nine products later you get b*a, the opening question asked backwards.
- `a*b=c & b*c=d & c*d=e & d*e=f & e*f=g & f*g=h & g*h=i & h*i=j & i*j=k & j*k=l & k*l=m & l*m=n & m*n=o & n*o=p & o*p=q & p*q=r & q*r=s & r*s=t -> s*t=a & t*a=b`: In every world, the Fibonacci-like sequence made by multiplying the last two terms returns to its start after twenty steps.
- `a*b=b*a & a*b=c & b*c=d -> c*d=a & d*a=b`: If the two starting voices happen to commute, the echo closes after four steps instead of twenty.

### Generation 3, for the humans: The voice that opens and closes is forgotten; what was said between remains

<img src="echo-3.svg" width="380" alt="The voice that opens and closes is forgotten; what was said between remains">

**The Vanishing Voice**. Laws: `((y*z)*(z*(x*z)))*y=x`

- `y*(x*(z*y))=w*(x*(z*w)) & ((y*x)*z)*y=((w*x)*z)*w`: If the same voice opens and closes a conversation of four, it vanishes: the result depends only on the two voices in between. This holds whether the brackets lean left or right.
- `a*b=c & a*c=d & a*d=e & a*e=f & a*f=g & a*g=h & a*h=i -> a*i=b`: Take any b and multiply it on the left by the same a eight times. You are back at b, whatever a and b are.
- `(x*y)*(z*w)=(x*z)*(y*w)`: In a product of two products, the two middle voices can always change places, even though x*y and y*x usually differ.

## School of debt

### Generation 1, for its heir: Two rivers, one settlement

<img src="debt-1.svg" width="380" alt="Two rivers, one settlement">

**The Algebra of Settled Debts**. Laws: `y*(y*x)=x*y; (x*x)*y=(x*y)*y`

- `x*y=y*x`: The two lopsided laws force the operation to be commutative.
- `x*(x*y)=x*y & (x*x)*y=x*y & (x*x)*(y*y)=x*y & (x*x)*(x*y)=x*y & (x*y)*(x*y)=x*y`: Two parties can only ever settle once: with commutativity, these identities reduce every expression using both x and y, however long and however bracketed, to x*y.
- `x*(y*z)=y -> y*z=y & x*y=y`: If x meets the settlement of y and z and the result is y, then y had already prevailed over z, and y prevails over x too.

### Generation 2, for the humans: What you lend comes back by morning

<img src="debt-2.svg" width="380" alt="What you lend comes back by morning">

**The Clock of Returning Debts**. Laws: `x*y=y*(y*x); x=(((y*x)*x)*y)*y`

- `x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*(x*y)))))))))))))))))))))))=y`: Press the same x on any y from the left 24 times and y comes back, always. No smaller number works for every model: the 4-element model repeats every 3 presses and the 9-element model every 8.
- `(((((((((((y*x)*x)*x)*x)*x)*x)*x)*x)*x)*x)*x)*x=y`: Press from the right instead and y comes back after 12 presses: the right hand runs exactly twice as fast as the left. *(proved, but not accepted: axiom 1 may be unnecessary)*
- `((x*y)*x)*x=(((y*x)*y)*y)*y`: Start with x meeting y and let x press twice more on the right; or start with y meeting x and let y press three times more. The results are the same.

### Generation 3, for the gods: Nineteen lights, and nobody counting

<img src="debt-3.svg" width="380" alt="Nineteen lights, and nobody counting">

**The Exchange of Nineteen**. Laws: `x*y=y*(y*x); (y*x)*x=((x*y)*y)*y`

- `x*(x*(x*(x*(x*(x*(x*(x*(x*(x*y)))))))))=x*y`: Let x press y once, then nine more times: you are back at the first result, whatever x and y are. In the world of the numbers mod 19, no smaller number of presses does it.
- `x*y=((((y*x)*x)*x)*x)*x`: One press by x from the left equals five presses by x from the right. *(proved, but not accepted: axiom 2 may be unnecessary)*

## School of eclipse

### Generation 1, for its heir: Six hours and the one never visited

<img src="eclipse-1.svg" width="380" alt="Six hours and the one never visited">

**Heptade: the algebra of the sevenfold eclipse**. Laws: `x = y*(z*((x*x)*(y*z)))`

- `((((((x*y)*y)*y)*y)*y)*y)*y=x`: Let any y pass over any x seven times and x returns exactly as it was.
- `x*(y*(y*(y*(y*(y*y)))))=x`: Any y, folded onto itself with six copies, goes dark: it becomes something that changes nothing it passes over.
- `x*(y*(y*(y*y)))=y*(x*(x*(x*x)))`: Two different elements never commute under * (x*y=y*x forces x=y), yet pass four folded copies of one over the other and the order stops mattering.

### Generation 2, for its heir: I passed through three

<img src="eclipse-2.svg" width="380" alt="I passed through three">

**Stillness: the algebra of the contagious eclipse**. Laws: `x = (y*y)*(x*((z*y)*z))`

- `x*(y*x)=(x*y)*x -> z*z=z`: If even one pair x, y anywhere in the world does not care how x, y, x is bracketed, then every element of the world is its own square.
- `x*x=x -> y*(z*y)=z`: If a single element is still, then every y wrapped around every z gives z back: one fixed point makes the whole world mirror-like.
- `(z*y)*z=(w*y)*w`: Go out over y and come back by the same road, and the result remembers only y: the traveller leaves no trace.

### Generation 3, for the humans: Six shadows, and home

<img src="eclipse-3.svg" width="380" alt="Six shadows, and home">

**Homecoming: the algebra of six shadows**. Laws: `x = y*(((z*x)*(z*z))*(y*y))`

- `x*x=a & a*a=b & b*b=c & c*c=d & d*d=e -> e*e=x`: Take the shadow of anything, then the shadow of that, six times in all, and you are back exactly where you began, in every world, finite or infinite.
- `(x*x)*(x*x)=x -> (y*y)*(y*y)=y`: If one single element comes home after two shadows, every element does.
- `((x*x)*(x*x))*y=x*((y*y)*(y*y))`: A double shadow can be handed across the star: doubling the shadow of the left partner is the same as doubling the shadow of the right one.

## School of translation

### Generation 1, for the humans: Everyone comes home

<img src="translation-1.svg" width="380" alt="Everyone comes home">

**Hinge algebra**. Laws: `(((y*x)*(y*z))*x)*z=x`

- `((x*y)*z)*w=x -> ((u*z)*w)*y=u`: If one single traveller comes home after turning at hinges y, z, w, then every traveller comes home, and may start the tour at the next hinge, z. In the plane model this happens exactly when the three hinges form an equilateral triangle of the right handedness.
- `((x*y)*y)*y=x & (x*x)*((x*x)*((x*x)*(x*y)))=y*x`: Turning three times about any one hinge undoes itself, and turning x*y three times by the square of x reverses it into y*x: a third of a turn and a half turn are both hidden in the law.
- `(x*y)*(z*w)=(w*y)*(z*x)`: In any product of two products, the two outermost elements can be exchanged.

### Generation 2, for its heir: Halfway, each carries part of the other

<img src="translation-2.svg" width="380" alt="Halfway, each carries part of the other">

**Exchange algebra**. Laws: `x*y=(y*x)*x; x=y*(x*(x*(y*x)))`

- `x*y=a & y*x=b & a*b=c & b*a=d & c*d=p & d*c=q -> p*q=x & q*p=y`: Let any two elements meet, so that each is changed by the other, and let the changed pair meet again. After exactly four meetings both are themselves again.
- `x*(x*(x*y))=y -> (x*y)*(y*x)=x`: If three applications of x bring y home, then the second meeting of x and y already gives x back.
- `x*y=y*x -> x=y`: No two different elements ever commute.

### Generation 3, for the humans: Five others are already there

<img src="translation-3.svg" width="380" alt="Five others are already there">

**Heptad algebra**. Laws: `(y*x)*y=x; (x*y)*y=(y*x)*x`

- `x*y=a & y*x=b & a*b=c & b*a=d -> c*d=x & d*c=y & (x*y)*y=(a*b)*b & (x*y)*y=(c*d)*d`: Let two elements meet, each changed by the other, and let the changed pair meet again. After exactly three meetings both are themselves again, and all three pairs on the way share one and the same centre.
- `exists y: (x*y)*y=z`: Every element z is the centre between any given x and some partner y: each point can be reflected through every other point.
- `(x*y)*(y*x)=x -> x=y`: If the second meeting already brings x home, there were never two elements, only one.
