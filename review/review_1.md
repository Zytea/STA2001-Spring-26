# STA 2001 Full

# Lecture 1

## Section 1.1 Properties of Probability

### Fundamental Concepts


**Definition [Event]:**

Given a sample space S, an event A is a set that contains part of outcomes in S; that is, $A\subseteq S$.

**Definition [An event A has occurred]:**

When a random experiment is performed, if the outcome of the experiment is in A, then we say that the event A has occurred.


### An Intuitive Definition of Probability

**Problem:**

How to define the probability of an event A, (the chance of A occurring) An intuitive idea:

1. repeat the experiment a number of times, say n times
2. count the number of times that event A actually occurs, N(A)
- $N(A)/n$ is called the relative frequency of event A in n repetitions of the experiment
- The number that $N(A)/n$ goes to as $n\to\infty$ is called the probability of event A and is denoted by $P(A)=\lim_{n\to\infty}N(A)/n$

### Example 1 (Continued)

$$
S=\{1, 2, 3, 4, 5, 6\}, A=\{1, 2\}
$$

Outcome is either 1 or 2 $\Rightarrow$ A occurs Numerical simulation by computer programs shows $N(A)/n\to 1/3$, as $n\to\infty$ Therefore, we have

$$
P(A)=1/3
$$


### Set Theory (Algebra of Sets)

Set theory: fundamental role in probability theory

- Algebra [Reunion of broken parts]: the study of mathematical symbols and the rules for manipulating these symbols.
- Set: a collection of distinct elements
- $\emptyset$: the null or empty set

In the following, let A and B be two sets.

- $A\subseteq B$: A is a subset of B (every element of A is also an element of B).
- $A\cup B$: the union of A and B (set of elements that belong to either A or B).
- $A\cap B$: the intersection of A and B.
- $A'$: the complement of A in S is the set of all elements in S that are not in A.

- $A_1, A_2, \cdots, A_k$ are said to be
1. mutually exclusive if $A_i\cap A_j=\emptyset$, $i\ne j$
2. exhaustive if $A_1\cup A_2\cup\cdots\cup A_k=S$
3. mutually exclusive and exhaustive if 1 & 2 holds.
- Commutative laws:
$$
A\cup B=B\cup A, A\cap B=B\cap A
$$


- Associative Law:
$$
(A\cup B)\cup C=A\cup (B\cup C),\quad (A\cap B)\cap C=A\cap (B\cap C)
$$


- Distributive law: $A\cap (B\cup C)=(A\cap B)\cup (A\cap C) A\cup (B\cap C)=(A\cup B)\cap (A\cup C)$
- De Morgan’s law $(A\cup B)'=A'\cap B'$ , $(A\cap B)'=A'\cup B'$

### Example 1 (Continued)

Recall

$$
S=\{1, 2, 3, 4, 5, 6\}, A=\{1, 2\}
$$

Let

$$
B=\{2, 3, 4\}, C=\{5, 6\}
$$

What is $A\cap B, A\cap (B\cup C)$?


### Definition of Probability (Probability Axioms)

**Definition [Probability]:**

A real-valued, set function P that assigns to each event A, which is a subset of the sample space S, a number P(A), is called the probability of the event A if the following properties are satisfied:

1. $P(A)\ge 0$;
2. $P(S)=1$;
3. if $A_1, A_2, A_3, \cdots$ are countable and mutually exclusive
events

$$
P(A_1\cup A_2\cup\cdots)=P(A_1)+P(A_2)+\cdots
$$

or equivalently,

$$
P(\cup_{i=1}^{\infty} A_i)=\sum_{i=1}^{\infty}P(A_i)
$$


### Probability Axioms

The Kolmogorov axioms are the foundations of probability theory introduced by Andrey Kolmogorov in 1933. Figure: Andrey Kolmogorov (25 April 1903 – 20 October 1987) was a Soviet mathematician who contributed to the mathematics of probability theory, topology, intuitionistic logic, turbulence, classical mechanics, algorithmic information theory and computational complexity.


### Properties of Probability

Property 1: For each event A, $P(A)=1 - P(A')$.

$$
S=A\cup A',\quad A\cap A'=\emptyset
$$

$$
1=P(S)=P(A\cup A')=P(A)+P(A')\Rightarrow P(A)=1-P(A')
$$

Property 2: $P(\emptyset)=0$. By property 1 and take $A'=S$.


Property 3: If events A and B are such that $A\subseteq B$, then $P(A)\le P(B)$

$$
B=B\cup A=(B\cup A)\cap S=(B\cup A)\cap (A'\cup A)=(B\cap A')\cup A
$$

note that

$$
(B\cap A')\cap A=\emptyset,\quad P(B\cap A')\ge 0
$$

$$
P(B)=P((B\cap A')\cup A)=P(B\cap A')+P(A)\ge P(A)
$$


Property 4: For each event A, $P(A)\le 1$.

$$
P(S)=1=P(A\cup A')=P(A)+P(A')\ge P(A)
$$

Property 5: For any two events A and B. $P(A\cup B)=P(A)+P(B)-P(A\cap B)$

$$
A\cup B=(A\cup B)\cap S=(A\cup B)\cap (A\cup A')=A\cup (A'\cap B)
$$

where $A\cap (A'\cap B)=\emptyset$, so

$$
P(A\cup B)=P(A)+P(A'\cap B) \tag{1}
$$

$$
B=B\cap S=B\cap (A\cup A')=(A\cap B)\cup(A'\cap B)
$$

where $(A\cap B)\cap(A'\cap B)=\emptyset$, so

$$
P(B)=P(A\cap B)+P(A'\cap B) \tag{2}
$$

$(1)+(2)\Rightarrow P(A\cup B)=P(A)+P(B)-P(A\cap B)$


### Probability Space*

A probability space is a triple (S, F, P)

1. S: the sample space
2. F is a $\sigma$-algebra on S, a collection of subsets of S, and called
the event space • $S\in F$ • F is closed under complement • F is closed under countable unions

3. $P:F\to[0,1]$ is the probability measure such that
$$
P(A)\ge 0, \quad \forall A\in F, \quad P(S)=1, \quad P(\cup_{i=1}^{\infty} A_i)=\sum_{i=1}^{\infty}P(A_i)
$$

for countable and mutually exclusive $A_1, A_2, \cdots$ Note: This slide is included here for your possible interest but not included in the exam.


# Lecture 2


### Review of the Last Lecture

Key concepts and/or techniques:

- Random experiment, Sample space, Event and An event has occurred
- $P(A)=\lim_{n\to\infty} N(A)/n$
- Set Theory
- Probability function is a function that assigns $P(A)$ to an event A, $A\subseteq S$
1. $P(A)\ge 0$
2. $P(S)=1$
3. $A_1,A_2,\cdots$ are countable and mutually exclusive events
$P(A_1\cup A_2\cup\cdots)=P(A_1)+P(A_2)+\cdots$


## Section 1.2 Method of Enumeration


### Motivation

Why enumeration? For some cases, to define and calculate P(A) can be converted to count the number of outcomes in $A\to$ counting techniques. Assumption 1: S contains m possible outcomes

$$
e_k, k=1, 2, \cdots, m, i.e., S=\{e_1, e_2, \cdots, e_m\}.
$$

Assumption 2: The m outcomes are “equally likely”

$$
P(\{e_k\})=1/m, k=1, \cdots, m.
$$

Extension of rolling die example.

$$
S=\{1, 2, 3, 4, 5, 6\}, P(\{k\})=1/6, k=1, \cdots, 6.
$$


Then

$$
P(A)=N(A)/N(S),
$$

where N(X) is the number of outcomes in $X\subseteq S$.

- It can be verified P(A) is a well-defined probability function that satisfies the probability axioms.
- To calculate $P(A)\Leftrightarrow$ to count the number of elements in A and in S under Assumptions 1 & 2 $\Rightarrow$ links to the counting techniques, e.g., the method of enumeration.

### Counting Techniques

**Problem:**

To develop techniques for counting the number of outcomes associated with the events of random experiments:

- permutation (ordered sampling with or without replacement)
- combination (unordered sampling without replacement)
- distinguishable permutation
- unordered sampling with replacement Assumption: a random experiment can be done by a sequential implementation of two or more sub-experiments.

### Multiplication Principle

**Problem:**

Consider that an experiment E can be done by a sequential implementation of 2 sub-experiments $E_1$ and $E_2$.

$$
\to\text{ Experiment }E_1\to n_1\text{ outcomes}
$$

$$
\to\text{ Experiment }E_2\to n_2\text{ outcomes}
$$

$$
\underbrace{\to\text{ Experiment }E_1\to\text{ Experiment }E_2}_{\text{sequential implementation}}\to n_1n_2\text{ possible outcomes}
$$

### Example 1

E: Test drugs A, B and placebo on rats.

$E_1$: select a rat from the cage which is either male or female, $n_1=2$

$E_2$: for each selected rat either drug A, drug B or placebo, $n_2=3$

$$
\text{In total there are }n_1\cdot n_2=2\times3=6\text{ outcomes.}
$$

Then the outcomes for the experiment are denoted by

$$
\begin{array}{ccc}
(F,A),&(F,B),&(F,P)\\
(M,A),&(M,B),&(M,P)
\end{array}
$$

ordered pair: in total $6=2\times3$


### Permutation of n objects

**Problem:**

Consider that $n$ positions are to be filled with $n$ different objects.

The task can be handled by multiplication principle.

$$
\to\text{ position 1}\to\text{ pos.2}\to\cdots\to\text{ pos.n}
$$

$$
n\qquad n-1\qquad\cdots\qquad 1
$$

$$
\text{in total }n!=n(n-1)\cdots2\cdot1\text{ arrangements }(0!=1)
$$

Definition: each of the n! arrangements of n different objects is called a permutation of n objects


### Permutation of n objects taken r at a time

**Problem:**

Consider that only $r$ positions are to be filled with objects selected from $n$ different objects.

By multiplication principle

$$
\to\text{ pos.1}\to\text{ pos.2}\to\cdots\to\text{ pos.r}\to
$$

$$
n\qquad n-1\qquad\cdots\qquad n-r+1
$$

$$
\text{in total }{}_nP_r=n(n-1)\cdots(n-r+1)=\frac{n!}{(n-r)!}\text{ arrangements.}
$$

Definition: Each of the ${}_nP_r$ arrangements is called a permutation of $n$ objects taken $r$ at a time.


### Example 2

The number of possible 4-English letter words with different letters

$$
{}_{26}P_4=26\times25\times24\times23=\frac{26!}{22!}
$$


### Ordered Sample and Ordered Sampling

**Definition [Ordered sample of size r]:**

If $r$ objects are selected from a set of $n$ different objects and if the order of selection is noted, then the selected set of $r$ objects is called ordered sample of size $r$.

**Definition [Ordered sampling without replacement]:**

Occurs when an object is not replaced after it has been selected (${}_nP_r$).

**Definition [Ordered sampling with replacement]:**

Occurs when an object is selected and then replaced before the next object is selected ($n^r$).


### Example 2 (Revisited)

The number of 4-letter words with different letters

$$
{}_{26}P_4\longrightarrow\text{ ordered sampling without replacement}
$$

The number of 4-letter words which can have the same letters

$$
26^4\longrightarrow\text{ ordered sampling with replacement}
$$


### Unordered Sample and Unordered Sampling

**Definition [Unordered sample of size r]:**

If $r$ objects are selected from a set of $n$ different objects and if the order of selection is NOT noted, then the selected set of $r$ objects is called unordered sample of size $r$.

We are interested in the number of subsets of size $r$, i.e., the number of unordered samples of size $r$, selected from a set of $n$ different objects, when sampling without and with replacement:

- Unordered sampling without replacement (combination)
- Unordered sampling with replacement

### Combination of n objects taken r at a time

Motivation

Sometimes, we are interested in the number of unordered samples of size $r$, selected from a set of $n$ different objects, when sampling without replacement.

Instead to solve the problem in a direct way, we solve the problem in an indirect way and we consider permutation of $n$ objects taken $r$ at a time by multiplication principle.


1. $\to$ pos.1 $\to$ pos.2 $\to\cdots\to$ pos.r $\to {}_nP_r$
2. $\to$ drawing unordered samples of size $r\to X$

permutation of $r$ objects: $r!$

$$
\Rightarrow X\times r!={}_nP_r
\Rightarrow X=\frac{{}_nP_r}{r!}=\frac{n!}{r!(n-r)!}\triangleq {}_nC_r=\binom{n}{r}=\binom{n}{n-r}={}_nC_{n-r}
$$

Definition: Each of the ${}_nC_r$ unordered subsets is called a combination of $n$ objects taken $r$ at a time.


### Example 3

- ${}_5P_2=5\times4$.

Alternatively,

$$
\binom{5}{2}\times2!=\frac{5!}{3!2!}\times2!=5\times4={}_5P_2
$$

- The number of possible 5-card hands drawn from a deck of 52 playing cards is

$$
{}_{52}C_5=\binom{52}{5}
$$

### Distinguishable permutation of objects of two types

Motivation Consider permutation of n objects of two types: r of one type and $(n-r)$ of the other type. Instead to solve the problem in a direct way, we solve the problem in an indirect way and we consider permutation of n different objects by multiplication principle.


### Distinguishable permutation

1. $\to$ pos.1 $\to$ pos.2 $\to\cdots\to$ pos.n $\to n!$
2. $\to$ permutation of n objects of two types $\to X$
   permutation of r objects of one type $\to r!$
   permutation of $(n-r)$ objects of the other type $\to (n-r)!$

$$
n!=X\cdot r!\cdot(n-r)!\Rightarrow X={}_nC_r=\binom{n}{r}
$$

Definition: Each of the ${}_nC_r$ permutations of $n$ objects of two types with $r$ of one type and $(n-r)$ of the other type is called distinguishable permutation.


### Example 4 and a Remark

**Question:**

Flip a coin 10 times and the sequence of heads and tails is observed. What is the number of possible 10 tuples with 4 heads and 6 tails?

The number of possible 10 tuples with 4 heads and 6 tails is $\binom{10}{4}$ because it is a distinguishable permutation of 10 objects of two types: 4 of one type and 6 of the other type.

Remark: The number $\binom{n}{r}$ is often called binomial coefficients, because in binomial expansion

$$
(a+b)^n=(a+b)(a+b)\cdots(a+b)=\sum_{r=0}^{n}\binom{n}{r}a^rb^{n-r}
$$


### Distinguishable permutation of objects of m types

Consider a set of n objects of m types: $n_1$ of one type, $n_2$ of one type, $\cdots$, $n_m$ of one type, where $n_1+n_2+\cdots+n_m=n$. What’s the number of distinguishable permutation of these n objects?


1. permutation of n different objects
   $\to$ pos.1 $\to$ pos.2 $\to\cdots\to$ pos.n $\to n!$

2. permutation of n objects of m types $\to X$
   permutation of $n_1$ objects of type 1 $\to n_1!$
   $\cdots$
   permutation of $n_m$ objects of type m $\to n_m!$

$$
n!=X\cdot n_1!\cdots n_m!\Rightarrow X=\frac{n!}{n_1!\cdots n_m!},
$$

which is sometimes called the multinomial coefficient.


### Unordered Sampling with Replacement, page 24

Motivation Sometimes, we are interested in the number of unordered samples of size r, selected from a set of n different objects, when sampling with replacement. Instead to solve the problem in a direct way, we solve the problem in an indirect way and we convert it to a problem of distinguishable permutation of $n+r-1$ objects of two types with r objects of one type and $n-1$ objects of the other type.


Example We are interested in the number of unordered samples of size 2 selected from the set $A=\{1,2,3\}$, i.e., a set of 3 different objects, when sampling with replacement. Obviously, there are 6 different ways of doing this:

- 1,1
- 1,2
- 1,3
- 2,2
- 2,3
- 3,3

How to get the number 6 without listing all the possibilities?

Example We are interested in the number of unordered samples of size 2 selected from the set $A=\{1,2,3\}$, i.e., a set of 3 different objects, when sampling with replacement. Any of the pairs in the above list can be represented by the number of 1’s (denoted by $x_1$), 2’s (denoted by $x_2$) and 3’s (denoted by $x_3$) it contains.

- 1,1 $\to (x_1,x_2,x_3)=(2,0,0)$
- 1,2 $\to (x_1,x_2,x_3)=(1,1,0)$
- 1,3 $\to (x_1,x_2,x_3)=(1,0,1)$
- 2,2 $\to (x_1,x_2,x_3)=(0,2,0)$
- 2,3 $\to (x_1,x_2,x_3)=(0,1,1)$
- 3,3 $\to (x_1,x_2,x_3)=(0,0,2)$

The number of unordered samples of size 2 selected from a set of 3 different objects when sampling with replacement is equal to the number of solutions to

$$
x_1+x_2+x_3=2,\quad \text{with }x_i\in\{0,1,2\}.
$$


More generally, the number of unordered samples of size r selected from a set of n different objects, say $A=\{a_1,a_2,\cdots,a_n\}$, when sampling with replacement is equal to the number of solutions to

$$
x_1+x_2+\cdots+x_n=r,\quad \text{with }x_i\in\{0,1,\cdots,r\},\quad i=1,\cdots,n,
$$

where $x_i$ is the number of times that the ith object $a_i$ is selected. To count the number of solutions to the above equation, note that for each solution, we can define the following mapping: for any

$$
i=1,\cdots,n,\text{ we replace }x_i\ge 0\text{ by }x_i\text{ vertical lines }|,\text{ that is,}
$$

- $x_i=0$, no vertical line
- $x_i=1$, one vertical line, i.e., |
- $x_i=2$, two vertical lines, i.e., ||
- $x_i=3$, three vertical lines, i.e., |||
- $\cdots$

For example, if $r=6, n=4$, and $x_1=2,x_2=0,x_3=3,x_4=1$, then the equation $2+0+3+1=6$ can be represented by

$$
||++|||+|=||||||.
$$

Therefore, each solution to $x_1+x_2+\cdots+x_n=r$, with $x_i\in\{0,1,\cdots,r\}$, $i=1,\cdots,n$, has unique representation using $r$ vertical lines $|$ and $n-1$ plus signs $+$.

This further implies that the number of unordered samples of size $r$ selected from a set of $n$ different objects when sampling with replacement is the distinguishable permutation of $n+r-1$ objects of two types with $r$ objects of one type and $n-1$ objects of the other type and thus is equal to

$$
\binom{n+r-1}{r}=\binom{n+r-1}{n-1}
$$


### Example 5

**Question:**

A fair 6-sided die is rolled 10 times. How many possible unordered outcomes there?

This question is actually concerned with the number of unordered sample of size $r=10$ selected from a set of $n=6$ different objects when sampling with replacement.

Therefore, there are

$$
\binom{6+10-1}{10}=\binom{15}{10}
$$

possible unordered outcomes.


### Summary

For a set with $n$ distinct elements, we draw $r$ samples from the set in different ways:

| Sampling method | Number |
|---|---:|
| ordered sampling without replacement | ${}_nP_r$ |
| ordered sampling with replacement | $n^r$ |
| unordered sampling without replacement | $\binom{n}{r}$ |
| unordered sampling with replacement | $\binom{n+r-1}{r}$ |

Distinguishable permutation: permutation of $n$ objects of two types with $r$ of one type and $n-r$ of the other type:

$$
\binom{n}{r}
$$


# Lecture 3


### Review of the Last Lecture

Key concepts and/or techniques:

- For random experiments that satisfy

Assumption 1: $S$ contains $m$ possible outcomes

$$
e_k,\quad k=1,2,\cdots,m,\quad \text{i.e.},\quad S=\{e_1,e_2,\cdots,e_m\}.
$$

Assumption 2: The $m$ outcomes are "equally likely"

$$
P(\{e_k\})=\frac{1}{m},\quad k=1,\cdots,m.
$$

Then

$$
P(A)=\frac{N(A)}{N(S)},
$$

where $N(X)$ is the number of outcomes in $X\subseteq S$.


- Revisit enumeration methods by multiplication principle
- Permutation (ordered sampling with or without replacement)
- Combination (unordered sampling without replacement) and distinguishable permutation
- Unordered sampling with replacement

For a set with $n$ distinct elements, we draw $r$ samples from the set in different ways:

| Sampling method | Number |
|---|---:|
| ordered sampling without replacement | ${}_nP_r$ |
| ordered sampling with replacement | $n^r$ |
| unordered sampling without replacement | $\binom{n}{r}$ |
| unordered sampling with replacement | $\binom{n+r-1}{r}$ |

- Distinguishable permutation: permutation of $n$ objects of two types with $r$ of one type and $n-r$ of the other type: $\binom{n}{r}$

## Section 1.3 Conditional Probability


### Motivation Example

Consider a number of tulip bulbs

| | Early(E) | Late(L) | Totals |
|---|---:|---:|---:|
| Red(R) | 5 | 8 | 13 |
| Yellow(Y) | 3 | 4 | 7 |
| Totals | 8 | 12 | 20 |

Experiment 1: Select one bulb randomly.

- Sample space S = {all bulbs}.
- Assumption: all bulbs are “equally likely”.
Consider the event $R=\{\text{the selected bulb is red}\}$, what is $P(R)$?

$$
P(R)=\frac{N(R)}{N(S)}=\frac{13}{20}
$$


Consider a number of tulip bulbs

| | Early(E) | Late(L) | Totals |
|---|---:|---:|---:|
| Red(R) | 5 | 8 | 13 |
| Yellow(Y) | 3 | 4 | 7 |
| Totals | 8 | 12 | 20 |

Experiment 2: Select one bulb from the ones that bloom early.

- Sample space reduces to E = {all bulbs that bloom early}.
- Assumption: all bulbs are “equally likely”.
Consider the event $R=\{\text{the selected bulb is red}\}$, what is the probability of the event $R$, denoted by $P(R|E)$?

$$
P(R|E)=\frac{N(R\cap E)}{N(E)}=\frac{5}{8}
$$

We have defined a new probability function associated with the reduced sample space E.


We study the problem of how to define a new probability function associated with a reduced sample space $E\subseteq S,$ where S is the original sample space.

1. We have defined the probability function associated with the
reduced sample space E directly.

2. We can also define it by linking to the probability function
associated with the original sample space S.


Under the assumptions that

1. S is finite
2. All outcomes are “equally likely”
the above example give us the idea

$$
P(R|E)=\frac{N(R\cap E)}{N(E)}=\frac{N(R\cap E)/N(S)}{N(E)/N(S)}=\frac{P(R\cap E)}{P(E)}
$$

leading to the next definition


### Conditional Probability

**Definition:**

The conditional probability of an event A, given that the event B has occurred, is defined by

$$
P(A|B)=\frac{P(A\cap B)}{P(B)}
$$

provided that $P(B)>0$.

- B is the sample space for P(A|B)
- Independent of Assumptions 1 & 2 on the previous slide.

Conditional probability satisfies the probability axioms

1. $P(A|B)\ge 0$.
2. $P(B|B)=1$.
3. If $A_1,A_2,A_3,\cdots$ are countable and mutually exclusive events,
then

$$
P(A_1\cup A_2\cup\cdots |B)=P(A_1|B)+P(A_2|B)+\cdots
$$


### Example 2

$$
P(A)=0.4,\quad P(B)=0.5,\quad P(A\cap B)=0.3,
$$

$$
P(A|B)=\frac{P(A\cap B)}{P(B)}=\frac{0.3}{0.5}=0.6
$$

$$
P(B|A)=\frac{P(A\cap B)}{P(A)}=\frac{0.3}{0.4}=0.75
$$

Can $P(A|B)>1$ or $P(A|B)<0$?

No, P(A|B) is a probability function.


### Example 3 (Shooting Game)

**Question:**

25 balloons of which, 10 are yellow, 8 red, 7 green.

$$
A=\{\text{the first balloon shot is yellow}\}
$$

$$
B=\{\text{the second balloon shot is yellow}\}
$$

What is the probability that the first two balloons shot are all yellow?

$$
P(A)=\frac{10}{25},\quad P(B|A)=\frac{9}{24}
$$

$$
\Rightarrow P(A\cap B)=P(A)P(B|A)=\frac{10}{25}\cdot\frac{9}{24}
$$


### Multiplication Rule

**Definition:**

The probability that two events, A and B both occur is given by the multiplication rule

$$
P(A\cap B)=P(A)P(B|A),\quad \text{provided }P(A)>0
$$

or by

$$
P(A\cap B)=P(B)P(A|B),\quad \text{provided }P(B)>0
$$


### Example 4

**Question:**

A bowl contains 10 chips in total, 7 blue and 3 red. Drawn 2 chips successively at random and without replacement. What is the probability that the 1st draw is red and the 2nd draw is blue?


blue: 7 red: 3

$$
A=\{\text{1st draw is red}\}
$$

$$
B=\{\text{2nd draw is blue}\}
$$

$$
P(A)=\frac{3}{10},\quad P(B|A)=\frac{7}{9}
$$

$$
P(A\cap B)=P(B|A)\cdot P(A)=\frac{3}{10}\cdot\frac{7}{9}=\frac{7}{30}
$$


### Multiplication Rule for Three Events

**Definition:**

The probability that three events, A, B and C all occur is given by the multiplication rule

$$
P(A\cap B\cap C)=P((A\cap B)\cap C)=P(A\cap B)P(C|A\cap B)
$$

where $P(A\cap B)=P(A)P(B|A)$

$$
\Rightarrow P(A\cap B\cap C)=P(A)P(B|A)P(C|A\cap B)
$$

Induction principle can be used to derive the cases for more than three events.


### Example 5

**Question:**

Roll a pair of 4-sided dice and observe the sum of the dice

$$
A=\{\text{a sum of 3 is rolled}\}
$$

$$
B=\{\text{a sum of 3 or a sum of 5 is rolled}\}
$$

$$
C=\{\text{a sum of 3 is rolled before a sum of 5 is rolled}\}
$$

What are P(A), P(B), P(C)?


Consider P(A) and P(B):

$$
\text{the sample space }S=\{(1,1),(1,2),\cdots,(4,4)\}
$$

$$
P(A)=\frac{N(A)}{N(S)}=\frac{2}{16},\quad P(B)=\frac{N(B)}{N(S)}=\frac{6}{16}
$$

Consider P(C):

- Method 1 [by definition]: A. Figure out the simplified random experiment B. Figure out the corresponding sample space and the event

For A, repeat the experiment of rolling a pair of 4-sided dice and record the sum of dice. For each repetition, we keep rolling the dice till we see either a sum of 3 or a sum of 5. Then we stop because we have an answer to the problem whether a sum of 3 is rolled before a sum of 5 is rolled.


For instance Repetition 1 : 2, 4, 6, 3 Repetition 2 : 8, 6, 7, 4, 5 Repetition 3 : 6, 5 The sums other than 3 and 5 do not matter and we can remove them. Repetition 1: a sum of 3 first Repetition 2: a sum of 5 first Repetition 3: a sum of 5 first The problem reduces to flip a coin (that gives the sum either 3 or 5) and compute the probability that the sum is a 3.


For B, the reduced sample space

$$
S_r=\{(1,2),(2,1),(2,3),(3,2),(1,4),(4,1)\}
$$

give a sum of 3 or 5

$$
P(C)=P(\{\text{roll the pair of dice once and the sum is a 3}\})
$$

$$
=\frac{N(\{\text{roll the pair of dice once and the sum is 3}\})}{N(S_r)}
=\frac{2}{6}
$$


- Method 2 [by conditional probability]:
$$
P(C)=P(A|B)=\frac{P(A\cap B)}{P(B)}=\frac{2/16}{6/16}=\frac{2}{6}
$$

Note that the event “A|B” is the same as event “C”. This is because A. Event C is concerned with the cases where the sum is either a 3 or a 5. ‘B happened” means that the sum is either a 3 or a 5. B. If B happened then A|B is nothing but the event “roll the pair of dice (that gives the sum either 3 or 5) once, and the sum is 3”.


## Section 1.4 Independent Events


### Motivation

Motivation For certain pair of events, the occurrence of one of them does not change the probability of the occurrence of the other.


### Example 1

Experiment: flip a coin twice and observe the sequence of heads and tails.

Sample space: $S=\{HH,HT,TH,TT\}$

Assumption: the four outcomes are "equally likely"

Events:

$$
A=\{\text{heads on the first flip}\}=\{HH,HT\}
$$

$$
B=\{\text{tails on the second flip}\}=\{HT,TT\}
$$

$$
C=\{\text{tails on both flips}\}=\{TT\}
$$


$$
P(A)=\frac{2}{4},\quad P(B)=\frac{2}{4},\quad P(C)=\frac{1}{4}
$$

Given that C has occurred, then

$$
P(B|C)=1
$$

because $C\subset B$ or

$$
\frac{P(B\cap C)}{P(C)}=\frac{P(C)}{P(C)}=1
$$

Given that A has occurred, then

$$
P(B|A)=\frac{P(B\cap A)}{P(A)}=\frac{1/4}{2/4}=\frac{1}{2}=P(B)
$$

Given that B has occurred, then

$$
P(A|B)=1/2=P(A)
$$


So we have

$$
P(B|A)=P(B),\quad\text{and}\quad P(A|B)=P(A)
$$

the occurrence of one of them does not affect the probability of the occurrence of the other. Leading to the definition of independent events.


### Independent Events

**Definition:**

Events A and B are independent if $P(A\cap B)=P(A)P(B)$. Otherwise, events A and B are called dependent events

- When P(A) $\ne$ 0, we have
$$
P(B|A)=P(B)
$$

- When P(B) $\ne$ 0, we have
$$
P(A|B)=P(A)
$$


### Example 2, page 38

**Question:**

A red die and a white die are rolled.

$$
S=\{(1,1),(1,2),\cdots\},\quad N(S)=36
$$

$$
A=\{\text{4 on the red die}\},\quad B=\{\text{sum of dice is odd}\}
$$

Assuming the two dice are fair. Are A and B independent?


A red die and a white die are rolled.

$$
S=\{(1,1),(1,2),\cdots\},\quad N(S)=36
$$

$$
A=\{\text{4 on the red die}\},\quad B=\{\text{sum of dice is odd}\}
$$

Assuming the two dice are fair. Are A and B independent?

$$
P(A)=\frac{6}{36},\quad P(B)=\frac{18}{36},\quad P(A\cap B)=\frac{3}{36}
$$

$$
P(A\cap B)=\frac{3}{36}=P(A)P(B)=\frac{6}{36}\cdot\frac{18}{36}
$$

$\Rightarrow A$ and $B$ are independent.


# Lecture 4


### Review of the Last Lecture

Key concepts and/or techniques:

- Conditional probability of an event A, given that event B has occurred, is defined by
$$
P(A|B)=\frac{P(A\cap B)}{P(B)}
$$

provided that $P(B)>0$. Note: conditional probability is a probability function.

- Multiplication rule: if $P(A) > 0, P(A\cap B)=P(A)P(B|A),$ or
$$
\text{if }P(B)>0,\quad P(A\cap B)=P(B)P(A|B)
$$

- Events A and B are independent if $P(A\cap B)=P(A)P(B)$. The occurrence of one of them does not change the probability of the occurrence of the other.

### Properties of Independent Events

**Theorem 1.4-1:**

A and B are independent, if and only if any pair of the following events are independent (a) A and B’ (b) A’ and B (c) A’ and B’ Proof:

$$
\begin{aligned}
P(A)&=P(A\cap(B\cup B'))\\
&=P((A\cap B)\cup(A\cap B'))\\
&=P(A\cap B)+P(A\cap B')\\
&=P(A)P(B)+P(A\cap B')
\end{aligned}
$$

$$
P(A\cap B')=P(A)(1-P(B))=P(A)P(B')
$$

Note: $P(E)=P(E\cap F)+P(E\cap F')$


### Independent Events

**Definition:**

Events A, B and C are mutually independent if

1. A, B, C are pairwise independent, i.e.,

$$
\begin{cases}
P(A\cap B)=P(A)P(B),\\
P(A\cap C)=P(A)P(C),\\
P(B\cap C)=P(B)P(C).
\end{cases}
$$

2. $P(A\cap B\cap C)=P(A)P(B)P(C)$
- multiplication rule for three independent events.

### Example 3, page 39

An urn contains four balls numbered 1,2,3,4 and we draw one ball randomly from the urn.

$$
A=\{1, 2\}, B=\{1, 3\}, C=\{1, 4\}
$$

Then are A, B, C mutually independent?


$$
P(A)=P(B)=P(C)=\frac{1}{2}
$$

$$
P(A\cap B)=P(\{1\})=\frac{1}{4}=P(A)P(B)
$$

$$
P(A\cap C)=P(\{1\})=\frac{1}{4}=P(A)P(C)
$$

$$
P(B\cap C)=P(\{1\})=\frac{1}{4}=P(B)P(C)
$$

$$
P(A\cap B\cap C)=P(\{1\})=\frac{1}{4}\ne P(A)P(B)P(C)=\frac{1}{8}
$$

So A, B, C are pairwise independent but not mutually independent.


### Properties of Independent Events (Continued)

- Mutual independence can be extended to four or more events: Each pair, triple, quartet of the events are independent and moreover $P(A_1\cap\cdots\cap A_n)=P(A_1) \cdots P(A_n)$
- If A, B, C are mutually independent, then
1. A and $(B\cap C)$ independent,
2. $A'$ and $(B\cap C')$ independent,

3. A and $(B\cup C)$ independent,

4. $A',B',C'$ independent


1 ○A and $(B\cap C)$ independent

$$
P(A\cap(B\cap C))=P(A)P(B)P(C)=P(A)P(B\cap C)
$$

2 ○ $A'$ and $(B\cap C')$ independent,

By Theorem 1.4-1, 2 ○ $\Leftrightarrow A$ and $B\cap C'$ independent, and note that $P(E)=P(E\cap F)+P(E\cap F')$

$$
\begin{aligned}
P(A\cap B\cap C')&=P(A\cap B)-P(A\cap B\cap C)\\
&=P(A)P(B)-P(A)P(B)P(C)\\
&=P(A)P(B)P(C')\\
&=P(A)P(B\cap C')
\end{aligned}
$$


3 ○A and $(B\cup C)$ independent

$$
P(A\cap (B\cup C))=P((A\cap B)\cup (A\cap C))=P(A\cap B)+P(A\cap C) - P((A\cap B)\cap (A\cap C))=P(A)P(B)+P(A)P(C)-P(A)P(B)P(C)=
$$

$$
P(A)(P(B)+P(C)-P(B)P(C))=P(A)P(B\cup C)
$$

4 ○ $A',B',C'$ independent

By Theorem 1.4-1, the pairwise independence is obvious and moreover, from 3 ○ $\Leftrightarrow A'$ and $B'\cap C'$ independent

$$
P(A'\cap(B'\cap C'))=P(A')P(B'\cap C')=P(A')P(B')P(C')
$$


- Many experiments consist of a sequence of n trials. If the outcomes of ith trial, in fact, does not have anything to do with the others, then events such that each is associated with a different trial should be independent in the probability sense. That is, if the event $A_i$ is associated with the ith trial, $i=1,2,\cdots,n$, then $A_1,A_2,\cdots,A_n$ are mutually independent and in particular

$$
P(A_1\cap A_2\cap\cdots\cap A_n)=P(A_1)\cdots P(A_n)
$$

### Example 4, page 40

**Question:**

A fair 6-sided die is rolled six independent times. Let $A_i=\{\text{a match on the }i\text{th roll, i.e., the side }i\text{ is observed on the }i\text{th roll}\}$, $i=1,2,\cdots,6$. Let $B=\{\text{at least one match occur}\}$, what is $P(B)$?

$$
P(B)=1-P(B')
$$

where $B'=\{\text{no matches occur in 6 rolls}\}$

$$
\begin{aligned}
P(B)&=1-P(A'_1\cap A'_2\cdots\cap A'_6)\\
&=1-P(A'_1)P(A'_2)\cdots P(A'_6)\\
&=1-\left(\frac{5}{6}\right)^6
\end{aligned}
$$


## Section 1.5 Bayes’s Theorem


### A Motivation Example

Red: 2                    Red: 1                     Red: 5
White: 4                  White: 2                   White: 4

$B_1$                     $B_2$                       $B_3$

Experiment: Select a bowl first, and then draw a chip from the selected bowl.

Assumption: All chips are “equally likely” and moreover,

$$
P(B_1)=\frac{1}{3},\quad P(B_2)=\frac{1}{6},\quad P(B_3)=\frac{1}{2}.
$$

$P(B_i)$: the probability to select the ith bowl.


Question 1

Let $R=\{\text{draw a red chip}\}$. What is $P(R)$?

$$
\begin{aligned}
P(R)&=P(S\cap R),\quad \text{where }S=\{\text{all chips}\}\\
&=P((B_1\cup B_2\cup B_3)\cap R)\\
&=P((B_1\cap R)\cup (B_2\cap R)\cup (B_3\cap R))\\
&=P(B_1\cap R)+P(B_2\cap R)+P(B_3\cap R)\\
&=P(B_1)P(R|B_1)+P(B_2)P(R|B_2)+P(B_3)P(R|B_3)\\
&=\frac{1}{3}\cdot\frac{2}{6}+\frac{1}{6}\cdot\frac{1}{3}+\frac{1}{2}\cdot\frac{5}{9}=\frac{4}{9}.
\end{aligned}
$$


Question 2 Suppose now that the outcome of the experiment is a red chip but we don’t know from which bowl the chip was drawn. We are interested in

$$
P(B_1|R), P(B_2|R), P(B_3|R)
$$

From the definition of conditional probability, e.g., Consider

$$
P(B_i|R)=\frac{P(B_i\cap R)}{P(R)}=\frac{P(B_i)P(R|B_i)}{P(R)},\quad i=1,2,3.
$$

$$
P(B_1|R)=\frac{1}{4},\quad P(B_2|R)=\frac{1}{8},\quad P(B_3|R)=\frac{5}{8}
$$


### Bayes’ Theorem

Assume that

1. $S$ is a sample space, and $B_1,B_2,\cdots,B_m$ are mutually exclusive and exhaustive w.r.t the sample space $S$.

2. the prior probabilities of $B_i$ is positive, i.e.,
$$
P(B_i)>0,\quad i=1,\cdots,m.
$$

Then we have


(a) For any event $A$,

$$
P(A)=\sum_{i=1}^{m} P(A\cap B_i)=\sum_{i=1}^{m} P(B_i)P(A|B_i)
$$

$\to$ law of total probability

(b) If $P(A)>0$, then

$$
P(B_k|A)=\frac{P(B_k\cap A)}{P(A)},\quad k=1,\cdots,m
$$

$$
P(B_k|A)=\frac{P(B_k)P(A|B_k)}{\sum_{i=1}^{m}P(B_i)P(A|B_i)}\to\text{ Bayes' rule}
$$


$P(B_k)\to$ prior probability

$P(A|B_k)\to$ likelihood of $B_k$, A is called a data

$P(B_k|A)\to$ posterior probability


### Example 2, page 45

A Pap smear is a screening test used to detect cervical cancer. Let

- $C^+=\{\text{a woman has cervical cancer}\}$,
  $C^-=\{\text{a woman does not have cervical cancer}\}$
- $T^+=\{\text{the test is positive}\}$, $T^-=\{\text{the test is negative}\}$
- false negative probability $P(T^-|C^+)=0.16$
- false positive probability $P(T^+|C^-)=0.10$
- cervical cancer probability $P(C^+)=0.00008$

Question: What is $P(C^+|T^+)$?

$$
\begin{aligned}
P(C^+|T^+)
&=\frac{P(C^+\cap T^+)}{P(T^+)}
=\frac{P(C^+)P(T^+|C^+)}{P(T^+\cap C^+)+P(T^+\cap C^-)}\\
&=\frac{P(C^+)P(T^+|C^+)}{P(C^+)P(T^+|C^+)+P(C^-)P(T^+|C^-)}\\
&=\frac{(0.00008)(0.84)}{(0.00008)(0.84)+(0.99992)(0.10)}
=0.000672
\end{aligned}
$$


### Thomas Bayes

Thomas Bayes is known for formulating a specific case of the theorem that bears his name: Bayes’ theorem. Figure: Thomas Bayes (1701 – 1761) was an English statistician, philosopher and Presbyterian minister.


### Pierre-Simon Laplace

However, it was Pierre-Simon Laplace (1749–1827) who introduced what is now called Bayes’ theorem, and the Bayesian was in fact pioneered and popularised by Pierre-Simon Laplace. Figure: Pierre-Simon Laplace (1749–1827) was a French scholar and polymath whose work was important to the development of engineering, mathematics, statistics, physics, astronomy, and philosophy.


# Lecture 5


### Review of the Last Lecture

Key concepts and/or techniques:

- (Mutually) Independent Events:
- A and B are independent, if and only if any pair of the following events are independent (a) A and B’ (b) A’ and B (c) A’ and B’
- A, B, C are independent, if
1. pairwise independent
2. $P(A\cap B\cap C)=P(A)P(B)P(C)$
Many properties hold.


Key concepts and/or techniques:

- Bayes’ Theorem

(a) For any event $A$,
$$
P(A)=\sum_{i=1}^{m} P(A\cap B_i)=\sum_{i=1}^{m} P(B_i)P(A|B_i)
$$

$\to$ Law of total probability

(b) If $P(A)>0$, then

$$
P(B_k|A)=\frac{P(B_k\cap A)}{P(A)},\quad k=1,\cdots,m
$$

$$
P(B_k|A)=\frac{P(B_k)P(A|B_k)}{\sum_{i=1}^{m}P(B_i)P(A|B_i)}\to\text{ Bayes' rule}
$$


## Chapter 2 Discrete Distribution


## Section 2.1 Random Variable of the Discrete Type


### Motivations

1. Flip a coin.
2. Select a color from 256 colors.

original sample space                         new and numeric sample space

$$
S=\{H,T\}\leftrightarrow \bar S=\{1,0\}
$$

$$
S=\{R,G,\cdots,B\}\leftrightarrow \bar S=\{1,2,\cdots,256\}
$$

nonnumeric                                    numeric

There are other motivations ...


### Random Variable (RV)

**Definition [Random Variable]:**

Given a random experiment with sample space $S$, a function $X:S\to \bar S\subseteq R$ that assign one real number $X(s)=x$ to each $s\in S$ is called a Random Variable (RV).

- $\bar S$ denote the range of $X$: $\bar S=\{x|X(s)=x,\ s\in S\}$.

### Understand a RV

**Question:**

What’s the relation between $S$ and $X$? What’s the relation between $S$ and $\bar S$?

$$
X:S\to \bar S
$$

- RV defines a new random experiment with a numeric sample space $\bar S$
- If $X$ is one to one, then old random experiment with $S\Leftrightarrow$ new random experiment with $\bar S$
- If $X$ is not one to one, then old random experiment with $S\nLeftrightarrow$ new random experiment with $\bar S$ (example will be given later)
- Repeat the new random experiment is now to generate a number “randomly” from $\bar S$

### Example 1

The old random experiment is to roll a die with $a,b,c,d,e,f$ on each side of the die with sample space $S=\{a,b,c,d,e,f\}$

1. define a RV: $X(a)=1,\cdots,X(f)=6$
$$
X:S=\{a,b,c,d,e,f\}\to \bar S=\{1,2,3,4,5,6\}
$$

the new random experiment is to roll a die with 1, 2, 3, 4, 5, 6 on each side of the die

2. the old random experiment with sample space $S\Longleftrightarrow$ the new random experiment with numeric sample space $\bar S$

3. repeat the new random experiment is to generate a number
$$
\text{“randomly” from }\bar S=\{1,2,3,4,5,6\}
$$


### Some Conventions

- uppercase letters, e.g. X,Y,Z $\to$ RVs
- lowercase letters, e.g. x,y,z $\to$ the numeric values that RV X,Y,Z can take, respectively

For a given random experiment, two probability functions are involved through $X:S\to \bar S$,
- $P_S(\cdot)$: the probability function associated with $S$
- $P(\cdot)$: the probability function associated with $\bar S$

For any $x\in \bar S$,
$$
P(X=x)\triangleq P(\{X=x\})=P_S(\{s|X(s)=x,\ s\in S\})
$$

$$
P(X\in A)\triangleq P(\{X\in A\})=P_S(\{s|X(s)\in A,\ s\in S\})
$$


### Example 1, continued

The old random experiment is to roll a die with $a,b,c,d,e,f$ on each side of the die with sample space $S=\{a,b,c,d,e,f\}$

1. define a RV: $X(a)=1,\cdots,X(f)=6$
$$
X:S=\{a,b,c,d,e,f\}\to \bar S=\{1,2,3,4,5,6\}
$$

the new random experiment is to roll a die with 1, 2, 3, 4, 5, 6 on each side of the die

2. the old random experiment with sample space $S\Longleftrightarrow$ the new random experiment with numeric sample space $\bar S$

3. repeat the new random experiment is to generate a number
$$
\text{randomly from }\bar S=\{1,2,3,4,5,6\}
$$

4. Let $x=1$ and $A=\{1,2\}$
$$
P(X=1)\triangleq P(\{X=1\})=P_S(\{s|X(s)=1,\ s\in S\})=P_S(\{a\})
$$

$$
P(X\in A)\triangleq P(\{X\in A\})=P_S(\{s|X(s)\in A,\ s\in S\})=P_S(\{a,b\})
$$


### Discrete Random Variable

**Definition:**

Recall that $\bar S$ denote the range of $X$: $\bar S=\{x|X(s)=x,\ s\in S\}$. A RV $X$ is said to be discrete if its range $\bar S$ is finite or countably infinite.


### Example 1, continued

The old random experiment is to roll a die with $a,b,c,d,e,f$ on each side of the die with sample space $S=\{a,b,c,d,e,f\}$

1. define a RV: $X(a)=1,\cdots,X(f)=6$
$$
X:S=\{a,b,c,d,e,f\}\to \bar S=\{1,2,3,4,5,6\}
$$

2. $X$ is discrete, because $\bar S$ is finite, i.e., it contains a finite number of outcomes.

Remark: When computing $P(X\in A)$, it is obviously inconvenient

$$
\text{to compute as follows }P(X\in A)=P_S(\{s|X(s)\in A,\ s\in S\}).
$$

To address this issue, we introduce a new concept that is irrespective of the specific context of the original random experiment.


### Probability Mass Function (pmf)

**Definition:**

Suppose that $X$ is a RV with range $\bar S$. Then a function $f(x):\bar S\to(0,1]$ is called pmf, if

1. $f(x)>0,\ x\in \bar S$.

2. $\sum_{x\in \bar S}f(x)=1$.

3. $P(X\in A)=\sum_{x\in A}f(x),\ A\subseteq \bar S$, which defines the probability function for an event $A$.

$$
\text{In particular, taking }A=\{x\}\text{ yields the probability of }X=x,\text{ i.e., }P(X=x)=f(x)
$$


We often extend the domain of $f(x)$ from $\bar S$ to $R$ and let

$$
f(x)=0,\quad x\notin \bar S.
$$

In this case, $\bar S$ is called the support of $f(x)$.

**Definition:**

Suppose that $X$ is a RV with range $\bar S$. Then a function $f(x):R\to[0,1]$ is called pmf, if

1. $f(x)\ge 0,\ x\in R$.

2. $\sum_{x\in \bar S}f(x)=1$.

3. $P(X\in A)=\sum_{x\in A}f(x),\ A\subseteq \bar S$.


### Example 1, continued

The old random experiment is to roll a die with $a,b,c,d,e,f$ on each side of the die with sample space $S=\{a,b,c,d,e,f\}$

1. define a RV: $X(a)=1,\cdots,X(f)=6$
$$
X:S=\{a,b,c,d,e,f\}\to \bar S=\{1,2,3,4,5,6\}
$$

2. $X$ is discrete, because $\bar S$ is finite, i.e., it contains a finite number of outcomes

3. pmf $f(x)=\frac{1}{6}$, $x\in \bar S$, and $f(x)=0$, $x\notin \bar S$


### Uniform Distribution

**Definition [uniform distribution]:**

A RV $X$ is said to have a uniform distribution if

$$
f(x)=\text{constant for }x\in \bar S
$$


### Example 2

Question: Roll a fair four-sided die twice and let $X$ be the maximum of the two outcomes. Find the pmf of $X$, $f(x)$.

1. The sample space $S$ for rolling a fair four-sided die twice is
$$
S=\{(d_1,d_2)|d_1=1,2,3,4;\ d_2=1,2,3,4\}
$$

2. For any $s=(d_1,d_2)\in S$, $X(s)=\max\{d_1,d_2\}$. Clearly, this RV is not one-to-one! and the range of $X$, i.e., $\bar S=\{1,2,3,4\}$

3. To find $f(x)$, the pmf of $X$, is to find the value of
$$
\begin{aligned}
&f(x)=P(X=x)\text{ for }x\in \bar S,\text{ i.e., }x=1,2,3,4:\\
&f(1)=P(X=1)=P_S(\{(1,1)\})=\frac{1}{16},\\
&f(2)=P(X=2)=P_S(\{(1,2),(2,1),(2,2)\})=\frac{3}{16},\\
&f(3)=P(X=3)=P_S(\{(1,3),(3,1),(2,3),(3,2),(3,3)\})=\frac{5}{16},\\
&f(4)=P(X=4)=P_S(\{(1,4),(4,1),(2,4),(4,2),(3,4),(4,3),(4,4)\})=\frac{7}{16}.
\end{aligned}
$$


### Line Graph and Probability Histogram

**Definition [Line Graph]:**

A line graph of the pmf $f(x):\bar S\to(0,1]$ of a RV $X$ is a graph having a vertical line segment drawn from $(x,0)$ to $(x,f(x))$ at each $x\in \bar S$

**Definition [Probability Histogram]:**

If a RV $X$ with range $\bar S$ that only contains integers, then a probability histogram of the pmf $f(x):\bar S\to(0,1]$ is a graph having a rectangle of height $f(x)$ and a base of length 1, centered at $x$, for each $x\in \bar S$.


### Example 2, continued


### Cumulative Distribution Function (cdf)

**Definition [cdf]:**

The function $F(x):R\to[0,1]$:

$$
F(x)=P(X\le x)
$$

is called the cumulative distribution function (cdf).

1. F(x) is nondecreasing and moreover,

$$
P(X\le x)=\sum_{x'\le x,\ x'\in \bar S}f(x')
$$

2. relation between the probability function and the cdf
$$
P(a < X\le b)=F(b) - F(a)
$$


### Example 1, continued

The old random experiment is to roll a die with $a,b,c,d,e,f$ on each side of the die with sample space $S=\{a,b,c,d,e,f\}$

1. define a RV: $X(a)=1,\cdots,X(f)=6$
$$
X:S=\{a,b,c,d,e,f\}\to \bar S=\{1,2,3,4,5,6\}
$$

2. $X$ is discrete, because $\bar S$ is finite, i.e., it contains a finite number of outcomes

3. pmf $f(x)=\frac{1}{6}$, $x\in \bar S$, and $f(x)=0$, $x\notin \bar S$

4. cdf
$$
F(x)=P(X\le x)=\sum_{x'\le x,\ x'\in \bar S}f(x')
$$

$$
F(x)=
\begin{cases}
0, & x<1,\\
\frac{k}{6}, & k\le x<k+1,\quad k=1,2,3,4,5,\\
1, & x\ge 6.
\end{cases}
$$


## Section 2.2 Mathematical Expectation


### Motivation

We will learn many probability distributions, it is important to introduce concepts to summarize their key characteristics.

- Mean
- Variance
- Moments
- Moment generating function

### Motivation Example

An enterprising man proposes a game: let the player throw a die and then the player receives payment as follows:

$$
A=\{1,2,3\}\to 1\text{ dollar}
$$

$$
B=\{4,5\}\to 2\text{ dollars}
$$

$$
C=\{6\}\to 3\text{ dollars}
$$


1. This defines explicitly a RV $X:S\to\bar S$, where
$$
S=\{1,2,3,4,5,6\}\quad\text{and}\quad \bar S=\{1,2,3\}.
$$

$$
\text{for }s\in A=\{1,2,3\},\quad X(s)=1
$$

$$
\text{for }s\in B=\{4,5\},\quad X(s)=2
$$

$$
\text{for }s\in C=\{6\},\quad X(s)=3
$$

The RV $X$ represents the payment the player receives and is NOT one-to-one!


### Motivation Example, continued

2. The RV $X$ is discrete.
3. pmf of $X$:
$$
f:\bar S\to(0,1],\quad \bar S=\{1,2,3\}
$$

$$
f(x)=\frac{4-x}{6},\quad x=1,2,3.
$$


**Question:**

The man charges the player 2 dollars for each play. Can the man make profit if the game is repeated for a large number of times?


4. payment of

$$
\left\{\begin{array}{c}
1\\
2\\
3
\end{array}\right\}
\text{ occur }
\left\{\begin{array}{c}
\frac{3}{6}\\
\frac{2}{6}\\
\frac{1}{6}
\end{array}\right\}
\text{ of the times.}
$$

5. average payment is

$$
1\cdot\frac{3}{6}+2\cdot\frac{2}{6}+3\cdot\frac{1}{6}=\frac{10}{6}=\frac{5}{3}
$$

so the man can earn $2-\frac{5}{3}=\frac{1}{3}$ per play on average


### Mathematical Expectation

More generally, we are interested in the average value of a function of $X$, say $g(X)$.

**Definition [Mathematical Expectation]:**

Assume $X$ is a discrete RV with range $\bar S$ and $f(x)$ is its pmf. If $\sum_{x\in \bar S}g(x)f(x)$ exists, then it’s called the mathematical expectation of $g(X)$ and is denoted by

$$
E[g(X)]=\sum_{x\in \bar S}g(x)f(x)
$$


### Motivation Example, revisited

4. payment of

$$
\left\{\begin{array}{c}
1\\
2\\
3
\end{array}\right\}
\text{ occur }
\left\{\begin{array}{c}
\frac{3}{6}\\
\frac{2}{6}\\
\frac{1}{6}
\end{array}\right\}
\text{ of the times.}
$$

5. average payment is

$$
1\cdot\frac{3}{6}+2\cdot\frac{2}{6}+3\cdot\frac{1}{6}=\frac{10}{6}=\frac{5}{3}
$$

so the man can earn $2-\frac{5}{3}=\frac{1}{3}$ per play on average

6. Formally, the average payment is given by
$$
E(X)=\sum_{x\in \bar S}xf(x)=1\cdot\frac{3}{6}+2\cdot\frac{2}{6}+3\cdot\frac{1}{6}=\frac{10}{6}=\frac{5}{3}
$$


# Lecture 7


### Review of the Last Lecture

Key concepts and/or techniques:

- Mathematical Expectation:
**Definition [Mathematical Expectation]:**

Assume that $X$ is a discrete RV with range $\bar S$ and $f(x)$ is its pmf. If $\sum_{x\in \bar S}g(x)f(x)$ exists, then it’s called the mathematical expectation of $g(X)$ and is denoted by

$$
E[g(X)]=\sum_{x\in \bar S}g(x)f(x)
$$

Property[Mathematical Expectation] Mathematical expectation is a linear operator, i.e.,

$$
E[c_1g_1(X)+c_2g_2(X)]=c_1E[g_1(X)]+c_2E[g_2(X)]
$$


**Definition [Special mathematical expectation]:**

$$
E[g(X)]=\sum_{x\in \bar S}g(x)f(x)
$$

$$
g(X)=X\to \text{Mean},\quad (X-E[X])^2\to \text{Variance}
$$

$$
X^r\to \text{Moment},\quad e^{tX},\ \text{for }|t|<h,\to \text{Mgf}: M(t)
$$

$$
M(0)=1,\quad M'(0)=E[X],\quad M''(0)=E[X^2]
$$


## 2.4 Binomial Distribution

Starting from this section, we will study some typical random phenomena/experiments and corresponding distributions, which are described by RV

1. description of the random phenomena/experiments
2. pmf (probability function), cdf
3. mathematical expectations, e.g., mean, variance, mgf

### Bernoulli Experiment

Description: The outcomes can be classified in one of two mutually exclusive and exhaustive ways, say either success or failure female or male life or death


Description: The outcomes can be classified in one of two mutually exclusive and exhaustive ways, say either success or failure female or male life or death


### Bernoulli Distribution

Let $X$ be a RV associated with a Bernoulli experiment with the probability of success $p$.

- RV: $X:S\to \bar S$, where $S=\{\text{success},\text{failure}\}$.
$$
\text{Define }X(\text{success})=1,\quad X(\text{failure})=0,\quad\text{and thus }\bar S=\{0,1\}
$$

- pmf of $X$: $f(x):\bar S\to(0,1]$
$$
f(x)=p^x(1-p)^{1-x},\quad x\in \bar S
$$

Then we say $X$ has a Bernoulli distribution with probability of success $p$.


Mathematical expectations:

1. E[X]
2. Var[X]
3. $M(t)=E[e^{tX}]$

Mathematical expectations:

1. $E[X]$

$$
E[X]=\sum_{x\in \bar S}xf(x)=0\cdot(1-p)+1\cdot p=p
$$

2. $Var[X]$

$$
Var[X]=E[(X-E[X])^2]=\sum_{x\in \bar S}(x-p)^2f(x)=p^2(1-p)+(1-p)^2p=(1-p)p
$$

3. Mgf:

$$
M(t)=E[e^{tX}]=e^t\cdot p+(1-p),\quad t\in(-\infty,\infty)
$$

### Bernoulli Trials

If a Bernoulli experiment is performed n times

1. independently, i.e., all trials are independent
2. the probability of success, say p, remains the same from
trial to trial. then these n repetitions of the Bernoulli experiment is called n Bernoulli trials.


### Example 1

For a lottery, the probability of winning is 0.001. If you buy the lottery for 10 successive days, that corresponds to 10 Bernoulli trials with the probability of success p = 0.001.


### Random sample of size n from a Bernoulli

distribution

In a sequence of $n$ Bernoulli trials, let $X_i$ denote the Bernoulli RV associated with the $i$th trial. An observed sequence of $n$ Bernoulli trials will be $n$-tuple of zeros and ones, which is called a random sample of size $n$ from a Bernoulli distribution.


### Example 2, page 74

Lottery ticket and 20% are winners. Assuming independence between purchasing different tickets. If 5 tickets are purchased and the observed sequence is (0, 0, 0, 1, 0) (a random sample of size 5), what is probability of this sample?


Recall that if all trials are independent and let $A_i$ be the event associated with the $i$th trial. Then $A_1,A_2,\cdots,A_n$ are independent and thus

$$
P(A_1\cap A_2\cap\cdots\cap A_n)=\prod_{i=1}^{n}P(A_i)
$$

Therefore, the probability is $0.2(0.8)^4$ according to multiplication principle for independent events.


### Binomial Distribution

We are interested in the number of successes in n Bernoulli trials. The order of the occurrences is not considered. Let $X$ be the number of successes in n Bernoulli trials with its

$$
\text{range }\bar S=\{0,1,2,\cdots,n\}.\text{ Find the pmf of }X.
$$

1. A Bernoulli (success-failure) experiment is performed n times.
2. The $n$ trials are independent and thus $A_1,A_2,\cdots,A_n$ are independent and then

$$
P(A_1\cap A_2\cap\cdots\cap A_n)=\prod_{i=1}^{n}P(A_i),
$$

where $A_i$ is the event associated with $i$th trial.

3. The probability of success for each trial is p.

4. If $x\in \bar S$ successes occur, the number of ways of selecting
$x$ successes in $n$ Bernoulli trials is $\binom{n}{x}=\frac{n!}{x!(n-x)!}$.

5. Since Bernoulli trials are independent, the probability of each
way is $p^x(1-p)^{n-x}$.

6. Finally, we have
$$
f(x)=P(X=x)=\binom{n}{x}p^x(1-p)^{n-x},\quad x=0,1,\cdots,n
$$


**Definition [Binomial distribution]:**

A RV $X$ is said to have a binomial distribution, if the range

$$
\bar S=\{0,1,\cdots,n\}
$$

and the pmf

$$
f(x)=\binom{n}{x}p^x(1-p)^{n-x},\quad x=0,1,\cdots,n
$$

and denoted by $X\sim b(n,p)$, where the constants $n,p$ are parameters of the distribution. It is called the binomial distribution because of its connection with binomial expansion

$$
(a+b)^n=\sum_{x=0}^{n}\binom{n}{x}a^xb^{n-x}
$$

$$
\text{with }a=p,\quad b=1-p
$$


### Example 2 [revisited]

If X is the number of winning tickets among 5 tickets that are purchased. What is the probability of purchasing 2 winning tickets?

$$
X\sim b(5,0.2),\quad f(2)=P(X=2)=\binom{5}{2}(0.2)^2(0.8)^3.
$$


### Mgf of Binomial Distribution

Let $X\sim b(n, p)$. Then by definition,

$$
M(t)=E[e^{tX}]=\sum_{x=0}^{n}e^{tx}\binom{n}{x}p^x(1-p)^{n-x}
$$

$$
=\sum_{x=0}^{n}\binom{n}{x}(pe^t)^x(1-p)^{n-x}=[(1-p)+pe^t]^n,\quad -\infty<t<\infty
$$

From the expansion of

$$
(a+b)^n=\sum_{x=0}^{n}\binom{n}{x}a^xb^{n-x}
$$

with $a=pe^t$, $b=1-p$


**Question:**

What is the use of mgf?

$$
M'(t)=n[(1-p)+pe^t]^{n-1}pe^t\Rightarrow M'(0)=E[X]=np
$$

$$
M''(t)=n(n-1)[(1-p)+pe^t]^{n-2}p^2e^{2t}+n[(1-p)+pe^t]^{n-1}pe^t
$$

$$
M''(0)=E[X^2]=n(n-1)p^2+np
$$

$$
Var[X]=E[X^2]-(E[X])^2=n^2p^2-np^2+np-n^2p^2=np(1-p)
$$

By the way, when $n=1$ in $b(n,p)$, the binomial distribution reduces to Bernoulli distribution denoted by $b(1,p)$.


### cdf of Binomial Distribution

$$
F(x)=P(X\le x)=\sum_{y\in\{X\le x\}}f(y)=\sum_{y=0}^{[x]}\binom{n}{y}p^y(1-p)^{n-y},
$$

where $x\in (-\infty, \infty)$ and [x] is the largest integer $\le x$.


### Example 3

A kind of chicken are raised for laying eggs. Let p = 0.5 be the probability that the newly hacked chick is a female. Assuming independence, let X be the number of female chicken out of 10 newly hatched chicks selected at random. $P(X\le 5)$?

$$
P(X=6)? P(X\ge 6)?
$$


Then $X\sim b(10,0.5)$

$$
P(X\le 5)=\sum_{x=0}^{5}\binom{10}{x}0.5^x0.5^{10-x}
$$

$$
P(X=6)=\binom{10}{6}0.5^6\cdot 0.5^4
$$

$$
P(X\ge 6)=1-P(X\le 5)
$$


# Lecture 8


### Review of the Last Lecture

Key concepts and/or techniques:

- Binomial distribution: We are interested in the number of successes in n Bernoulli trials.
**Definition [Binomial distribution]:**

A RV X is said to have a binomial distribution with n Bernoulli trials and the probability of success p, if the

$$
\text{range space }S=\{0,1,\cdots,n\}\text{ and the pmf }f(x)\text{ is in the form of}
$$

$$
f(x)=\binom{n}{x}p^x(1-p)^{n-x},\quad x=0,1,\cdots,n.
$$

We can simply denote it by $X\sim b(n, p)$.


## Section 2.5 Negative Binomial Distribution


### Negative Binomial Distribution

Description: We are interested in the number of Bernoulli trials until exactly r successes occur, where r is a fixed positive integer.

Define a RV X to denote the trial number at which the rth success is observed. Then X has the range $S=\{r,r+1,\cdots\}$.

Let f (x) denote the pmf of X. Then recall f (x) = P(X = x)


$$
f(x)=P(\{\text{at the }x\text{th trial, the }r\text{th success is observed}\})
$$

$$
=P(\underbrace{\{\text{for the first }x-1\text{ trials, }r-1\text{ success have been observed}\}}_{A}
\cap
\underbrace{\{\text{at the }x\text{th trial, the outcome is a success}\}}_{B})
$$

$$
=P(A\cap B)=P(A)P(B)
$$

(because A and B are independent)

$$
P(A)=\binom{x-1}{r-1}p^{r-1}(1-p)^{x-r},\quad P(B)=p
$$

Therefore

$$
f(x)=\binom{x-1}{r-1}p^r(1-p)^{x-r},\quad x=r,r+1,\cdots
$$


**Definition [Negative Binomial Distribution]:**

A RV X is said to have a negative binomial distribution with the probability of success p and the number of successes r

$$
we are interested in, if the range S=\{r, r+1, \cdots \} and the
$$

pmf f (x) is in the form of

$$
f(x)=\binom{x-1}{r-1}p^r(1-p)^{x-r},\quad x=r,r+1,\cdots.
$$

This distribution gets its name due to the negative binomial series

$$
(1-w)^{-r}=\sum_{x=r}^{\infty}\binom{x-1}{r-1}w^{x-r},\quad |w|<1
$$


### Geometric Distribution

**Definition [Geometric Distribution]:**

A RV X is said to have a geometric distribution with the

$$
probability of success p, if the range S=\{1, 2, \cdots \} and the
$$

pmf f (x) is in the form of

$$
f(x)=p(1-p)^{x-1},\quad x=1,2,\cdots.
$$

For a positive integer k,

$$
P(X>k)=\sum_{x=k+1}^{\infty}p(1-p)^{x-1}=\frac{(1-p)^kp}{1-(1-p)}=(1-p)^k
$$

$$
P(X\le k)=\sum_{x=1}^{k}p(1-p)^{x-1}=1-P(X>k)=1-(1-p)^k
$$


### Example 1, page 83

Biology students are checking eye color of fruit flies. For each fly,

$$
P(\text{white})=\frac{1}{4},\quad P(\text{red})=\frac{3}{4}.
$$

Assume the observations are independent Bernoulli trials. To observe 1 white fly, what’s the probability one has to check at least 4 flies? at most 4 flies? 4 flies?


We define X to be the number of fruit flies one has to check until the first white-eye fly is observed. Then X has the geometric distribution with probability of success 1/4. So the probability one has to check

$$
\text{at least 4 flies?}\to P(X\ge 4)=P(X>3)=\left(1-\frac{1}{4}\right)^3=\left(\frac{3}{4}\right)^3
$$

$$
\text{at most 4 flies?}\to P(X\le 4)=1-\left(1-\frac{1}{4}\right)^4
$$

$$
\text{4 flies?}\to P(X=4)=\frac{1}{4}\cdot\left(\frac{3}{4}\right)^3
$$


### Mathematical Expectations of Negative Binomial

Distribution

Mean and Variance

$$
\text{Mean: }E[X]=\frac{r}{p}
$$

$$
\text{Variance: }Var[X]=E[X^2]-(E[X])^2=\frac{r(1-p)}{p^2}
$$

can be calculated by using the mgf

$$
M(t)=E[e^{tX}]=\frac{(pe^t)^r}{[1-(1-p)e^t]^r},\quad \text{for }(1-p)e^t<1
$$

which can be obtained by using the negative binomial series

$$
(1-w)^{-r}=\sum_{x=r}^{\infty}\binom{x-1}{r-1}w^{x-r},\quad |w|<1
$$


## Section 2.6 Poisson Distribution


### Motivation

Description: There are experiments that result in counting the number of times that particular events occur within a given period or for a given physical object:

- the number of flaws in a 100 feet long wire.
- the number of customers that arrive at a ticket window between 7:00-8:00 pm. Counting such events can be seen as observations of a RV associated with an approximate Poisson process (APP).

### Approximate Poisson Process (APP)

**Definition [Approximate Poisson Process (APP)]:**

Let the number of occurrences of some event in a given continuous interval be counted. Then we have an APP with parameter $\lambda>0$ if

(a) The number of occurrences in non-overlapping subintervals are independent.

(b) The probability of exactly one occurrence in a sufficiently short subinterval of length h is approximately $\lambda h$.

(c) The probability of two or more occurrences in a sufficiently short subinterval is essentially 0.


### Poisson Distribution

Consider a random experiment described by APP. Let X denote the number of occurrences in an interval with length 1. We aim to find an approximation for

$$
f(x)=P(X=x)\quad \text{with }x=0,1,2,\cdots.
$$

To this goal,

1. Partition the unit interval into n equally spaced subintervals.

2. If n is sufficiently large (n >> x), P(X = x) can be
approximated by the probability that exactly x of these n subintervals each has one occurrence.


2.1 By condition (c), the probability of two or more occurrences in any sufficiently short subinterval is 0. [n Bernoulli experiments.]

2.2 By condition (b), the probability of one occurrence in any subinterval (with length $\frac{1}{n}$) is approximately $\lambda\frac{1}{n}$. [Same probability of success $\lambda\frac{1}{n}$.]

2.3 By condition (a), the n Bernoulli experiments are independent. [n Bernoulli trials with probability of success $\lambda\frac{1}{n}$.]

Therefore occurrence and nonoccurrence in the n subintervals are n Bernoulli trials with probability of success $\frac{\lambda}{n}$


3. Therefore, P(X = x) can be approximated by the probability of having x successes in these n Bernoulli trials for $b(n,p=\frac{\lambda}{n})$

$$
\frac{n!}{x!(n-x)!}\left(\frac{\lambda}{n}\right)^x\left(1-\frac{\lambda}{n}\right)^{n-x}
$$

4. Let $n\to\infty$. Then

$$
\lim_{n\to\infty}\frac{n!}{x!(n-x)!}\left(\frac{\lambda}{n}\right)^x\left(1-\frac{\lambda}{n}\right)^{n-x}
$$

$$
=\lim_{n\to\infty}\frac{n!}{(n-x)!n^x}\cdot \frac{\lambda^x}{x!}\left(1-\frac{\lambda}{n}\right)^n\left(1-\frac{\lambda}{n}\right)^{-x}
$$


Noting

$$
\lim_{n\to\infty}\frac{n!}{(n-x)!n^x}=1
$$

$$
\lim_{n\to\infty}\left(1-\frac{\lambda}{n}\right)^n=e^{-\lambda},
$$

$$
\lim_{n\to\infty}\left(1-\frac{\lambda}{n}\right)^{-x}=1
$$

We have

$$
P(X=x)=\lim_{n\to\infty}\frac{n!}{(n-x)!n^x}\cdot \frac{\lambda^x}{x!}\left(1-\frac{\lambda}{n}\right)^n\left(1-\frac{\lambda}{n}\right)^{-x}
=\frac{\lambda^x e^{-\lambda}}{x!}
$$


It can be verified

$$
f(x)=\frac{\lambda^x e^{-\lambda}}{x!},\quad x=0,1,\cdots
$$

is a well-defined pmf.

**Definition [Poisson Distribution]:**

A RV X is said to have a Poisson distribution with the pa-

$$
\text{parameter }\lambda,\text{ if the range }S=\{0,1,\cdots\}\text{ and the pmf }f(x)\text{ is in the form of}
$$

$$
f(x)=\frac{\lambda^x e^{-\lambda}}{x!},\quad x=0,1,\cdots.
$$

We can simply denote it by $X\sim Poisson(\lambda)$.

**Question:**

What’s the implication of $\lambda$?


### Mean and Variance

The mgf of a Poisson distributed RV X is

$$
M(t)=E[e^{tX}]=\sum_{x=0}^{\infty}e^{tx}\frac{\lambda^x e^{-\lambda}}{x!}
$$

$$
=e^{-\lambda}\sum_{x=0}^{\infty}\frac{(\lambda e^t)^x}{x!}=e^{-\lambda}\cdot e^{\lambda e^t}=e^{\lambda(e^t-1)}
$$

$$
M'(t)=\lambda e^t e^{\lambda(e^t-1)}\Rightarrow M'(0)=\lambda
$$

$$
M''(t)=\lambda e^t e^{\lambda(e^t-1)}+\lambda^2e^{2t}e^{\lambda(e^t-1)}
\Rightarrow M''(0)=\lambda+\lambda^2=E[X^2]
$$

$$
E[X]=M'(0)=\lambda
$$

$$
Var[X]=E[X^2]-(E[X])^2=\lambda+\lambda^2-\lambda^2=\lambda
$$

$\lambda$ is the mean and variance of $X\sim Poisson(\lambda)$: the average number of occurrences in the unit interval!


### Example 1, page 91

**Question:**

In SZ, telephone calls to 110 come on the average of 2 calls every 3 minutes. If one models with APP, what’s the probability of 5 or more calls arrive in a 9-minute period? Let X denote the number of calls in a 9-minute period, which is the unit interval for the problem. Then $X\sim Poisson(\lambda)$. We need to determine $\lambda$.

$$
E[X]=6=\lambda\Rightarrow f(x)=\frac{6^x e^{-6}}{x!}
$$

Therefore,

$$
P(X\ge 5)=1-P(X\le 4)=1-\sum_{x=0}^{4}\frac{6^x e^{-6}}{x!}
$$


# Lecture 9


### Review of the Last Lecture

Key concepts and/or techniques:

- Negative binomial distribution with parameter $p$ and $r$: the number of Bernoulli trials at which the $r$th success is observed, and its pmf takes the form of

$$
f(x)=\binom{x-1}{r-1}p^r(1-p)^{x-r},\quad x\in S=\{r,r+1,\cdots\}
$$

- Poisson distribution with parameter $\lambda>0$: the number of occurrences of an event in a unit interval and its pmf takes the form of

$$
f(x)=\frac{\lambda^x e^{-\lambda}}{x!},\quad x\in S=\{0,1,\cdots\}
$$


## Chapter 3 Continuous Distribution


## Section 3.1 Random Variable of Continuous Type


### Continuous RV

Recall that a RV $X:S\to\bar S$ is called a discrete RV if $\bar S$ contains finite or countably infinite number of outcomes. Now we consider RVs with $\bar S$ that is an interval or unions of intervals, which are quite common (e.g., velocity of a vehicle traveling along the high way)


### Discrete RV vs. Continuous RV

RV $X$ is a function $X:S\to \bar S\subseteq R$

Discrete RV:

pmf $f(x):\bar S\to(0,1]$

1. $f(x)>0$
2. $\sum_{x\in \bar S}f(x)=1$

3. $P(X\in A)=\sum_{x\in A}f(x)$

Continuous RV:


### Continuous RV and Probability Density Function

Continuous RV

A RV $X:S\to\bar S$ with $\bar S$ being an interval or unions of intervals is said to be a continuous RV.

Probability Density Function (pdf)

For a continuous RV $X$ with range $\bar S$, if there exists a function $f(x):\bar S\to(0,\infty)$ such that

1. $f(x)>0,\quad x\in \bar S$
2. $\int_{\bar S} f(x)\,dx=1$

3. If $[a,b]\subseteq \bar S$

$$
P(a\le X\le b)\triangleq\int_a^b f(x)\,dx
$$

then $f$ is called the probability density function (pdf).


### Discrete RV vs. Continuous RV

RV $X$ is a function $X:S\to \bar S\subseteq R$

Discrete RV:

pmf $f(x):\bar S\to(0,1]$

1. $f(x)>0$
2. $\sum_{x\in \bar S}f(x)=1$

3. $P(X\in A)=\sum_{x\in A}f(x)$

Continuous RV:

pdf $f(x):\bar S\to(0,\infty)$

1. $f(x)>0$
2. $\int_{\bar S}f(x)\,dx=1$

3. $P(X\in A)=\int_A f(x)\,dx$


### Interpretation of pdf

**Interpretation:**

1. For $[a,b]\subseteq \bar S$,

$$
P(a\le X\le b)=\int_a^b f(x)\,dx
$$

area is $P(a\le X\le b)$


**Interpretation:**

2. For $[x,x+\delta]\subseteq \bar S$ with $\delta>0$,

$$
P(x\le X\le x+\delta)=\int_x^{x+\delta}f(t)\,dt\approx f(x)\delta
$$

$f(x)$ can be viewed as the probability mass per unit length near $x$


### Remarks

1. We often extend the domain of $f(x)$ from $\bar S$ to $R$ and let
$$
f(x)=0,\quad x\notin \bar S.
$$

In this case, $f(x):R\to[0,\infty)$ and $\bar S$ is called the support of $X$.

$$
f(x)\ge 0,\quad x\in R
$$

$$
\int_{-\infty}^{\infty}f(x)\,dx=1
$$

$$
P(a\le X\le b)=\int_a^b f(x)\,dx
$$


2. For any single value $a$, $P(X=a)=\int_a^a f(x)\,dx=0$. Therefore, including or excluding the end points of an interval has no effect on its probability:

$$
P(a\le X\le b)=P(a < X\le b)=P(a\le X < b)=P(a < X < b)
$$

3. pdf needs not to be continuous
$$
f(x)=
\begin{cases}
\frac{1}{2}, & 0<x<1,\quad 2<x\le 3,\\
0, & \text{otherwise}
\end{cases}
$$

4. pdf needs not to be bounded, e.g., the Gamma distribution

### Cumulative distribution function

**Definition:**

cdf $F(x):R\to[0,1]$

$$
F(x)=P(X\le x)=\int_{-\infty}^{x}f(t)\,dt
$$

1. F(x) is nondecreasing
2. relation between the probability function and the cdf
$P(a\le X\le b)=F(b)-F(a)$

3. relation between the pdf and the cdf
$$
f(x)=F'(x)
$$

for those values of x at which F(x) is differentiable


### Example 1 [Uniform Distribution]

Let the RV X denote the outcome when a point is selected

$$
randomly from [a, b] with -\infty < a < b < \infty.
$$

Define the pdf of X

$$
f(x)=
\begin{cases}
\frac{1}{b-a}, & a\le x\le b,\\
0, & \text{otherwise}
\end{cases}
$$

What is the cdf of X?

$$
F(x)=
\begin{cases}
0, & x<a,\\
\frac{x-a}{b-a}, & a\le x\le b,\\
1, & x>b.
\end{cases}
$$


### Uniform Distribution

For any $x\in[a,b]$,

$$
P(X\le x)=P(a\le X\le x)=\frac{x-a}{b-a}
$$

implies the probability of selecting a point from the interval $[a,x]$ is proportional to the length of $[a,x]$. Such distribution is called uniform distribution and denoted by $X\sim U(a,b)$. For example, let $X\sim U(0.1,0.2)$.

$$
f(x)>1?
$$


### Example 2, page 96

Let $Y$ be a continuous RV with pdf $g(y)=2y$, $0<y<1$. What is the cdf of $Y$, $P(\frac{1}{2}<Y\le\frac{3}{4})$, $P(\frac{1}{4}<Y<2)$?

$$
G(y)=P(Y\le y)=\int_{-\infty}^{y}g(t)\,dt=
\begin{cases}
0, & y\le 0,\\
y^2, & 0<y<1,\\
1, & y\ge 1.
\end{cases}
$$

$$
P\left(\frac{1}{2}<Y\le\frac{3}{4}\right)=G\left(\frac{3}{4}\right)-G\left(\frac{1}{2}\right)=\frac{5}{16}
$$

$$
P\left(\frac{1}{4}<Y<2\right)=G(2)-G\left(\frac{1}{4}\right)=\frac{15}{16}
$$


# Lecture 10


### Review of the Last Lecture

Key concepts and/or techniques:

- Continuous RV: A RV $X:S\to\bar S$ with $\bar S$ being an interval or unions of intervals is said to be a continuous RV.
- pdf:
**Probability Density Function (pdf)**

For a continuous RV $X$ with range $\bar S$, if there exists a function $f(x):\bar S\to(0,\infty)$ such that

1. $f(x)>0,\ x\in \bar S$
2. $\int_{\bar S}f(x)\,dx=1$
3. If $[a,b]\subseteq \bar S$

$$
P(a\le X\le b)\triangleq \int_a^b f(x)\,dx
$$

then $f$ is called the probability density function (pdf).


Key concepts and/or techniques:

- Interpretation of pdf:
**Interpretation:**

For $[a,b]\subseteq \bar S$,

$$
P(a\le X\le b)=\int_a^b f(x)\,dx
$$

area is $P(a\le X\le b)$


Key concepts and/or techniques:

- cdf:
**Definition:**

cdf $F(x):R\to[0,1]$

$$
F(x)=P(X\le x)=\int_{-\infty}^{x}f(t)\,dt
$$

1. relation between the pdf and the cdf
$$
f(x)=F'(x)
$$

for those values of x at which F(x) is differentiable

2. relation between the probability function and the cdf
$P(a\le X\le b)=F(b) - F(a)$


### Mathematical Expectation

**Mathematical Expectation**

Let $X$ be a continuous RV with pdf $f(x):\bar S\to(0,\infty)$. If $\int_{\bar S}g(x)f(x)\,dx$ exists, it is called the mathematical expectation for $g(X)$ and denoted by

$$
E[g(X)]=\int_{\bar S}g(x)f(x)\,dx
$$

If the range of $X$ is extended from $\bar S$ to $R$ with $f(x)=0$ for $x\notin \bar S$, then

$$
E[g(X)]=\int_{-\infty}^{\infty}g(x)f(x)\,dx
$$

Expectation is a linear operator [Theorem 2.2-1, page 60].

$$
E[c_1g_1(X)+c_2g_2(X)]=c_1E[g_1(X)]+c_2E[g_2(X)]
$$


### Special Mathematical Expectations

1. $[g(X)=X]$: Mean of $X$, $E[X]=\int_{\bar S}xf(x)\,dx$

2. $[g(X)=(X-E[X])^2]$: Variance of $X$,

$$
Var[X]=E[(X-E[X])^2]=\int_{\bar S}(x-E[X])^2f(x)\,dx
$$

3. $[g(X)=X^r]$, Moments of X:

$$
E[X^r]=\int_{\bar S}x^rf(x)\,dx
$$


4. $[g(X)=e^{tX}]$: Moment generating function (mgf). If there
exists h > 0, such that

$$
M(t)=E[e^{tX}]=\int_{\bar S}e^{tx}f(x)\,dx,\quad -h<t<h\text{ for some }h>0
$$

Mgf determines the distribution of X and all moments exist and are finite

$$
M^{(r)}(0)=E[X^r]
$$

which can be used to derive the mean and variance of a RV X

$$
E[X]=M'(0),\quad Var[X]=M''(0)-(M'(0))^2
$$


### Example 3, page 98

Let X have the pdf

$$
f(x)=
\begin{cases}
\frac{1}{100}, & 0<x<100\\
0, & \text{otherwise}.
\end{cases}
\Leftrightarrow X\sim U(0,100)
$$

$$
E[X]=\int_{-\infty}^{\infty}xf(x)dx=\int_0^{100}x\frac{1}{100}dx=\frac{1}{100}\cdot \frac{1}{2}x^2\Big|_0^{100}=50
$$

$$
Var[X]=E[(X-E[X])^2]=\int_0^{100}(x-50)^2\frac{1}{100}dx=\frac{2500}{3}.
$$


### Mean and Variance for U(a, b)

Actually, for $X\sim U(a,b)$

$$
E[X]=\frac{a+b}{2},\quad Var[X]=\frac{(b-a)^2}{12},
$$

They can be derived by

1. the definition
2. the mgf technique?

$$
M(t)=
\begin{cases}
\frac{e^{tb}-e^{ta}}{t(b-a)}, & t\ne 0\\
1, & t=0
\end{cases}
$$

It does not work as usual and is skipped.


### Example 4, page 99

**Question:**

Let X be a continuous RV and have the pdf

$$
f(x)=
\begin{cases}
xe^{-x}, & 0<x<\infty\\
0, & \text{otherwise}
\end{cases}
$$

E[X] and Var[X]?

$$
M(t)=E[e^{tX}]=\int_{-\infty}^{\infty}e^{tx}f(x)dx=\int_0^\infty xe^{-x}e^{tx}dx=\int_0^\infty xe^{-(1-t)x}dx
$$

$$
=\left[-\frac{xe^{-(1-t)x}}{1-t}-\frac{e^{-(1-t)x}}{(1-t)^2}\right]_0^\infty
$$

$$
M(t)=\lim_{b\to\infty}\left[-\frac{be^{-(1-t)b}}{1-t}-\frac{e^{-(1-t)b}}{(1-t)^2}+\frac{1}{(1-t)^2}\right]
$$

when $t<1$, i.e., $1-t>0$

$$
M(t)=\frac{1}{(1-t)^2}
$$

$$
M'(t)=2\cdot \frac{1}{(1-t)^3}\Rightarrow M'(0)=2
$$

$$
M''(t)=6\cdot \frac{1}{(1-t)^4}\Rightarrow M''(0)=6
$$

$$
E[X]=M'(0)=2,
$$

$$
Var[X]=E[X^2]-(E[X])^2=M''(0)-(M'(0))^2=2
$$


### (100p)th percentile

**Definition:**

Given $p\in(0,1)$, $\pi_p$ is a number such that the area under $f(x)$ to the left of $\pi_p$ is p. That is

$$
p=\int_{-\infty}^{\pi_p}f(x)dx=F(\pi_p)
$$

The 50th percentile is called the median. The 25th and 75th percentiles are called the first and third quantiles, respectively. The median is also called the 2nd quantile.


### Example 5

Let X be a continuous RV with the pdf

$$
f(x)=\frac{3x^2}{4^3}e^{-(\frac{x}{4})^3},\quad 0<x<\infty
$$

What is $\pi_{0.3}$?

$$
F(x)=\int_{-\infty}^x f(y)dy=
\begin{cases}
0, & -\infty<x<0\\
1-e^{-(\frac{x}{4})^3}, & 0\le x<\infty
\end{cases}
$$

$$
F(\pi_{0.3})=P(X\le \pi_{0.3})=0.3
$$

$$
\Rightarrow 1-e^{-(\frac{\pi_{0.3}}{4})^3}=0.3,\quad \ln 0.7=-\left(\frac{\pi_{0.3}}{4}\right)^3
$$

$$
\Rightarrow \pi_{0.3}=-4(\ln 0.7)^{\frac{1}{3}}=2.84
$$


## Section 3.2 Exponential, Gamma and Chi-square

Distribution


### Poisson Distribution

Now consider the approximate Poisson process (APP) with average number of occurrence $\lambda$ in a unit interval. Poisson distribution: let X be the number of occurrences of some events in the unit interval with

$$
f(x)=\frac{\lambda^x e^{-\lambda}}{x!},\quad x=0,1,\cdots.
$$

$$
E[X]=\lambda,\quad Var[X]=\lambda
$$


### Number of occurrences in an interval with length T

Let Y be the number of occurrences of some events in the interval with length T. Naturally, the interval with length T is treated as a new “unit interval”, and then Y has a Poisson distribution with $E[Y]=\lambda T$ and thus its pmf is

$$
f(y)=\frac{(\lambda T)^y e^{-\lambda T}}{y!},\quad y=0,1,\cdots
$$

Therefore, we have for any APP with average number of occurrence $\lambda$ in a unit interval, the probability of having no occurrence in an interval with length T is

$$
P(Y=0)=e^{-\lambda T}
$$

= P(no occurrence in the interval with length T)


### Exponential distribution

1. Description: Consider an APP. We are interested in the
waiting time until the first occurrence.

2. Define the waiting time by W . Then our goal is to derive the
pdf of W .

Idea:

$$
\begin{cases}
1.\ \text{derive cdf of } W,\ F(w)\\
2.\ f(w)=F'(w)
\end{cases}
$$

$$
F(w)=P(W\le w)
$$

Assume that the waiting time is nonnegative. Then,

$$
F(w)=0, for w < 0.
$$

For $w\ge 0$,

$$
F(w)=P(W\le w)=1 - P(W > w)
$$


where

$$
P(W>w)=P(\text{no occurrences in }[0,w])=e^{-\lambda w}
$$

Therefore,

$$
F(w)=1-e^{-\lambda w}\quad \text{for }w\ge 0
$$

leading to

$$
f(w)=F'(w)=\lambda e^{-\lambda w},\quad w\ge 0
$$


### Exponential Distribution

**Definition:**

A RV X has an exponential distribution if its pdf is

$$
f(x)=\frac{1}{\theta}e^{-\frac{x}{\theta}},\quad x\ge 0,\ \theta>0
$$

Accordingly, the waiting time until the first occurrence for an APP has an exponential distribution with $\theta=\frac{1}{\lambda}$ [$\lambda$: the average number of occurrences per unit time]


### Mathematical expectations

3. mgf, mean and variance
$$
M(t)=E[e^{tX}]=\int_0^\infty e^{tx}\cdot \frac{1}{\theta}e^{-\frac{x}{\theta}}dx
$$

$$
=\frac{1}{\theta}\frac{1}{(t-\frac{1}{\theta})}e^{(t-\frac{1}{\theta})x}\Big|_0^\infty
=\frac{1}{1-t\theta},\quad t<\frac{1}{\theta}
$$

$$
\Rightarrow M'(t)=\frac{\theta}{(1-\theta t)^2},\quad M''(t)=\frac{2\theta^2}{(1-\theta t)^3}
$$

$$
\Rightarrow M'(0)=\theta=E[X],\quad M''(0)=2\theta^2\Rightarrow Var[X]=\theta^2
$$

Therefore, $\theta$ is the average waiting time for one customer and the unit of the waiting time is the same as the unit interval of the APP.


### Example 1, page 105

**Question:**

Customers arrive in a shop according to APP at a mean rate of 20 per hour. What’s the probability that the shopkeeper will have to wait more than 5 minutes for the arrival of the first customer? Let X denote the waiting time in minute until the first customer arrives and note that $\lambda=\frac{1}{3}$ is the average number of customers per minute. Thus

$$
\theta=\frac{1}{\lambda}=3\quad \text{and}\quad f(x)=\frac{1}{3}e^{-\frac{1}{3}x},\quad x\ge 0
$$

Hence

$$
P(X>5)=\int_5^\infty \frac{1}{3}e^{-\frac{1}{3}x}dx=e^{-\frac{5}{3}}\approx 0.18
$$


# Lecture 11


### Review of the Last Lecture

Key concepts and/or techniques:

- Mathematical Expectations: $E[g(X)]=\int_S g(x)f(x)dx$

1. $[g(X)=X]$: Mean of X, $E[X]=\int_S xf(x)dx$

2. $[g(X)=(X-E[X])^2]$: Variance of X,

$$
Var[X]=E[(X-E[X])^2]=\int_S (x-E[X])^2f(x)dx
$$

3. $[g(X)=X^r]$, Moments of X:

$$
E[X^r]=\int_S x^rf(x)dx
$$

4. $[g(X)=e^{tX}]$: mgf, if there exists h > 0, such that

$$
M(t)=E[e^{tX}]=\int_S e^{tx}f(x)dx,\quad -h<t<h\text{ for some }h>0
$$

$$
M^{(r)}(0)=E[X^r],\quad E[X]=M'(0),\quad Var[X]=M''(0)-(M'(0))^2
$$

- (100p)th percentile:

Given $p\in(0,1)$, $\pi_p$ is a number such that the area under $f(x)$ to the left of $\pi_p$ is p. That is

$$
p=\int_{-\infty}^{\pi_p}f(x)dx=F(\pi_p)
$$

The 50th percentile is called the median. The 25th and 75th percentiles are called the first and third quantiles, respectively. The median is also called the 2nd quantile.


- Exponential distribution with parameter $\theta=\frac{1}{\lambda}$: X, the waiting time until the first occurrence in an approximate Poisson process with parameter $\lambda>0$ and its pdf takes the form of

$$
f(x)=\frac{1}{\theta}e^{-\frac{x}{\theta}},\quad x\ge 0,\ \theta>0
$$

Mean and Variance:

$$
E[X]=\theta,\quad Var[X]=\theta^2
$$

Mgf:

$$
M(t)=\frac{1}{1-t\theta},\quad t<\frac{1}{\theta}
$$


### Poisson Distribution

Let X describe the number of occurrences of some events in a unit interval with

$$
f(x)=\frac{\lambda^x e^{-\lambda}}{x!},\quad x=0,1,\cdots,\quad E[X]=Var[X]=\lambda
$$

For an interval with length T, which should be treated as a new “unit interval”, the number of occurrences Y has $E[Y]=\lambda T$ and thus its pmf is

$$
f(y)=\frac{(\lambda T)^y e^{-\lambda T}}{y!},\quad y=0,1,\cdots
$$

Then for $\alpha=1,2,\ldots$,

$$
P(Y<\alpha)=\sum_{k=0}^{\alpha-1}\frac{(\lambda T)^k e^{-\lambda T}}{k!}
$$

$$
=P(\{\text{the number of occurrence smaller than }\alpha\text{ in the interval with length }T\})
$$


### Gamma distribution

1. Description: Consider an APP. We are interested in the waiting time until the $\alpha$th occurrence, $\alpha=1,2,\ldots$.

2. Define the waiting time by W . Then our goal is to derive the
pdf of W .

Idea:

$$
\begin{cases}
1.\ \text{derive cdf of } W,\ F(w)\\
2.\ f(w)=F'(w)
\end{cases}
$$

$$
F(w)=P(W\le w)
$$

Assume that the waiting time is nonnegative. Then,

$$
F(w)=0, for w < 0.
$$

For $w\ge 0$,

$$
F(w)=P(W\le w)=1-P(W>w)
$$

$$
P(W>w)=P(\{\text{number of occurrences in }[0,w]\text{ smaller than }\alpha\})
$$


$$
P(W>w)=P(\{\text{number of occurrences in }[0,w]\text{ smaller than }\alpha\})
=\sum_{k=0}^{\alpha-1}\frac{(\lambda w)^k e^{-\lambda w}}{k!}
$$

$$
f(w)=F'(w)=\frac{\lambda^\alpha w^{\alpha-1}}{(\alpha-1)!}e^{-\lambda w},\quad w>0.
$$

pdf of this form is said to be of the Gamma type and W is said to have Gamma distribution. The waiting time until the $\alpha$th occurrence in the APP, has a Gamma distribution with parameters $\alpha$ and $\lambda$.


### Gamma Function

With the so-called Gamma function, we can obtain a more general definition of Gamma distribution with $\alpha > 0$.

**Definition [Gamma function(generalized factorial)]:**

$$
\Gamma(t)=\int_0^\infty y^{t-1}e^{-y}dy,\quad t>0
$$

For $t>1$, the following recurrence property holds:

$$
\Gamma(t)=-y^{t-1}e^{-y}\Big|_0^\infty+\int_0^\infty (t-1)y^{t-2}e^{-y}dy=(t-1)\Gamma(t-1)
$$

As a result,

$$
\Gamma(n)=(n - 1)\Gamma(n - 1)=(n - 1)(n - 2)\Gamma(n - 2)=\cdots=(n - 1) \cdots 2\Gamma(1)=(n - 1)!(\Gamma(1)=1)
$$


With the so-called Gamma function, we can obtain a more general definition of Gamma distribution with $\alpha > 0$.


### Gamma Distribution

**Definition:**

A RV X has a Gamma distribution if its pdf is

$$
f(x)=\frac{1}{\Gamma(\alpha)\theta^\alpha}x^{\alpha-1}e^{-\frac{x}{\theta}},\quad x\ge 0,\ \alpha>0,\ \theta>0,
$$

where $\theta$ and $\alpha$ are the two parameters.

- Gamma pdf f (x) is well-defined pdf (by the definition of $\Gamma(\alpha))$
- mgf (exercise 3.2-7)
$$
M(t)=\frac{1}{(1-\theta t)^\alpha},\quad t<\frac{1}{\theta}
$$

$$
E[X]=\alpha\theta,\quad Var[X]=\alpha\theta^2
$$

A special case: when $\alpha=1$, Gamma distribution reduces to exponential distribution.


### Chi-square Distribution

**Definition:**

Let X have a Gamma distribution with $\theta=2,\ \alpha=\frac{r}{2}$, r is an integer. The pdf of X is

$$
f(x)=\frac{1}{\Gamma(\frac{r}{2})2^{\frac{r}{2}}}x^{\frac{r}{2}-1}e^{-\frac{x}{2}},\quad x>0
$$

Then X has chi-square distribution with degrees of freedom r, and denoted by $X\sim \chi^2(r)$

$$
E[X]=\alpha\theta=\frac{r}{2}\cdot 2=r
$$

$$
Var[X]=\alpha\theta^2=\frac{r}{2}\cdot 2^2=2r
$$

Mgf:

$$
M(t)=(1-2t)^{-\frac{r}{2}},\quad t<\frac{1}{2}
$$

Note: The interpretation of Chi-square distribution is deferred.


### Remark

Chi-square distribution plays an important role in statistics, the tables of cdf of chi-square distribution are given

$$
F(x)=P(X\le x)=\int_0^x f (t)dt.
$$


### Example 2

Let X have a chi-square distribution with r = 5 degrees of freedom. Then using table IV in Appendix B on page 501, we have

$$
P(1.145\le X\le 12.83)=F(12.83)-F(1.145)=0.975-0.05=0.925.
$$


## 3.3 Normal Distribution


### Description

When observed over a large population, many things of interests have a “bell-shaped” relative frequency distribution.

- Weight of male students in CUHKsz
- Height
- TOFEL,IELTS test score

### Normal Distribution

**Definition:**

A continuous RV X is said to be normal or Gaussian if it has a pdf of the form

$$
f(x)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{1}{2}\cdot \frac{(x-\mu)^2}{\sigma^2}\right),\quad x\in R
$$

where $\mu\in R$ and $\sigma^2 > 0$ are two parameters characterizing the normal distribution. Briefly, $X\sim N(\mu, \sigma^2)$


### pdf of Normal Distribution

f (x) is a well-defined pdf

1. f (x) > 0 for all $x\in R$.
2. $\int_{-\infty}^{\infty}f(x)dx=1$

If time permits, we will prove $\int_{-\infty}^{\infty}f(x)dx=1$ in the end of this lecture. In any case, the proof can be found in the supplementary materials to this lecture.


### mgf, mean, variance

Assume $X\sim N(\mu, \sigma^2)$

$$
M(t)=E[e^{tX}]=\int_{-\infty}^{\infty}e^{tx}\frac{1}{\sqrt{2\pi\sigma^2}}e^{-\frac{1}{2}\frac{(x-\mu)^2}{\sigma^2}}dx
$$

$$
e^{tx}e^{-\frac{1}{2}\frac{(x-\mu)^2}{\sigma^2}}
=\exp\left\{-\frac{1}{2\sigma^2}\left[x^2-2(\mu+\sigma^2t)x+\mu^2\right]\right\}
$$

Consider

$$
x^2-2(\mu+\sigma^2t)x+\mu^2=[x-(\mu+\sigma^2t)]^2-2\mu\sigma^2t-\sigma^4t^2
$$

$$
M(t)=\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{1}{2\sigma^2}[x-(\mu+\sigma^2t)]^2\right)dx
\cdot \exp\left(\frac{-2\mu\sigma^2t-\sigma^4t^2}{-2\sigma^2}\right)
$$


Recall that

$$
\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left[-\frac{(x-\mu)^2}{2\sigma^2}\right]dx=1,
\quad \text{independent of }\mu
$$

Therefore,

$$
\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{1}{2\sigma^2}[x-(\mu+\sigma^2 t)]^2\right)dx=1
$$

$$
M(t)=\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right)
$$

$$
M(t)=\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right)\Rightarrow M(0)=1;
$$

$$
M'(t)=(\mu+\sigma^2t)\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right)\Rightarrow M'(0)=\mu
$$

$$
M''(t)=\sigma^2\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right)+(\mu+\sigma^2t)^2\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right)
$$

$$
\Rightarrow M''(0)=\mu^2+\sigma^2
$$

Recall that

$$
E[X]=M'(0)=\mu
$$

$$
Var[X]=E[X^2]-(E[X])^2=M''(0)-M'(0)^2=\sigma^2
$$

For $X\sim N(\mu,\sigma^2)$,

$$
E[X]=\mu,\quad Var[X]=\sigma^2
$$

The two parameters $\mu, \sigma^2$ are the mean and variance, respectively.


# Lecture 11: Supplementary


### Proof of $\int_{-\infty}^{\infty}f(s)ds=1$

Let

$$
I=\int_{-\infty}^{\infty}f(s)ds=\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{1}{2}\frac{(s-\mu)^2}{\sigma^2}\right)ds \stackrel{?}{=} 1
$$

Take a coordinate change $x=\frac{s-\mu}{\sigma}$

$$
I=\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi}}e^{-\frac{x^2}{2}}dx \stackrel{?}{=} 1.
$$

Since $I>0$, then if $I^2=1$, then $I=1$.

$$
I^2=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{-\frac{x^2}{2}}dx\int_{-\infty}^{\infty}e^{-\frac{y^2}{2}}dy
=\frac{1}{2\pi}\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}e^{-\frac{x^2+y^2}{2}}dxdy
$$

### Geometric interpretation of double integral

For $f(x,y)\ge 0$

$$
\text{Volume}=\iint_A f(x,y)dxdy
$$

The double integral calculates the volume under the surface $f(x,y)$ over the definition domain of $f(x,y)$ or any region of interest A.


### Geometric interpretation of double integral in polar coordinate system

Take a coordinate change

$$
x=r\cos\theta
$$

$$
y=r\sin\theta
$$

(polar coordinate)

The double integral calculates the volume under the surface $f(x,y)$ over the definition domain of $f(x,y)$ or any region of interest.


Take a coordinate change

$$
x=r\cos\theta
$$

$$
y=r\sin\theta
$$

(polar coordinate)

The problem lies in to how to calculate the area of small trapezoid.


### Proof of $\int_{-\infty}^{\infty}f(s)ds=1$

Take a coordinate change

$$
x=r\cos\theta
$$

$$
y=r\sin\theta
$$

(polar coordinate)

$$
I^2=\frac{1}{2\pi}\int_0^{2\pi}\int_0^\infty e^{-\frac{r^2}{2}}rdrd\theta
=\frac{1}{2\pi}\int_0^{2\pi}d\theta\int_0^\infty e^{-\frac{r^2}{2}}d\frac{r^2}{2}
$$

$$
=\frac{1}{2\pi}\cdot 2\pi\cdot (-1)\cdot e^{-\frac{r^2}{2}}\Big|_0^\infty=1
$$


# Lecture 12


### Review of the Last Lecture

Key concepts and/or techniques:

- Gamma distribution: X, the waiting time until the $\alpha$th occurrence, and its pdf takes the form of

$$
f(x)=\frac{1}{\Gamma(\alpha)\theta^\alpha}x^{\alpha-1}e^{-\frac{x}{\theta}},\quad x\ge 0,
$$

where $\theta>0$ and $\alpha>0$ are the two parameters,

$$
\Gamma(t)=\int_0^\infty y^{t-1}e^{-y}dy,\quad t>0
$$

$$
\Gamma(t)=(t-1)\Gamma(t-1),\quad t>1,\quad \Rightarrow \Gamma(n)=(n-1)!
$$

- $\alpha=1$, exponential distribution.
- $\theta=2,\ \alpha=\frac{r}{2}$, r is an integer, chi square distribution (r is called the degrees of freedom).

Be able to calculate probabilities of events by looking up tables. For example, the tables of cdf of chi-square distribution are given

$$
F(x)=P(X\le x)=\int_0^x f (t)dt.
$$


**Definition:**

When observed over a large population, many things of interests have a “bell-shaped” relative frequency distribution. A RV X is said to be normal or Gaussian if its pdf is

$$
f(x)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{1}{2}\cdot \frac{(x-\mu)^2}{\sigma^2}\right),\quad x\in R
$$

where $\mu\in R, \sigma^2 > 0$ are two parameters, and $X\sim N(\mu, \sigma^2)$.

- $\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left[-\frac{1}{2}\frac{(x-\mu)^2}{\sigma^2}\right]dx=1$, for any $\mu\in R,\ \sigma^2>0$

- $M(t)=\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right),\ t\in R$
- $E(X)=\mu, Var(X)=\sigma^2$

### Example 1, page 115

A RV X has its pdf in the form of

$$
f(x)=\frac{1}{\sqrt{32\pi}}\exp\left[-\frac{(x+7)^2}{32}\right],\quad x\in R
$$

$$
\Leftrightarrow X\sim N(-7,16)
$$

$$
\Leftrightarrow M(t)=\exp(-7t+8t^2),\quad t\in R
$$

$$
\Leftrightarrow X\text{ has a normal distribution with }E(X)=-7,\ Var(X)=16
$$


### Standard Normal Distribution

Z is said to be a standard normal distribution if

$$
Z\sim N(0,1)\Leftrightarrow \text{ its pdf } f(z)=\frac{1}{\sqrt{2\pi}}e^{-\frac{z^2}{2}},\quad z\in R
$$

Its cdf

$$
\Phi(z)=P(Z\le z)=\int_{-\infty}^{z}f(t)dt=\int_{-\infty}^{z}\frac{1}{\sqrt{2\pi}}e^{-\frac{t^2}{2}}dt.
$$

Due to the symmetry of $f(z)$, $\Phi(-y)=1-\Phi(y)$, for any $y\in R$


### pdf of N(0, 1)

$Z\sim N(0,1)\Leftrightarrow$ its pdf $f(z)=\frac{1}{\sqrt{2\pi}}e^{-\frac{z^2}{2}},\ z\in R$

Due to the symmetry of $f(z)$, $\Phi(-y)=1-\Phi(y)$, for any $y\in R$


Values of $\Phi(z)$ for values of $z\ge 0$ are in Appendix B (page 502).


Values of $\Phi(z)$ for values of $z\ge 0$ are in Appendix B (page 502). Recall that

$$
P(a\le Z\le b)=\Phi(b)-\Phi(a),
$$

and thus for $Z\sim N(0,1)$, $P(a\le Z\le b)$ can be calculated by looking up tables of probabilities of N(0, 1).


### Example 2, page 116

$Z\sim N(0, 1)$. Then compute

$$
P(Z\le 1.24)=\Phi(1.24)=0.8925
$$

$P(1.24\le Z\le 2.37)=\Phi(2.37) - \Phi(1.24)$

$$
=0.9911-0.8925=0.0986
$$

$$
P(-2.37\le Z\le -1.24)=P(1.24\le Z\le 2.37)=0.0986
$$


### The upper $100\alpha$ percent point

**Definition:**

The number $z_\alpha$ such that $P(Z\ge z_\alpha)=\alpha$.

$P(Z\le \pi_p)=p,\ \pi_p$ is 100pth percentile.

Note:

$$
P(Z<z_\alpha)=1-P(Z\ge z_\alpha)=1-\alpha
$$

So $z_\alpha$ is the $100(1-\alpha)$th percentile


### Example 3, page 117

$Z\sim N(0,1)$, find $Z_{0.0125}$. That is,

$$
P(Z\ge z_{0.0125})=0.0125
$$

check the table $\Rightarrow z_{0.0125}=2.24$

What about $z_{0.05}$ and $z_{0.025}$?

$$
\Rightarrow z_{0.05}=1.645,\quad z_{0.025}=1.960
$$

For $Z\sim N(0,1)$, $P(a\le Z\le b)=\Phi(b)-\Phi(a)$ can be calculated by looking up tables of probabilities of N(0, 1), but what if Z is not N(0, 1)?


### Theorem 3.3-1

**Theorem:**

If X is $N(\mu,\sigma^2)$, then $Z=\frac{X-\mu}{\sigma}$ is N(0, 1)

Proof: The idea is to show Z has the same cdf as N(0, 1)

$$
P(Z\le z)=P\left(\frac{X-\mu}{\sigma}\le z\right)=P(X\le \sigma z+\mu)=\int_{-\infty}^{\sigma z+\mu}f(x)dx
$$

$$
=\int_{-\infty}^{\sigma z+\mu}\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left[-\frac{1}{2}\frac{(x-\mu)^2}{\sigma^2}\right]dx
$$

taking the following coordinate change leads to

$$
w=\frac{x-\mu}{\sigma}\Rightarrow \int_{-\infty}^{z}\frac{1}{\sqrt{2\pi}}\exp\left(-\frac{1}{2}w^2\right)dw=\Phi(z)\to \text{cdf of }N(0,1).
$$

Therefore, this completes the proof.

With the above theorem, for $X\sim N(\mu,\sigma^2)$

$$
P(a\le X\le b)=P\left(\frac{a-\mu}{\sigma}\le \frac{X-\mu}{\sigma}\le \frac{b-\mu}{\sigma}\right)
$$

$$
=\Phi\left(\frac{b-\mu}{\sigma}\right)-\Phi\left(\frac{a-\mu}{\sigma}\right)
$$

where $\Phi(\cdot)$ is the cdf of N(0, 1).


### Example 4, page 118

$X\sim N(3,16)$ Compute $P(4\le X\le 8), P(0\le X\le 5)$.

$$
P(4\le X\le 8)=P\left(\frac{4-3}{4}\le \frac{X-3}{4}\le \frac{8-3}{4}\right)
$$

$$
=\Phi(1.25)-\Phi(0.25)=0.8944-0.5987
$$

$$
P(0\le X\le 5)=P\left(\frac{0-3}{4}\le \frac{X-3}{4}\le \frac{5-3}{4}\right)
$$

$$
=\Phi(0.5)-\Phi(-0.75)=0.6915-0.2266.
$$

### Relation between normal and $\chi^2$

distribution

**Theorem 3.3-2:**

If X is $N(\mu,\sigma^2)$ with $\sigma^2>0$, then

$$
\frac{(X-\mu)^2}{\sigma^2}\sim \chi^2(1)
$$

Proof: Let $V=\frac{(X-\mu)^2}{\sigma^2}$. Then consider the cdf of V,

$$
G(v)=P(V\le v)=P(Z^2\le v)=P(-\sqrt{v}\le Z\le \sqrt{v})
$$

where $v\ge 0$, and $Z=\frac{X-\mu}{\sigma}\sim N(0,1)$ by Theorem 3.3-1.


### Proof of Theorem 3.3-2

$$
G(v)=\int_{-\sqrt{v}}^{\sqrt{v}}\frac{1}{\sqrt{2\pi}}e^{-\frac{1}{2}z^2}dz
=2\int_0^{\sqrt{v}}\frac{1}{\sqrt{2\pi}}e^{-\frac{1}{2}z^2}dz
$$

$$
\text{Let }h(w)=2\int_0^w\frac{1}{\sqrt{2\pi}}e^{-\frac{1}{2}z^2}dz
$$

and then $G(v)=h(\sqrt{v})\Rightarrow G'(v)=h'(z)|_{z=\sqrt{v}}(\sqrt{v})'$, which gives

$$
g(v)=G'(v)=2\frac{1}{\sqrt{2\pi}}e^{-\frac{1}{2}v}\times \frac{1}{2}v^{-\frac{1}{2}}
=\frac{1}{\sqrt{2\pi}}v^{-\frac{1}{2}}e^{-\frac{1}{2}v},\quad v\ge 0
$$

Now recall the pdf of $\chi^2(1)$:

$$
f(x)=\frac{1}{\Gamma(\frac{1}{2})2^{\frac{1}{2}}}x^{-\frac{1}{2}}e^{-\frac{1}{2}x},\quad x\ge 0,
$$


Clearly, it remains to prove $\Gamma(\frac{1}{2})=\sqrt{\pi}$.

Since $g(v)$ is a pdf, then $\int_0^\infty g(v)dv=1$

$$
1=\int_0^\infty \frac{1}{\sqrt{2\pi}}v^{\frac{1}{2}-1}e^{-\frac{1}{2}v}dv
\stackrel{x=\frac{1}{2}v}{=}
\frac{1}{\sqrt{\pi}}\int_0^\infty x^{\frac{1}{2}-1}e^{-x}dx
$$

$$
=\frac{1}{\sqrt{\pi}}\Gamma\left(\frac{1}{2}\right)\Rightarrow \Gamma\left(\frac{1}{2}\right)=\sqrt{\pi}
$$

$$
\Rightarrow g(v)=\frac{1}{\Gamma(\frac{1}{2})2^{\frac{1}{2}}}v^{\frac{1}{2}-1}e^{-\frac{v}{2}},\quad v>0
$$


# Lecture 13: Half-Time Review


### What is probability theory?

Probability theory is the branch of mathematics concerned with probability, the analysis of random phenomena - wikipedia

1. Random experiment
2. Sample space
3. Event
4. Event A has happened

### A first definition of probability

The limit of relative frequency:

$$
P(A)=\lim_{n\to\infty}\frac{N(A)}{n}
$$

### A more formal definition of probability

Probability function is a function that assigns P(A) to an event $A, A\subseteq S$ such that the following three conditions (Probability Axioms) are satisfied

1. $P(A)\ge 0$
2. $P(S)=1$
3. $A_1,A_2,\cdots$ mutually exclusive

$$
P(A_1\cup A_2\cup\cdots)=P(A_1)+P(A_2)+\cdots
$$

Properties for probability function

- $P(A)=1 - P(A')$
- $P(\emptyset)=0$
- $P(A)\le 1$
- $P(A\cup B)=P(A)+P(B) - P(A\cap B)$

### How to calculate probability of an event

For random experiments that satisfy Assumption 1: S contains m possible outcomes

$$
e_k,\quad k=1,2,\cdots,m,\quad \text{i.e., }S=\{e_1,e_2,\cdots,e_m\}.
$$

Assumption 2: The m outcomes are “equally likely”

$$
P(\{e_k\})=\frac{1}{m},\quad k=1,\cdots,m.
$$

$$
P(A)=\frac{N(A)}{N(S)},
$$

where N(X) is the number of outcomes in $X\subseteq S$.


### Counting techniques — tools to calculate probability

Multiplication principle:

$$
\to\text{ Experiment }E_1\to\text{ Experiment }E_2\to n_1n_2\text{ possible outcomes}
$$

- Permutation (ordered sampling with or without replacement)
- Combination (unordered sampling without replacement)
- Unordered sampling with replacement

For a set with $n$ elements, we draw $r$ samples in different ways:

| Sampling method | Number |
|---|---:|
| ordered sampling without replacement | ${}_nP_r$ |
| ordered sampling with replacement | $n^r$ |
| unordered sampling without replacement | $\binom{n}{r}$ |
| unordered sampling with replacement | $\binom{n+r-1}{r}$ |

- Distinguishable permutation: permutation of $n$ objects of two types with $r$ of one type and $n-r$ of the other type: $\binom{n}{r}$

### Conditional Probability

Conditional probability of an event A, given that event B has occurred, is defined by

$$
P(A|B)=\frac{P(A\cap B)}{P(B)}
$$

provided that $P(B)>0$.

- The sample space shrinks to B.
- Conditional probability is a probability function.
- $P(A\cap B)=P(A)P(B|A)=P(B)P(A|B)$.

### Independent Events

Events A and B are independent if $P(A\cap B)=P(A)P(B)$. The occurrence of one of them does NOT change the probability of the occurrence of the other.

- A and B are independent, if and only if any pair of the following events are independent (a) A and B’ (b) A’ and B (c) A’ and B’
- A, B, C are independent if
1. pairwise independent
2. $P(A\cap B\cap C)=P(A)P(B)P(C)$

### Bayes’ Theorem

Assume

1. $S=B_1\cup B_2\cup\cdots\cup B_m,\quad B_i\cap B_j=\emptyset$
2. $P(B_i)>0$
Then

$$
P(A)=\sum_{i=1}^{m}P(A\cap B_i)=\sum_{i=1}^{m}P(B_i)P(A|B_i)\to\text{ law of total probability}
$$

If $P(A)>0$, then

$$
P(B_k|A)=\frac{P(B_k\cap A)}{P(A)},\quad k=1,\cdots,m
$$

$$
P(B_k|A)=\frac{P(B_k)P(A|B_k)}{\sum_{i=1}^{m}P(B_i)P(A|B_i)}\to\text{ Bayes' rule}
$$


### Random variable

**Definition [Random Variable]:**

Given a random experiment with sample space $S$, a function $X:S\to\bar S\subseteq R$ that assign one real number $X(s)=x$ to each $s\in S$ is called Random Variable (RV).

Note: repeat a random experiment $\Leftrightarrow$ generate a number from $\bar S$

Depending on the property of $\bar S$

1. Discrete RV, if $\bar S$ is finite or countably infinite.
2. Continuous RV, if $\bar S$ is union of intervals.

### Discrete RV Vs. Continuous RV

RV $X$ is a function $X:S\to\bar S\subseteq R$

Discrete RV: pmf $f(x):\bar S\to(0,1]$

1. $f(x)>0$
2. $\sum_{x\in \bar S}f(x)=1$

3. $P(X\in A)=\sum_{x\in A}f(x)$

Continuous RV: pdf $f(x):\bar S\to(0,\infty)$

1. $f(x)>0$
2. $\int_{\bar S}f(x)\,dx=1$

3. $P(X\in A)=\int_A f(x)\,dx$

Very often, we extend the definition domain of $f(x)$ from $\bar S$ to $R$ by letting $f(x)=0$ for $x\notin \bar S$.


RV $X$ is a function $X:S\to\bar S\subseteq R$

Discrete RV: pmf $f(x):R\to [0,1]$

1. $f(x)\ge 0$
2. $\sum_{x\in \bar S}f(x)=1$

3. $P(X\in A)=\sum_{x\in A}f(x)$

Continuous RV: pdf $f(x):R\to [0,\infty)$

1. $f(x)\ge 0$
2. $\int_{-\infty}^{\infty}f(x)\,dx=1$

3. $P(X\in A)=\int_A f(x)\,dx$ with $f(x)=0$ for $x\notin \bar S$; $\bar S$ is called the support set of $f(x)$.


### Interpretation of pdf

**Interpretation:**

$$
P(a\le X\le b)=\int_a^b f(x)\,dx
$$

area is $P(a\le X\le b)$


### Cdf and its properties

**Definition:**

cdf $F(x):R\to[0,1]$

$$
F(x)=P(X\le x),\quad \text{nondecreasing function!}
$$

1. relation between the probability function and the cdf
$$
P(a < X\le b)=F(b) - F(a)
$$

2. for continuous RV,
$$
f(x)=F'(x)
$$

for those values of x at which F(x) is differentiable.


### Mathematical Expectation

**Definition [Mathematical Expectation]:**

Let $X$ be a RV with range $\bar S$ and $f(x)$ be its pmf or pdf. The mathematical expectation of $g(X)$, if exists, is denoted by

$$
E[g(X)]=
\begin{cases}
\sum_{x\in \bar S}g(x)f(x), & \text{discrete RV}\\
\int_{\bar S}g(x)f(x)\,dx, & \text{continuous RV}
\end{cases}
$$

**Property [Mathematical Expectation]**

Mathematical expectation is a linear operator, i.e.,

$$
E[c_1g_1(X)+c_2g_2(X)]=c_1E[g_1(X)]+c_2E[g_2(X)]
$$


### Special mathematical expectation

**Definition [Special mathematical expectation]:**

$$
E[g(X)]=
\begin{cases}
\sum_{x\in \bar S}g(x)f(x), & \text{discrete RV}\\
\int_{\bar S}g(x)f(x)\,dx, & \text{continuous RV}
\end{cases}
$$

$$
g(X)=
\begin{cases}
X\to \text{Mean}\\
(X-E[X])^2\to \text{Variance},\ Var(X)=E[X^2]-(E[X])^2\\
X^r\to \text{Moment}\\
e^{tX},\ \text{for }|t|<h,\to \text{Mgf}:M^{(r)}(0)=E[X^r]
\end{cases}
$$


### (100p)th percentile, the upper $100\alpha$ percent point

**Definition [(100p)th percentile]**

The number $\pi_p$ such that $P(X\le \pi_p)=p$. $\pi_{0.5}$, $\pi_{0.25}$ and $\pi_{0.75}$ are called the median (the second quantile), the first and third quantiles, respectively.

**Definition [the upper $(100\alpha)$ percent point]**

The number $z_\alpha$ such that $P(X\ge z_\alpha)=\alpha$.


### Table of distributions


### Descriptions of distributions


### Univariate normal distribution

**Definition:**

A continuous RV X is said to be normal or Gaussian if it has a pdf of the form.

$$
f(x)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{1}{2}\cdot \frac{(x-\mu)^2}{\sigma^2}\right),\quad x\in R
$$

where $\mu\in R$ and $\sigma^2>0$ are two parameters characterizing the normal distribution. Briefly, $X\sim N(\mu,\sigma^2)$

$$
\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left[-\frac{1}{2}\frac{(x-\mu)^2}{\sigma^2}\right]dx=1,\quad \forall\mu\in R,\ \sigma^2>0
$$


1. Mgf:
$$
M(t)=\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right),\quad t\in R
$$

2. Y is said to be a standard normal distribution if

$$
Y\sim N(0,1)\Leftrightarrow f(y)=\frac{1}{\sqrt{2\pi}}e^{-\frac{y^2}{2}},\quad y\in R
$$

3. for $Y\sim N(0,1)$, $P(a\le Y\le b)=\Phi(b)-\Phi(a)$
4. if $X\sim N(\mu,\sigma^2)$, $(X-\mu)/\sigma\sim N(0,1)$ and

$$
P(a\le X\le b)=P\left(\frac{a-\mu}{\sigma}\le \frac{X-\mu}{\sigma}\le \frac{b-\mu}{\sigma}\right)
=\Phi\left(\frac{b-\mu}{\sigma}\right)-\Phi\left(\frac{a-\mu}{\sigma}\right)
$$

5. if $Y\sim N(0,1)$, $Y^2\sim \chi^2(1)$

### Arrangement of the midterm exam

Time: March 14 (SAT), 9:00am–12:00am; Venue: LiWen Building.

- Calculators, e.g., Casio 991, are allowed.
- One non-electronic dictionary is allowed, but no mathematical formula, notations, and etc. should be included in the dictionary.
- ONE sheet of A4 paper is allowed, on which you can write/draw anything you want, but all notes on the paper must be hand-written by YOURSELF (you can print out on a BLANK A4 paper YOUR OWN notes hand-written on ipad or the similar, but it is NOT allowed to print out other‘s notes). The following behavior are not allowed:
- take more than ONE cheating paper
- print out other’s notes
- print out hand-written/write notes on a A4 paper that is not blank but with printed formulas.

- a 2B pencil for answering the multiple choice questions in the Answer Card.
- Tables of probabilities, if needed, will be provided in the exam paper.
- All examination rules of CUHK-SZ applies. For example, students are not allowed to leave the exam in the first hour and the last 30 minutes.
- There is no make-up exam for the midterm exam. If the midterm exam is missed because you are sick or have some emergency, the final exam will take 80% of your whole mark of this course. Any questions?

