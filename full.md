# STA 2001 Full

# Lecture 1

## Section 0 Preamble

**Question:**

What is the relation between probability theory and statistics?

- Probability theory – the mathematical foundation of statistic

- Statistics – application of probability theory

**Question:**

What is the importance of probability theory and statistics?

- fundamental for many disciplines in science and engineering such as biology, economy, machine learning, big data, artificial intelligence, signal processing, and many others!

#### A Question Throughout This Course

**Question:**

Facing these random phenomena in our daily life, how would you build a mathematical framework to study them in a rigorous way?

In this course, we will review how mathematicians build probability theory to study random phenomena.

## Section 1.1 Properties of Probability

### Fundamental Concepts

**Definition [Experiment]:**

Any procedure that can be infinitely repeated and has a well-defined set of possible outcomes.

**Definition [Random Experiment]:**

An experiment is said to be random if it has more than one possible outcomes.

**Definition [Sample Space]:**

Given a random experiment, the collection of all possible outcomes is called the sample space, denoted by S.


**Definition [Event]:**

Given a sample space S, an event A is a set that contains part of outcomes in S; that is, A ⊆ S.

**Definition [An event A has occurred]:**

When a random experiment is performed, if the outcome of the experiment is in A, then we say that the event A has occurred.


### Example 1

Throwing a fair 6-sided die

1. This is a random experiment
2. Sample space S={1,2,3,4,5,6}
3. Event A={1,2}
4. Throw the die, if the outcome is either 1 or
2, then A has occurred.


### An Intuitive Definition of Probability

**Problem:**

How to define the probability of an event A, (the chance of A occurring) An intuitive idea:

1. repeat the experiment a number of times, say n times
2. count the number of times that event A actually occurs, N(A)
- N(A)/n is called the relative frequency of event A in n repetitions of the experiment
- The number that N(A)/n goes to as n → ∞ is called the probability of event A and is denoted by P(A) = lim n→∞ N(A)/n

### Example 1 (Continued)

$$
S = {1, 2, 3, 4, 5, 6}, A = {1, 2}
$$

Outcome is either 1 or 2 ⇒ A occurs Numerical simulation by computer programs shows N(A)/n → 1/3, as n → ∞ Therefore, we have

$$
P(A) = 1/3
$$


### Set Theory (Algebra of Sets)

Set theory: fundamental role in probability theory

- Algebra [Reunion of broken parts]: the study of mathematical symbols and the rules for manipulating these symbols.
- Set: a collection of distinct elements
- ∅: the null or empty set

In the following, let A and B be two sets.

- A ⊆ B: A is a subset of B (every element of A is also an element of B).
- A ∪ B: the union of A and B (set of elements that belong to either A or B).
- A ∩ B: the intersection of A and B.
- A′: the complement of A in S is the set of all elements in S that are not in A.

- A1, A2, · · · , Ak are said to be
1. mutually exclusive if Ai ∩ Aj = ∅, i ≠ j
2. exhaustive if A1 ∪ A2 ∪ · · · ∪ Ak = S
3. mutually exclusive and exhaustive if 1 & 2 holds.
- Commutative laws:
$$
A ∪ B = B ∪ A, A ∩ B = B ∩ A
$$


- Associative Law:
$$
(A ∪ B) ∪ C = A ∪ (B ∪ C), (A ∩ B) ∩ C = A ∩ (B ∩ C) A C B S S B C A
$$


- Distributive law: A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)
- De Morgan’s law (A ∪ B)′ = A′ ∩ B′ , (A ∩ B)′ = A′ ∪ B′

### Example 1 (Continued)

Recall

$$
S = {1, 2, 3, 4, 5, 6}, A = {1, 2}
$$

Let

$$
B = {2, 3, 4}, C = {5, 6}
$$

What is A ∩ B, A ∩ (B ∪ C)?


### Definition of Probability (Probability Axioms)

**Definition [Probability]:**

A real-valued, set function P that assigns to each event A, which is a subset of the sample space S, a number P(A), is called the probability of the event A if the following properties are satisfied:

1. P(A) ≥ 0;
2. P(S) = 1;
3. if A1, A2, A3, · · · are countable and mutually exclusive
events P(A1 ∪ A2 ∪ · · · ) = P(A1) + P(A2) + · · · or equivalently, P(∪∞

$$
i=1Ai) = \sum_{i=1}^{\infty} P(Ai)
$$


### Probability Axioms

The Kolmogorov axioms are the foundations of probability theory introduced by Andrey Kolmogorov in 1933. Figure: Andrey Kolmogorov (25 April 1903 – 20 October 1987) was a Soviet mathematician who contributed to the mathematics of probability theory, topology, intuitionistic logic, turbulence, classical mechanics, algorithmic information theory and computational complexity.


### Properties of Probability

Property 1: For each event A, P(A) = 1 − P(A′).

$$
S =A ∪ A′, A ∩ A′ = ∅ 1 = P(S) = P(A ∪ A′) = P(A) + P(A′) ⇒ P(A) = 1 − P(A′
$$

Property 2: P(∅) = 0. By property 1 and take A′ = S.


Property 3: If events A and B are such that A ⊆ B, then P(A) ≤ P(B)

$$
B = B ∪ A = (B ∪ A) ∩ S = (B ∪ A) ∩ (A′ ∪ A) = (B ∩ A′) ∪ A note that (B ∩ A′) ∩ A = ∅ and P(B ∩ A′) ≥ 0 P(B) = P((B ∩ A′) ∪ A) = P(B ∩ A′) + P(A) ≥ P(A)
$$


Property 4: For each event A, P(A) ≤ 1.

$$
P(S) = 1 = P(A ∪ A′) = P(A) + P(A′) ≥ P(A)
$$

Property 5: For any two events A and B. P(A ∪ B) = P(A) + P(B) − P(A ∩ B)

$$
A ∪ B = (A ∪ B) ∩ S = (A ∪ B) ∩ (A ∪ A′) = A ∪ (A′ ∩ B) A ∪ B = A ∪ (A′ ∩ B), where A ∩ (A′ ∩ B) = ∅
$$


A B S P(A ∪ B) = P(A) + P(A′ ∩ B) (1)

$$
B = B ∩ S = B ∩ (A ∪ A′ B = (A ∩ B) ∪ (A′ ∩ B), where (A ∩ B) ∩ (A′ ∩ B) = ∅ P(B) = P(A ∩ B) + P(A′ ∩ B) (2)
$$

(1) + (2) ⇒ P(A ∪ B) = P(A) + P(B) − P(A ∩ B)


### Probability Space*

A probability space is a triple (S, F, P)

1. S: the sample space
2. F is a σ-algebra on S, a collection of subsets of S, and called
the event space • S ∈ F • F is closed under complement • F is closed under countable unions

3. P : F → [0, 1] is the probability measure such that
P(A) ≥ 0, ∀A ∈ F, P(S) = 1, P(∪∞

$$
i=1Ai) = \sum_{i=1}^{\infty} P(Ai)
$$

for countable and mutually exclusive A1, A2, · · · Note: This slide is included here for your possible interest but not included in the exam.


# Lecture 2


### Review of the Last Lecture

Key concepts and/or techniques:

- Random experiment, Sample space, Event and An event has occurred
- P(A) = lim n→∞ N(A)/n
- Set Theory
- Probability function is a function that assigns P(A) to an event A, A ⊆ S
1. P(A) ≥ 0
2. P(S) = 1
3. A1, A2, · · · are countable and mutually exclusive events
P(A1 ∪ A2 ∪ · · · ) = P(A1) + P(A2) + · · ·


## Section 1.2 Method of Enumeration


### Motivation

Why enumeration? For some cases, to define and calculate P(A) can be converted to count the number of outcomes in A → counting techniques. Assumption 1: S contains m possible outcomes

$$
ek, k = 1, 2, · · ·, m, i.e., S = {e1, e2, · · ·, em}.
$$

Assumption 2: The m outcomes are “equally likely”

$$
P({ek}) = 1 m, k = 1, · · ·, m.
$$

Extension of rolling die example.

$$
S={1,2,3,4,5,6}, P({k})=1 6, k=1,· · ·,6.
$$


Then

$$
P(A) = N(A) N(S),
$$

where N(X) is the number of outcomes in X ⊆ S.

- It can be verified P(A) is a well-defined probability function that satisfies the probability axioms.
- To calculate P(A) ⇔ to count the number of elements in A and in S under Assumptions 1& 2 ⇒ links to the counting techniques, e.g., the method of enumeration.

### Counting Techniques

**Problem:**

To develop techniques for counting the number of outcomes associated with the events of random experiments:

- permutation (ordered sampling with or without replacement)
- combination (unordered sampling without replacement)
- distinguishable permutation
- unordered sampling with replacement Assumption: a random experiment can be done by a sequential implementation of two or more sub-experiments.

### Multiplication Principle

**Problem:**

Consider that an experiment E can be done by a sequential implementation of 2 sub-experiments E1 and E2. → Experiment E1 → n1 outcomes → Experiment E2 → n2 outcomes → Experiment E1 → Experiment E2

$$
| {z } sequential implementation → n1n2 possible outcomes
$$


### Example 1

E: Test drugs A, B and placebo on rats. E1: select a rat from the cage which is either male or female, n1 = 2 E2: for each selected rat either drug A, drug B or placebo, n2 = 3

$$
In total there are n1 · n2 = 2 × 3 = 6 outcomes.
$$

Then the outcomes for the experiment are denoted by ordered pair: (F,A), (F,B), (F,P) (M,A), (M,B), (M,P) in total 6 = 2 × 3


### Permutation of n objects

**Problem:**

Consider that n positions are to be filled with n different objects. The task can be handled by multiplication principle. → position 1 → pos.2 → · · · → pos.n n n − 1 1

$$
in total n! = n(n − 1) · · · 2 · 1 arrangements (0! = 1)
$$

Definition: each of the n! arrangements of n different objects is called a permutation of n objects


### Permutation of n objects taken r at a time

**Problem:**

Consider that only r positions are to be filled with objects selected from n different objects. By multiplication principle → pos.1 → pos.2 → · · · → pos.r → n n − 1 n − r + 1

$$
in total nPr = n(n − 1) · · · (n − r + 1) = n! (n−r)! arrangements.
$$

Definition: Each of the nPr arrangements is called a permutation of n objects taken r at a time.


### Example 2

The number of possible 4-English letter words with different letters

$$
26P4 = 26 × 25 × 24 × 23 = 26! 22!
$$


### Ordered Sample and Ordered Sampling

**Definition [Ordered sample of size r]:**

If r objects are selected from a set of n different objects and if the order of selection is noted, then the selected set of r objects is called ordered sample of size r.

**Definition [Ordered sampling without replacement]:**

Occurs when an object is not replaced after it has been selected (nPr ).

**Definition [Ordered sampling with replacement]:**

Occurs when an object is selected and then replaced before the next object is selected (nr ).


### Example 2 (Revisited)

The number of 4-letter words with different letters 26P4 −→ ordered sampling without replacement The number of 4-letter words which can have the same letters 264 −→ ordered sampling with replacement


### Unordered Sample and Unordered Sampling

**Definition [Unordered sample of size r]:**

If r objects are selected from a set of n different objects and if the order of selection is NOT noted, then the selected set of r objects is called unordered sample of size r. We are interested in the number of subsets of size r, i.e., the number of unordered samples of size r, selected from a set of n different objects, when sampling without and with replacement:

- Unordered sampling without replacement (combination)
- Unordered sampling with replacement

### Combination of n objects taken r at a time

Motivation Sometimes, we are interested in the number of unordered samples of size r, selected from a set of n different objects, when sampling without replacement. Instead to solve the problem in a direct way, we solve the problem in an indirect way and we consider permutation of n objects taken r at a time by multiplication principle.


1. → pos.1 → pos.2 → · · · → pos.r →nPr
2. → drawing unordered samples of size r → X permutation of r objects r!

$$
⇒ X × r! =n Pr ⇒ X = nPr r! = n! r!(n − r)! ∆ =nCr nCr = n r = n n − r =nCn−r
$$

Definition: Each of the nCr unordered subsets is called a combination of n objects taken r at a time.


### Example 3

-  5P2 = 5 × 4. Alternatively, 5 2 × 2! = 5! 3!2!
$$
× 2! = 5 × 4 =5P2
$$

- The number of possible 5-card hands drawn from a deck of 52 playing cards is 52C5 = 52 5

### Distinguishable permutation of objects of two types

Motivation Consider permutation of n objects of two types: r of one type and (n − r) of the other type. Instead to solve the problem in a direct way, we solve the problem in an indirect way and we consider permutation of n different objects by multiplication principle.


### Distinguishable permutation

1. → pos.1 → pos.2 → · · · → pos.n → n!
2. → permutation of n objects of two types → X permutation of r objects of one type → r! permutation of (n − r) objects of the other type (n − r)!

$$
n! = X · r! · (n − r)! ⇒ X =nCr = n r
$$

Definition: Each of the nCr permutations of n objects of two types with r of one type and (n − r) of the other type.


### Example 4 and a Remark

**Question:**

Flip a coin 10 times and the sequence of heads and tails is observed. What is the number of possible 10 tuples with 4 heads and 6 tails? The number of possible 10 tuples with 4 heads and 6 tails is 10 4 because it is a distinguishable permutation of 10 objects of two types: 4 of one type and 6 of the other type. Remark: The number n r is often called binomial coefficients, because in binomial expansion (a + b)n

$$
= (a + b)(a + b) · · · (a + b) = n X r=0 n r ar bn−r
$$


### Distinguishable permutation of objects of m types

Consider a set of n objects of m types: n1 of one type, n2 of one type, · · · , nm of one type, where n1 + n2 + · · · + nm = n What’s the number of distinguishable permutation of these n objects?


1. permutation of n different objects n!
→ pos.1 → pos.2 → · · · → pos.n → n! 2. → permutation of n objects of m types → X permutation of n1 objects of type 1 → n1! . . . permutation of nm objects of type m → nm!

$$
n! = X · n1! · · · nm! ⇒ X = n! n1! · · · nm!,
$$

which is sometimes called the multinomial coefficient.


### Unordered Sampling with Replacement, page 24

Motivation Sometimes, we are interested in the number of unordered samples of size r, selected from a set of n different objects, when sampling with replacement. Instead to solve the problem in a direct way, we solve the problem in an indirect way and we convert it to a problem of distinguishable permutation of n + r − 1 objects of two types with r objects of one type and n −1 objects of the other type.


Example We are interested in the number of unordered samples of size

$$
2 selected from the set A = {1, 2, 3}, i.e., a set of 3 different
$$

objects, when sampling with replacement. Obviously, there are 6 different ways of doing this:

- 1,1
- 1,2
- 1,3
- 2,2
- 2,3
- 3,3 How to get the number 6 without listing all the possibilities?

Example We are interested in the number of unordered samples of size

$$
2 selected from the set A = {1, 2, 3}, i.e., a set of 3 different
$$

objects, when sampling with replacement. Any of the pairs in the above list can be represented by the number of 1’s (denoted by x1), 2’s (denoted by x2) and 3’s (denoted by x3) it contains.

- 1,1 → (x1, x2, x3) = (2, 0, 0)
- 1,2 → (x1, x2, x3) = (1, 1, 0)
- 1,3 → (x1, x2, x3) = (1, 0, 1)
- 2,2 → (x1, x2, x3) = (0, 2, 0)
- 2,3 → (x1, x2, x3) = (0, 1, 1)
- 3,3 → (x1, x2, x3) = (0, 0, 2) The number of unordered samples of size 2 selected from a set of 3 different objects when sampling with replacement is equal to the number of solutions to
$$
x1 + x2 + x3 = 2, with xi ∈ {0, 1, 2}.
$$


More generally, the number of unordered samples of size r selected

$$
from a set of n different objects, say A = {a1, a2, · · ·, an}, when
$$

sampling with replacement is equal to the number of solutions to

$$
x1 + x2 + · · · + xn = r, with xi ∈ {0, 1, · · ·, r}, i = 1, · · ·, n,
$$

where xi is the number of times that the ith object ai is selected. To count the number of solutions to the above equation, note that for each solution, we can define the following mapping: for any

$$
i = 1, · · ·, n, we replace xi ≥ 0 by xi vertical lines |, that is,
$$

- xi = 0, no vertical line
- xi = 1, one vertical line, i.e., |
- xi = 2, two vertical lines, i.e., ||
- xi = 3, two vertical lines, i.e., |||
- · · ·

For example, if r = 6, n = 4, and x1 = 2, x2 = 0, x3 = 3, x4 = 1, then the equation 2 + 0 + 3 + 1 = 6 can be represented by

$$
|| + +||| + | = ||||||.
$$

Therefore, each solution to x1 + x2 + · · · + xn = r, with

$$
xi ∈ {0, 1, · · ·, r}, i = 1, · · ·, n,, has unique representation using r
$$

vertical lines | and n − 1 plus signs +. This further implies that the number of unordered samples of size r selected from a set of n different objects when sampling with replacement is the distinguishable permutation of n + r − 1 objects of two types with r objects of one type and n − 1 objects of the other type and thus is equal to n + r − 1 r = n + r − 1 n − 1


### Example 5

**Question:**

A fair 6-sided die is rolled 10 times. How many possible unordered outcomes there? This question is actually concerned with the number of unordered

$$
sample of size r = 10 selected from a set of n = 6 different objects
$$

when sampling with replacement. Therefore, there are 6 + 10 − 1 10 = 15 10 possible unordered outcomes.


### Summary

For a set with n distinct elements, we draw r samples from the set in different ways: ordered sampling without replacement nPr ordered sampling with replacement nr unordered sampling without replacement n r unordered sampling with replacement n + r − 1 r Distinguishable permutation: permutation of n objects of two types with r of one type and n − r of the other type: n r


# Lecture 3


### Review of the Last Lecture

Key concepts and/or techniques:

- For random experiments that satisfy Assumption 1: S contains m possible outcomes
$$
ek, k = 1, 2, · · ·, m, i.e., S = {e1, e2, · · ·, em}.
$$

Assumption 2: The m outcomes are “equally likely”

$$
P({ek}) = 1 m, k = 1, · · ·, m.
$$

Then

$$
P(A) = N(A) N(S),
$$

where N(X) is the number of outcomes in X ⊆ S.


- Revisit enumeration methods by multiplication principle
- Permutation (ordered sampling with or without replacement)
- Combination (unordered sampling without replacement) and distinguishable permutation
- Unordered sampling with replacement For a set with n distinct elements, we draw r samples from the set in different ways: ordered sampling without replacement nPr ordered sampling with replacement nr unordered sampling without replacement n r unordered sampling with replacement n + r − 1 r
- Distinguishable permutation: permutation of n objects of two types with r of one type and n − r of the other type: n r

## Section 1.3 Conditional Probability


### Motivation Example

Consider a number of tulip bulbs Early(E) Late(L) Totals Red(R) 5 8 13 Yellow(Y) 3 4 7 Totals 8 12 20 Experiment 1: Select one bulb randomly.

- Sample space S = {all bulbs}.
- Assumption: all bulbs are “equally likely”.
$$
Consider the event R = {the selected bulb is red}, what is P(R)? P(R) = N(R) N(S) = 13 20
$$


Consider a number of tulip bulbs Early(E) Late(L) Totals Red(R) 5 8 13 Yellow(Y) 3 4 7 Totals 8 12 20 Experiment 2: Select one bulb from the ones that bloom early.

- Sample space reduces to E = {all bulbs that bloom early}.
- Assumption: all bulbs are “equally likely”.
$$
Consider the event R = {the selected bulb is red}, what is the probability of the event R, denoted by P(R|E)? P(R|E) = N(R ∩ E) N(E) = 5 8
$$

We have defined a new probability function associated with the reduced sample space E.


We study the problem of how to define a new probability function associated with a reduced sample space E ⊆ S, where S is the original sample space.

1. We have defined the probability function associated with the
reduced sample space E directly.

2. We can also define it by linking to the probability function
associated with the original sample space S.


Under the assumptions that

1. S is finite
2. All outcomes are “equally likely”
the above example give us the idea

$$
P(R|E) = N(R ∩ E) N(E) = N(R ∩ E)/N(S) N(E)/N(S) = P(R ∩ E) P(E)
$$

leading to the next definition


### Conditional Probability

**Definition:**

The conditional probability of an event A, given that the event B has occurred, is defined by

$$
P(A|B) = P(A ∩ B) P(B) provided that P(B) > 0.
$$

- B is the sample space for P(A|B)
- Independent of Assumptions 1 & 2 on the previous slide.

Conditional probability satisfies the probability axioms

1. P(A|B) ≥ 0.
2. P(B|B) = 1.
3. If A1, A2, A3, · · · are countable and mutually exclusive events,
then

$$
P(A1 ∪ A2 ∪ · · · |B) = P(A1|B) + P(A2|B) + · · ·
$$


### Example 2

$$
P(A) = 0.4, P(B) = 0.5, P(A ∩ B) = 0.3, P(A|B) = P(A ∩ B) P(B) = 0.3 0.5 = 0.6 P(B|A) = P(A ∩ B) P(A) = 0.3 0.4 = 0.75 Can P(A|B) > 1 or P(A|B) < 0?
$$


$$
P(A) = 0.4, P(B) = 0.5, P(A ∩ B) = 0.3, P(A|B) = P(A ∩ B) P(B) = 0.3 0.5 = 0.6 P(B|A) = P(A ∩ B) P(A) = 0.3 0.4 = 0.75 Can P(A|B) > 1 or P(A|B) < 0?
$$

No, P(A|B) is a probability function.


### Example 3 (Shooting Game)

**Question:**

25 balloons of which, 10 are yellow, 8 red, 7 green.

$$
A = {the first balloon shot is yellow} B = {the second balloon shot is yellow}
$$

What is the probability that the first two balloons shot are all yellow?

$$
P(A) = 10 25, P(B|A) = 9 24 ⇒ P(A ∩ B) = P(A)P(B|A) = 10 25 · 9 24
$$


### Multiplication Rule

**Definition:**

The probability that two events, A and B both occur is given by the multiplication rule

$$
P(A ∩ B) = P(A)P(B|A), provided P(A) > 0 or by P(A ∩ B) = P(B)P(A|B), provided P(B) > 0
$$


### Example 4

**Question:**

A bowl contains 10 chips in total, 7 blue and 3 red. Drawn 2 chips successively at random and without replacement. What is the probability that the 1st draw is red and the 2nd draw is blue?


blue: 7 red: 3

$$
A = {1st draw is red} B = {2nd draw is blue} P(A) = 3 10, P(B|A) = 7 9 P(A ∩ B) = P(B|A) · P(A) = 3 10 · 7 9 = 7 30
$$


### Multiplication Rule for Three Events

**Definition:**

The probability that three events, A, B and C all occur is given by the multiplication rule

$$
P(A ∩ B ∩ C) = P((A ∩ B) ∩ C) = P(A ∩ B)P(C|A ∩ B)
$$

where P(A ∩ B) = P(A)P(B|A)

$$
⇒ P(A ∩ B ∩ C) = P(A)P(B|A)P(C|A ∩ B)
$$

Induction principle can be used to derive the cases for more than three events.


### Example 5

**Question:**

Roll a pair of 4-sided dice and observe the sum of the dice

$$
A = {a sum of 3 is rolled} B = {a sum of 3 or a sum of 5 is rolled} C = {a sum of 3 is rolled before a sum of 5 is rolled}
$$

What are P(A), P(B), P(C)?


Consider P(A) and P(B):

$$
the sample space S = {(1, 1), (1, 2), · · ·, (4, 4)} P(A) = N(A) N(S) = 2 16, P(B) = N(B) N(S) = 6 16
$$

Consider P(C):

- Method 1 [by definition]: A. Figure out the simplified random experiment B. Figure out the corresponding sample space and the event

For A, repeat the experiment of rolling a pair of 4-sided dice and record the sum of dice. For each repetition, we keep rolling the dice till we see either a sum of 3 or a sum of 5. Then we stop because we have an answer to the problem whether a sum of 3 is rolled before a sum of 5 is rolled.


For instance Repetition 1 : 2, 4, 6, 3 Repetition 2 : 8, 6, 7, 4, 5 Repetition 3 : 6, 5 The sums other than 3 and 5 do not matter and we can remove them. Repetition 1: a sum of 3 first Repetition 2: a sum of 5 first Repetition 3: a sum of 5 first The problem reduces to flip a coin (that gives the sum either 3 or 5) and compute the probability that the sum is a 3.


For B, the reduced sample space

$$
Sr = (1, 2), (2, 1) (2, 3), (3, 2) (1, 4), (4, 1) give a sum of 3 or 5 P(C) = P({roll the pair of dice once and the sum is a 3}) = N({roll the pair of dice once and the sum is 3}) N(Sr) = 2 6
$$


- Method 2 [by conditional probability]:
$$
P(C) = P(A|B) = P(A ∩ B) P(B) = 2/16 6/16 = 2 6
$$

Note that the event “A|B” is the same as event “C”. This is because A. Event C is concerned with the cases where the sum is either a 3 or a 5. ‘B happened” means that the sum is either a 3 or a 5. B. If B happened then A|B is nothing but the event “roll the pair of dice (that gives the sum either 3 or 5) once, and the sum is 3”.


## Section 1.4 Independent Events


### Motivation

Motivation For certain pair of events, the occurrence of one of them does not change the probability of the occurrence of the other.


### Example 1

Experiment: flip a coin twice and observe the sequence of heads and tails.

$$
Sample space: S = {HH, HT, TH, TT}
$$

Assumption: the four outcomes are “equally likely” Events:

$$
A = {heads on the first flip} = {HH, HT} B = {tails on the second flip} = {HT, TT} C = {tails on both flips} = {TT}
$$


$$
P(A) = 2 4, P(B) = 2 4, P(C) = 1 4
$$

Given that C has occurred, then

$$
P(B|C) = 1 because C ⊂ B or P(B ∩ C) P(C) = P(C) P(C) = 1
$$

Given that A has occurred, then

$$
P(B|A) = P(B ∩ A) P(A) = 1/4 2/4 = 1 2 = P(B)
$$

Given that B has occurred, then

$$
P(A|B) = 1 2 = P(A)
$$


So we have

$$
P(B|A) = P(B), and P(A|B) = P(A)
$$

the occurrence of one of them does not affect the probability of the occurrence of the other. Leading to the definition of independent events.


### Independent Events

**Definition:**

Events A and B are independent if P(A ∩ B) = P(A)P(B). Otherwise, events A and B are called dependent events

- When P(A) ̸= 0, we have
$$
P(B|A) = P(B)
$$

- When P(B) ̸= 0, we have
$$
P(A|B) = P(A)
$$


### Example 2, page 38

**Question:**

A red die and a white die are rolled.

$$
S = {(1, 1), (1, 2), · · · }, N(S) = 36 A = {4 on the red die}, B = {sum of dice is odd}
$$

Assuming the two dice are fair. Are A and B independent?


A red die and a white die are rolled.

$$
S = {(1, 1), (1, 2), · · · }, N(S) = 36 A = {4 on the red die}, B = {sum of dice is odd}
$$

Assuming the two dice are fair. Are A and B independent?

$$
P(A) = 6 36, P(B) = 18 36, P(A ∩ B) = 3 36 P(A ∩ B) = 3 36 = P(A)P(B) = 6 36 · 18 36
$$

⇒ A and B are independent.


# Lecture 4


### Review of the Last Lecture

Key concepts and/or techniques:

- Conditional probability of an event A, given that event B has occurred, is defined by
$$
P(A|B) = P(A ∩ B) P(B)
$$

provided that P(B) > 0. Note: conditional probability is a probability function.

- Multiplication rule: if P(A) > 0, P(A ∩ B) = P(A)P(B|A), or
$$
if P(B) > 0, P(A ∩ B) = P(B)P(A|B)
$$

- Events A and B are independent if P(A ∩ B) = P(A)P(B). The occurrence of one of them does not change the probability of the occurrence of the other.

### Properties of Independent Events

**Theorem 1.4-1:**

A and B are independent, if and only if any pair of the following events are independent (a) A and B’ (b) A’ and B (c) A’ and B’ Proof:

$$
P(A) = P(A ∩ (B ∪ B′)) = P((A ∩ B) ∪ (A ∩ B′)) = P(A ∩ B) + P(A ∩ B′) = P(A)P(B) + P(A ∩ B′ P(A ∩ B′) = P(A)(1 − P(B)) = P(A)P(B′
$$

Note: P(E) = P(E ∩ F) + P(E ∩ F′)


### Independent Events

**Definition:**

Events A, B and C are mutually independent if

1. A, B, C are pairwise independent, i.e.,
P(A ∩ B) = P(A)P(B) P(A ∩ C) = P(A)P(C) P(B ∩ C) = P(B)P(C)

2. P(A ∩ B ∩ C) = P(A)P(B)P(C)
- multiplication rule for three independent events.

### Example 3, page 39

An urn contains four balls numbered 1,2,3,4 and we draw one ball randomly from the urn.

$$
A = {1, 2}, B = {1, 3}, C = {1, 4}
$$

Then are A, B, C mutually independent?


$$
P(A) =P(B) = P(C) = 1 2 P(A ∩ B) = P({1}) = 1 4 = P(A)P(B) P(A ∩ C) = P({1}) = 1 4 = P(A)P(C) P(B ∩ C) = P({1}) = 1 4 = P(B)P(C) P(A ∩ B ∩ C) = P({1}) = 1 4 ̸= P(A)P(B)P(C) = 1 8
$$

So A, B, C are pairwise independent but not mutually independent.


### Properties of Independent Events (Continued)

- Mutual independence can be extended to four or more events: Each pair, triple, quartet of the events are independent and moreover P(A1 ∩ · · · ∩ An) = P(A1) · · · P(An)
- If A, B, C are mutually independent, then
1. A and (B ∩ C) independent,
2. A′
and (B ∩ C′ ) independent,

3. A and (B ∪ C) independent,
4. A′
, B′ , C′ independent


1 ○A and (B ∩ C) independent

$$
P(A ∩ (B ∩ C)) = P(A)P(B)P(C) = P(A)P(B ∩ C) 2 ○A′ and (B ∩ C′) independent,
$$

By Theorem 1.4-1, 2 ○ ⇔ A and B ∩ C′ independent, and note that P(E) = P(E ∩ F) + P(E ∩ F′) P(A ∩ B ∩ C′ ) = P(A ∩ B) − P(A ∩ B ∩ C) = P(A)P(B) − P(A)P(B)P(C) = P(A)P(B)P(C′ ) = P(A)P(B ∩ C′


3 ○A and (B ∪ C) independent

$$
P(A ∩ (B ∪ C)) = P((A ∩ B) ∪ (A ∩ C)) = P(A ∩ B) + P(A ∩ C) − P((A∩B)∩(A∩C)) = P(A)P(B)+P(A)P(C)−P(A)P(B)P(C) =
$$

P(A)(P(B) + P(C) − P(B)P(C)) = P(A)P(B ∪ C) 4 ○A′, B′, C′ independent By Theorem 1.4-1, the pairwise independence is obvious and moreover, from 3 ○ ⇔ A′ and B′ ∩ C′ independent P(A′ ∩ (B′ ∩ C′ )) = P(A′ )P(B′ ∩ C′ ) = P(A′ )P(B′ )P(C′


- Many experiments consist of a sequence of n trials. If the outcomes of ith trial, in fact, does not have anything to do with the others, then events such that each is associated with a different trial should be independent in the probability sense. That is, if the event Ai is associated with the ith trial, i = 1, 2, · · · , n, then A1, A2, · · · , An are mutually independent and in particular P(A1 ∩ A2 ∩ · · · ∩ An) = P(A1) · · · P(An)

### Example 4, page 40

**Question:**

A fair 6-sided die is rolled six independent times. Let Ai = {a match on the ith roll, i.e., the side i is observed on the

$$
ith roll}, i = 1, 2, · · ·, 6. Let B = {at least one match occur}, what is P(B)? P(B) = 1 − P(B′) where B′ = {no matches occur in 6 rolls} = 1 − P(A′ 1 ∩ A′ 2 · · · ∩ A′ 6) since A′ 1 · · · A′ 6 are independent = 1 − P(A′ 1)P(A′ 2) · · · P(A′ 6) = 1 − 5 6)6
$$


## Section 1.5 Bayes’s Theorem


### A Motivation Example

Red: 2 White: 4 Red: 1 White: 2 Red: 5 White: 4 B1 B2 B3 Experiment: Select a bowl first, and then draw a chip from the selected bowl. Assumption: All chips are “equally likely” and moreover,

$$
P(B1) = 1 3, P(B2) = 1 6, P(B3) = 1 2.
$$

P(Bi ): the probability to select the ith bowl.


Question 1 Let R={draw a red chip}. What is P(R)?

$$
P(R) = P(S ∩ R), where S={all chips} = P((B1 ∪ B2 ∪ B3) ∩ R) = P((B1 ∩ R) ∪ (B2 ∩ R) ∪ (B3 ∩ R))
$$

= P(B1 ∩ R) + P(B2 ∩ R) + P(B3 ∩ R)

$$
= P(B1)P(R|B1) + P(B2)P(R|B2) + P(B3)P(R|B3) = 1 3 · 2 6 + 1 6 · 1 3 + 1 2 · 5 9 = 4 9
$$


Question 2 Suppose now that the outcome of the experiment is a red chip but we don’t know from which bowl the chip was drawn. We are interested in

$$
P(B1|R), P(B2|R), P(B3|R)
$$

From the definition of conditional probability, e.g., Consider

$$
P(Bi |R) = P(Bi ∩ R) P(R) = P(Bi)P(R|Bi) P(R), i = 1, 2, 3. P(B1|R) = 1 4, P(B2|R) = 1 8, P(B3|R) = 5 8
$$


### Bayes’ Theorem

Assume that

1. S is a sample space, and B1, B2, · · · , Bm are mutually
exclusive and exhaustive w.r.t the sample space S.

2. the prior probabilities of Bi is positive, i.e.,
$$
P(Bi) > 0, i = 1, · · ·, m.
$$

Then we have


B1 B2 B3 Bi A Bm (a) For any event A,

$$
P(A) = m X i=1 P(A ∩ Bi) = m X i=1 P(Bi)P(A|Bi)
$$

→ law of total probability (b) If P(A) > 0, then

$$
P(Bk|A) = P(Bk ∩ A) P(A), k = 1, · · ·, m P(Bk|A) = P(Bk)P(A|Bk)
$$

Pm

$$
i=1 P(Bi)P(A|Bi) → Bayes’ rule
$$


P(Bk) → prior probability P(A|Bk) → likelihood of Bk, A is called a data P(Bk|A) → posterior probability


### Example 2, page 45

A Pap smear is a screening test used to detect cervical cancer. Let

- C+ = {a woman has cervical cancer},
$$
C− = {a woman does not have cervical cancer}
$$

- T+ = {the test is positive}, T− = {the test is negative}
- false negative probability P(T−|C+) = 0.16
- false positive probability P(T+|C−) = 0.10
- cervical cancer probability P(C+) = 0.00008 Question: What is P(C+|T+)? P(C+ |T+ ) = P(C+ ∩ T+) P(T+) = P(C+)P(T+|C+) P(T+ ∩ C+) + P(T+ ∩ C−) = P(C+)P(T+|C+)
$$
P(C+)P(T+|C+) + P(C−)P(T+|C−) = (0.00008)(0.84)
$$

(0.00008)(0.84) + (0.99992)(0.10) = 0.000672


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
2. P(A ∩ B ∩ C) = P(A)P(B)P(C)
Many properties hold.


Key concepts and/or techniques:

- Bayes’ Theorem B1 B2 B3 Bi A Bm (a) For any event A,
$$
P(A) = m X i=1 P(A ∩ Bi) = m X i=1 P(Bi)P(A|Bi)
$$

→ Law of total probability (b) If P(A) > 0, then

$$
P(Bk|A) = P(Bk ∩ A) P(A), k = 1, · · ·, m P(Bk|A) = P(Bk)P(A|Bk)
$$

Pm

$$
i=1 P(Bi)P(A|Bi) → Bayes’ rule
$$


## Chapter 2 Discrete Distribution


## Section 2.1 Random Variable of the Discrete Type


### Motivations

1. Flip a coin.
2. Select a color from 256 colors.
original sample space new and numeric sample space S ↔ S

$$
S = {H, T} ↔ {1, 0} S = {R, G, · · ·, B} ↔ {1, 2, · · ·, 256} nonnumeric numeric
$$

There are other motivations ...


### Random Variable (RV)

**Definition [Random Variable]:**

Given a random experiment with sample space S, a function X : S → S ⊆ R that assign one real number X(s) = x to each s ∈ S is called a Random Variable (RV).

- S denote the range of X: S = {x|X(s) = x, s ∈ S}.

### Understand a RV

**Question:**

What’s the relation between S and X? What’s the relation between S and S? X : S → S

- RV defines a new random experiment with a numeric sample space S
- If X is one to one, then old random experiment with S ⇔ new random experiment with S
- If X is not one to one, then old random experiment with S ⇎ new random experiment with S (example will be given later)
- Repeat the new random experiment is now to generate a number “randomly” from S

### Example 1

The old random experiment is to roll a die with a, b, c, d, e, f on

$$
each side of the die with sample space S = {a, b, c, d, e, f }
$$

1. define a RV: X(a) = 1, · · · , X(f ) = 6
$$
X: S = {a, b, c, d, e, f } → S = {1, 2, 3, 4, 5, 6}
$$

the new random experiment is to roll a die with 1, 2, 3, 4, 5, 6 on each side of the die

2. the old random experiment with sample space S ⇐⇒ the new
random experiment with numeric sample space S

3. repeat the new random experiment is to generate a number
$$
“randomly” from S = {1, 2, 3, 4, 5, 6}
$$


### Some Conventions

- uppercase letters, e.g. X,Y ,Z → RVs
- lowercase letters, e.g. x,y,z → the numeric values that RV X,Y ,Z can take, respectively For a given random experiment, two probability functions are involved through X : S → S,
- PS (·): the probability function associated with S
- P(·): the probability function associated with S For any x ∈ S,
$$
P(X = x) ∆ = P({X = x}) = PS ({s|X(s) = x, s ∈ S}) P(X ∈ A) ∆ = P({X ∈ A}) = PS ({s|X(s) ∈ A, s ∈ S})
$$


### Example 1, continued

The old random experiment is to roll a die with a, b, c, d, e, f on

$$
each side of the die with sample space S = {a, b, c, d, e, f }
$$

1. define a RV: X(a) = 1, · · · , X(f ) = 6
$$
X: S = {a, b, c, d, e, f } → S = {1, 2, 3, 4, 5, 6}
$$

the new random experiment is to roll a die with 1, 2, 3, 4, 5, 6 on each side of the die

2. the old random experiment with sample space S ⇐⇒ the new
random experiment with numeric sample space S

3. repeat the new random experiment is to generate a number
$$
randomly from S = {1, 2, 3, 4, 5, 6}
$$

4. Let x = 1 and A = {1, 2}
$$
P(X = 1) ∆ = P({X = 1}) = PS ({s|X(s) = 1, s ∈ S}) = PS ({a}) P(X ∈ A) ∆ = P({X ∈ A}) = PS ({s|X(s) ∈ A, s ∈ S}) = PS ({a, b})
$$


### Discrete Random Variable

**Definition:**

Recall that S denote the range of X: S = {x|X(s) = x, s ∈ S}. A RV X is said to be discrete if its range S is finite or countably infinite.


### Example 1, continued

The old random experiment is to roll a die with a, b, c, d, e, f on

$$
each side of the die with sample space S = {a, b, c, d, e, f }
$$

1. define a RV: X(a) = 1, · · · , X(f ) = 6
$$
X: S = {a, b, c, d, e, f } → S = {1, 2, 3, 4, 5, 6}
$$

2. X is discrete, because S is finite, i.e., it contains a finite
number of outcomes Remark: When computing P(X ∈ A), it is obviously inconvenient

$$
to compute as follows P(X ∈ A) = PS ({s|X(s) ∈ A, s ∈ S}). To
$$

address this issue, we introduce a new concept that is irrespective of the specific context of the original random experiment.


### Probability Mass Function (pmf)

**Definition:**

Suppose that X is a RV with range S. Then a function f (x) : S → (0, 1] is called pmf, if

1. f (x) > 0, x ∈ S.
2. P x∈S

$$
f (x) = 1.
$$

3. P(X ∈ A) =
P x∈A f (x), A ⊆ S, which defines the probability function for an event A.

$$
In particular, taking A = {x} yields the probability of X = x, i.e., P(X = x) = f (x)
$$


We often extend the domain of f (x) from S to R and let

$$
f (x) = 0, x /
$$

∈ S. In this case, S is called the support of f (x).

**Definition:**

Suppose that X is a RV with range S. Then a function f (x) : R → [0, 1] is called pmf, if

1. f (x) ≥ 0, x ∈ R.
2. P x∈S

$$
f (x) = 1.
$$

3. P(X ∈ A) =
P x∈A f (x), A ⊆ S.


### Example 1, continued

The old random experiment is to roll a die with a, b, c, d, e, f on

$$
each side of the die with sample space S = {a, b, c, d, e, f }
$$

1. define a RV: X(a) = 1, · · · , X(f ) = 6
$$
X: S = {a, b, c, d, e, f } → S = {1, 2, 3, 4, 5, 6}
$$

2. X is discrete, because S is finite, i.e., it contains a finite
number of outcomes

3. pmf f (x) = 1
6, x ∈ S, and f (x) = 0, x / ∈ S


### Uniform Distribution

**Definition [uniform distribution]:**

A RV X is said to have a uniform distribution if

$$
f (x) = constant for x ∈ S
$$


### Example 2

Question: Roll a fair four-sided die twice and let X be the maximum of the two outcomes. Find the pmf of X, f (x).

1. The sample space S for rolling a fair four-sided die twice is
$$
S = {(d1, d2)|d1 = 1, 2, 3, 4; d2 = 1, 2, 3, 4}
$$

2. For any s = (d1, d2) ∈ S, X(s) = max{d1, d2}. Clearly, this
$$
RV is not one-to-one! and the range of X, i.e., S = {1, 2, 3, 4}
$$

3. To find f (x), the pmf of X, is to find the value of
$$
f (x) = P(X = x) for x ∈ S, i.e., x = 1, 2, 3, 4: f (1) = P(X = 1) = PS ({(1, 1)}) = 1/16, f (2) = P(X = 2) = PS ({(1, 2), (2, 1), (2, 2)}) = 3/16, f (3) = P(X = 3) = PS ({(1, 3), (3, 1), (2, 3), (3, 2), (3, 3)}) = 5/16, f (4) = P(X = 4) = PS ({(1, 4), (4, 1), (2, 4), (4, 2), (3, 4), (4, 3), (4, 4)}) = 7/16,
$$


### Line Graph and Probability Histogram

**Definition [Line Graph]:**

A line graph of the pmf f (x) : S → (0, 1] of a RV X is a graph having a vertical line segment drawn from (x, 0) to (x, f (x)) at each x ∈ S

**Definition [Probability Histogram]:**

If a RV X with range S that only contains integers, then a probability histogram of the pmf f (x) : S → (0, 1] is a graph having a rectangle of height f (x) and a base of length 1, centered at x, for each x ∈ S.


### Example 2, continued


### Cumulative Distribution Function (cdf)

**Definition [cdf]:**

The function F(x) : R → [0 1]:

$$
F(x) = P(X ≤ x)
$$

is called the cumulative distribution function (cdf).

1. F(x) is nondecreasing and moreover,
P(X ≤ x) = X x′≤x,x′∈S f (x′ ).

2. relation between the probability function and the cdf
$$
P(a < X ≤ b) = F(b) − F(a)
$$


### Example 1, continued

The old random experiment is to roll a die with a, b, c, d, e, f on

$$
each side of the die with sample space S = {a, b, c, d, e, f }
$$

1. define a RV: X(a) = 1, · · · , X(f ) = 6
$$
X: S = {a, b, c, d, e, f } → S = {1, 2, 3, 4, 5, 6}
$$

2. X is discrete, because S is finite, i.e., it contains a finite
number of outcomes

3. pmf f (x) = 1
6, x ∈ S, and f (x) = 0, x / ∈ S

4. cdf
$$
F(x) = P(X ≤ x) = X x′≤x,x′∈S f (x′ = 0, x < 1 k 6, k ≤ x < k + 1, k = 1, 2, 3, 4, 5 1, x ≥ 6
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
A = {1, 2, 3} → 1 dollar B = {4, 5} → 2 dollars C = {6} → 3 dollars
$$


1. This defines explicitly a RV X : S → S, where
$$
S = {1, 2, 3, 4, 5, 6} and S = {1, 2, 3}. for s ∈ A = {1, 2, 3}, X(s) = 1 for s ∈ B = {4, 5}, X(s) = 2 for s ∈ C = {6}, X(s) = 3
$$

The RV X represents the payment the player receives and is NOT one-to-one!


### Motivation Example, continued

2. The RV X is discrete.
3. pmf of X:
$$
f: S → (0, 1] S = {1, 2, 3} f (x) = 4 − x 6, x = 1, 2, 3.
$$


**Question:**

The man charges the player 2 dollars for each play. Can the man make profit if the game is repeated for a large number of times?


4. payment of
1 2 3 occur 3 6 2 6 1 6 of the times.

5. average payment is
1 · 3 6 + 2 · 2 6 + 3 · 1 6 = 10 6 = 5 3 so the man can earn 2 − 5 3 = 1 3 per play on average


### Mathematical Expectation

More generally, we are interested in the average value of a function of X, say g(X).

**Definition [Mathematical Expectation]:**

Assume X is a discrete RV with range S and f (x) is its pmf. If P x∈S g(x)f (x) exists, then it’s called the mathematical expectation of g(X) and is denoted by E[g(X)] = X x∈S g(x)f (x)


### Motivation Example, revisited

4. payment of
1 2 3 occur 3 6 2 6 1 6 of the times.

5. average payment is
1 · 3 6 + 2 · 2 6 + 3 · 1 6 = 10 6 = 5 3 so the man can earn 2 − 5 3 = 1 3 per play on average

6. Formally, the average payment is given by
$$
E(X) = X x∈S xf (x) = 1 · 3 6 + 2 · 2 6 + 3 · 1 6 = 10 6 = 5 3
$$


# Lecture 7


### Review of the Last Lecture

Key concepts and/or techniques:

- Mathematical Expectation:
**Definition [Mathematical Expectation]:**

Assume that X is a discrete RV with range S and f (x) is its pmf. If P x∈S g(x)f (x) exists, then it’s called the mathematical expectation of g(X) and is denoted by E[g(X)] = X x∈S g(x)f (x) Property[Mathematical Expectation] Mathematical expectation is a linear operator, i.e., E[c1g1(X) + c2g2(X)] = c1E[g1(X)] + c2E[g2(X)]


**Definition [Special mathematical expectation]:**

E[g(X)] = X x∈S g(x)f (x)

$$
g(X) = X → Mean (X − E[X])2 → Variance
$$

Xr → Moment etX

$$
, for |t| < h, → Mgf:M(t) = M(0) = 1 M′ (0) = E[X] M′′ (0) = E[X2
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

Let X be a RV associated with a Bernoulli experiment with the probability of success p.

- RV: X : S → S, where S = success, failure .
$$
Define X(success) = 1, X(failure) = 0, and thus S = {0, 1}
$$

- pmf of X : f (x) : S → (0, 1]
$$
f (x) = px (1 − p)1−x, x ∈ S
$$

Then we say X has a Bernoulli distribution with probability of success p.


Mathematical expectations:

1. E[X]
2. Var[X]
3. M(t) = E[etX ]

Mathematical expectations:

1. E[X] =
P x∈S

$$
xf (x) = 0 · (1 − p) + 1 · p = p 2.
$$

Var[X] = E[(X − E[X])2 ] = X x∈S (x − p)2 f (x) = p2 (1 − p) + (1 − p)2 p = (1 − p)p

3. Mgf: M(t) = E[etX ] = et · p + (1 − p), t ∈ (−∞, ∞)

### Bernoulli Trials

If a Bernoulli experiment is performed n times

1. independently, i.e., all trials are independent
2. the probability of success, say p, remains the same from
trial to trial. then these n repetitions of the Bernoulli experiment is called n Bernoulli trials.


### Example 1

For a lottery, the probability of winning is 0.001. If you buy the lottery for 10 successive days, that corresponds to 10 Bernoulli trials with the probability of success p = 0.001.


### Random sample of size n from a Bernoulli

distribution In a sequence of n Bernoulli trials, let Xi denote the Bernoulli RV associated with the ith trial. An observed sequence of n Bernoulli trials will be n-tuple of zeros and ones, which is called a random sample of size n from a Bernoulli distribution.


### Example 2, page 74

Lottery ticket and 20% are winners. Assuming independence between purchasing different tickets. If 5 tickets are purchased and the observed sequence is (0, 0, 0, 1, 0) (a random sample of size 5), what is probability of this sample?


Recall that if all trials are independent and let Ai be the event associated with the ith trial. Then A1, A2, · · · , An are independent and thus P(A1 ∩ A2 ∩ · · · ∩ An) = n Y i=1 P(Ai ) Therefore, the probability is 0.2(0.8)4 according to multiplication principle for independent events.


### Binomial Distribution

We are interested in the number of successes in n Bernoulli trials. The order of the occurrences is not considered. Let X be the number of successes in n Bernoulli trials with its

$$
range S = {0, 1, 2, · · ·, n}. Find the pmf of X.
$$

1. A Bernoulli (success-failure) experiment is performed n times.
2. The n trials are independent and thus A1, A2, · · · , An are
independent and then P(A1 ∩ A2 ∩ · · · ∩ An) = Qn i=1 P(Ai ), where Ai is the event associated with ith trial.

3. The probability of success for each trial is p.

4. If x ∈ S successes occur, the number of ways of selecting
x successes in n Bernoulli trials is n x = n! x!(n−x)!.

5. Since Bernoulli trials are independent, the probability of each
way is px (1 − p)n−x .

6. Finally, we have
$$
f (x) = P(X = x) = n x px (1 − p)n−x, x = 0, 1, · · ·, n
$$


**Definition [Binomial distribution]:**

A RV X is said to have a binomial distribution, if the range

$$
S = {0, 1, · · ·, n} and the pmf f (x) = n x px (1 − p)n−x, x = 0, 1, · · ·, n
$$

and denoted by X ∼ b(n, p), where the constants n, p are parameters of the distribution. It is called the binomial distribution because of its connection with binomial expansion (a + b)n = n X x=0 n x ax bn−x

$$
with a = p, b = 1 − p
$$


### Example 2 [revisited]

If X is the number of winning tickets among 5 tickets that are purchased. What is the probability of purchasing 2 winning tickets?

$$
X ∼ b(5, 0.2), f (2) = P(X = 2) = 5 2 (0.2)2 (0.8)3.
$$


### Mgf of Binomial Distribution

Let X ∼ b(n, p). Then by definition,

$$
M(t) = E[etX ] = n X x=0 etx n x px (1 − p)n−x = n X x=0 n x (pet)x (1 − p)n−x = [(1 − p) + pet ]n − ∞ < t < ∞
$$

From the expansion of (a + b)n = n X x=0 n x ax bn−x with a = pet , b = 1 − p


**Question:**

What is the use of mgf? M′ (t) = n[(1 − p) + pet ]n−1 pet ⇒ M′

$$
(0) = E[X] = np M′′
$$

(t) = n(n − 1)[(1 − p) + pet ]n−2 p2 e2t + n[(1 − p) + pet ]n−1 pet M′′ (0) = E[X2 ] = n(n − 1)p2 + np Var[X] = E[X2 ] − (E[X])2 = n2 p2 − np2 + np − n2 p2 = np(1 − p) By the way, when n = 1 in b(n, p), the binomial distribution reduces to Bernoulli distribution denoted by b(1, p).


### cdf of Binomial Distribution

$$
F(x) = P(X ≤ x) = X y∈{X≤x} f (y) = [x] X y=0 n y py (1 − p)n−y,
$$

where x ∈ (−∞, ∞) and [x] is the largest integer ≤ x.


### Example 3

A kind of chicken are raised for laying eggs. Let p = 0.5 be the probability that the newly hacked chick is a female. Assuming independence, let X be the number of female chicken out of 10 newly hatched chicks selected at random. P(X ≤ 5)?

$$
P(X = 6)? P(X ≥ 6)?
$$


Then X ∼ b(10, 0.5) P(X ≤ 5) = 5 X x=0 10 x 0.5x 0.55−x

$$
P(X = 6) = 10 6 0.56 0.54 P(X ≥ 6) = 1 − P(X ≤ 5)
$$


# Lecture 8


### Review of the Last Lecture

Key concepts and/or techniques:

- Binomial distribution: We are interested in the number of successes in n Bernoulli trials.
**Definition [Binomial distribution]:**

A RV X is said to have a binomial distribution with n Bernoulli trials and the probability of success p, if the

$$
range space S = {0, 1, · · ·, n} and the pmf f (x) is in the form of f (x) = n x px (1 − p)n−x, x = 0, 1, · · ·, n.
$$

We can simply denote it by X ∼ b(n, p).


## Section 2.5 Negative Binomial Distribution


### Negative Binomial Distribution

Description: We are interested in the number of Bernoulli trials until exactly r successes occur, where r is a fixed positive integer. Define a RV X to denote the trial number at which the rth success

$$
is observed. Then X has the range S = {r, r + 1, · · · }.
$$

Let f (x) denote the pmf of X. Then recall f (x) = P(X = x)


$$
f (x) = P({at the xth trial, the rth success is observed}) = P({for the first x − 1 trials, r − 1 success have been observed | {z } A
$$

∩ {at the xth trial, the outcome is a success

$$
| {z } B }) = P(A ∩ B) = P(A)P(B)(because A and B are independent) P(A) = x − 1 r − 1 pr−1 (1 − p)x−r, P(B) = p
$$

Therefore

$$
f (x) = x − 1 r − 1 pr (1 − p)x−r, x = r, r + 1, · · ·
$$


**Definition [Negative Binomial Distribution]:**

A RV X is said to have a negative binomial distribution with the probability of success p and the number of successes r

$$
we are interested in, if the range S = {r, r + 1, · · · } and the
$$

pmf f (x) is in the form of

$$
f (x) = x − 1 r − 1 pr (1 − p)x−r, x = r, r + 1, · · ·.
$$

This distribution gets its name due to the negative binomial series (1 − w)−r = ∞ X x=r x − 1 r − 1 wx−r

$$
, |w| < 1
$$


### Geometric Distribution

**Definition [Geometric Distribution]:**

A RV X is said to have a geometric distribution with the

$$
probability of success p, if the range S = {1, 2, · · · } and the
$$

pmf f (x) is in the form of

$$
f (x) = p(1 − p)x−1, x = 1, 2, · · ·.
$$

For a positive integer k,

$$
P(X > k) = ∞ X x=k+1 p(1 − p)x−1 = (1 − p)kp 1 − (1 − p) = (1 − p)k P(X ≤ k) = \sum_{x=1}^{k} p(1 − p)x−1 = 1 − P(X > k) = 1 − (1 − p)k
$$


### Example 1, page 83

Biology students are checking eye color of fruit flies. For each fly,

$$
P(white) = 1 4, P(red) = 3 4.
$$

Assume the observations are independent Bernoulli trials. To observe 1 white fly, what’s the probability one has to check at least 4 flies? at most 4 flies? 4 flies?


We define X to be the number of fruit flies one has to check until the first white-eye fly is observed. Then X has the geometric distribution with probability of success 1/4. So the probability one has to check

$$
at least 4 flies? −→ P(X ≥ 4) = P(X > 3) = (1 − 1 4)3 = (3 4)3 at most 4 flies? −→ P(X ≤ 4) = 1 − (1 − 1 4)4 4 flies? −→ P(X = 4) = 1 4 · (3 4)3
$$


### Mathematical Expectations of Negative Binomial

Distribution Mean and Variance Mean : E[X] = r p Variance : Var[X] = E[X2 ] − (E[X])2 = r(1 − p) p2 can be calculated by using the mgf Mgf : M(t) = E[etX ] = (pet)r [1 − (1 − p)et]r , for (1 − p)et < 1 which can be obtained by using the negative binomial series (1 − w)−r = ∞ X x=r x − 1 r − 1 wx−r

$$
, |w| < 1
$$


## Section 2.6 Poisson Distribution


### Motivation

Description: There are experiments that result in counting the number of times that particular events occur within a given period or for a given physical object:

- the number of flaws in a 100 feet long wire.
- the number of customers that arrive at a ticket window between 7:00-8:00 pm. Counting such events can be seen as observations of a RV associated with an approximate Poisson process (APP).

### Approximate Poisson Process (APP)

**Definition [Approximate Poisson Process (APP)]:**

Let the number of occurrences of some event in a given continuous interval be counted. Then we have an APP with parameter λ > 0 if (a) The number of occurrences in non-overlapping subintervals are independent. (b) The probability of exactly one occurrence in a sufficiently short subinterval of length h is approximately λh. (c) The probability of two or more occurrences in a sufficiently short subinterval is essentially 0.


### Poisson Distribution

Consider a random experiment described by APP. Let X denote the number of occurrences in an interval with length 1. We aim

$$
to find an approximation for f (x) = P(X = x) with x = 0, 1, 2, · · ·.
$$

To this goal,

1. Partition the unit interval into n equally spaced subintervals.
1 n 1 n 1 n

2. If n is sufficiently large (n >> x), P(X = x) can be
approximated by the probability that exactly x of these n subintervals each has one occurrence.


2.1 By condition (c), the probability of two or more occurrences in any sufficiently short subinterval is 0. [n Bernoulli experiments.] 2.2 By condition (b), the probability of one occurrence in any subinterval (with length 1 n ) is approximately λ1 n . [Same probability of success λ1 n .] 2.3 By condition (a), the n Bernoulli experiments are independent. [n Bernoulli trials with probability of success λ1 n .] Therefore occurrence and nonoccurrence in the n subintervals are n Bernoulli trials with probability of success λ n


3. Therefore, P(X = x) can be approximated by the probability
of having x successes in these n Bernoulli trials for b(n, p = λ n ) n! x!(n − x)! λ n )x (1 − λ n )n−x

4. Let n → ∞. Then
lim n→∞ n! x!(n − x)! λ n )x (1 − λ n )n−x = lim n→∞ n! (n − x)!nx · λx x! (1 − λ n )n (1 − λ n )−x


Noting lim n→∞ n! (n − x)!nx = 1 lim n→∞ (1 − λ n )n = e−λ , lim n→∞ (1 − λ n )−x = 1 We have

$$
P(X = x) = lim n→∞ n! (n − x)!nx · λx x! (1 − λ n)n (1 − λ n)−x = λx e−λ x!
$$


It can be verified

$$
f (x) = λx e−λ x!, x = 0, 1,, · · · is a well-defined pmf.
$$

**Definition [Poisson Distribution]:**

A RV X is said to have a Poisson distribution with the pa-

$$
rameter λ, if the range S = {0, 1, · · ·, } and the pmf f (x) is in the form of f (x) = λx e−λ x!, x = 0, 1,, · · ·.
$$

We can simply denote it by X ∼ Poisson(λ).

**Question:**

What’s the implication of λ?


### Mean and Variance

The mgf of a Poisson distributed RV X is

$$
M(t) = E[etX ] = ∞ X x=0 etx λx e−λ x! = e−λ ∞ X x=0 (λet)x x! = e−λ · eλet = eλ(et −1) M′ (t) = λet eλ(et −1) ⇒ M′ (0) = λ M′′ (t) = λet eλ(et −1) + λ2 e2t eλ(et −1) ⇒ M′′ (0) = λ + λ2 = E[X2 E[X] = M′ (0) = λ
$$

Var[X] = E[X2 ] − (E[X])2 = λ + λ2 − λ2 = λ λ is the mean and variance of X ∼ Poisson(λ): the average number of occurrences in the unit interval!


### Example 1, page 91

**Question:**

In SZ, telephone calls to 110 come on the average of 2 calls every 3 minutes. If one models with APP, what’s the probability of 5 or more calls arrive in a 9-minute period? Let X denote the number of calls in a 9-minute period, which is the unit interval for the problem. Then X ∼ Poisson(λ). We need to determine λ.

$$
E[X] = 6 = λ =⇒ f (x) = 6x e−6 x!
$$

Therefore,

$$
P(X ≥ 5) = 1 − P(X ≤ 4) = 1 − 4 X x=0 6x e−6 x!
$$


# Lecture 9


### Review of the Last Lecture

Key concepts and/or techniques:

- Negative binomial distribution with parameter p and r: the number of Bernoulli trials at which the rth success is observed, and its pmf takes the form of pmf: f (x) = x − 1 r − 1 pr (1 − p)x−r
$$
, x ∈ S = {r, r + 1, · · · }
$$

- Poisson distribution with parameter λ > 0: the number of occurrences of an event in a unit interval and its pmf takes the form of pmf: f (x) = λx e−λ x!
$$
, x ∈ S = {0, 1, · · · }
$$


## Chapter 3 Continuous Distribution


## Section 3.1 Random Variable of Continuous Type


### Continuous RV

Recall that a RV X : S → S is called a discrete RV if S contains finite or countably infinite number of outcomes. Now we consider RVs with S that is an interval or unions of intervals, which are quite common (e.g., velocity of a vehicle traveling along the high way)


### Discrete RV vs. Continuous RV

RV X is a function X : S → S ⊆ R Discrete RV: pmf f (x) : S → (0, 1]

1. f (x) > 0
2. P x∈S f (x) = 1

3. P(X ∈ A) =
P x∈Af (x) Continuous RV:


### Continuous RV and Probability Density Function

Continuous RV A RV X : S → S with S being an interval or unions of intervals is said to be a continuous RV. Probability Density Function (pdf) For a continuous RV X with range S, if there exists a function f (x):S → (0, ∞) such that

1. f (x) > 0, x ∈ S
2. R S f (x)dx = 1

3. If [a, b] ⊆ S
P(a ≤ X ≤ b) ∆ = Z b a f (x)dx then f is called the probability density function (pdf).


### Discrete RV vs. Continuous RV

RV X is a function X : S → S ⊆ R Discrete RV: pmf f (x) : S → (0, 1]

1. f (x) > 0
2. P x∈S f (x) = 1

3. P(X ∈ A) =
P x∈Af (x) Continuous RV: pdf f (x) : S → (0, ∞)

1. f (x) > 0
2. R S f (x)dx = 1

3. P(X ∈ A) =
R Af (x)dx


### Interpretation of pdf

**Interpretation:**

1. For [a, b] ⊆ S,
P(a ≤ X ≤ b) = Z b a f (x)dx f(x) x area is P(a ≤ X ≤ b)


**Interpretation:**

2. For [x, x + δ] ⊆ S with δ > 0,
P(x ≤ X ≤ x + δ) = Z x+δ x f (t)dt ≈ f (x)δ f(x) x x x + δ δ can be viewed as the probability mass per unit length near x f(x)


### Remarks

1. We often extend the domain of f (x) from S to R and let
$$
f (x) = 0, x /
$$

∈ S. In this case, f (x) : R → [0, ∞) and S is called the support of X. f (x) ≥ 0, x ∈ R R ∞ −∞ f (x)dx = 1 P(a ≤ X ≤ b) = R b a f (x)dx


2. For any single value a, P(X = a) =
R a a f (x)dx = 0. Therefore, including or excluding the end points of an interval has no effect on its probability:

$$
P(a ≤ X ≤ b) = P(a < X ≤ b) = P(a ≤ X < b) = P(a < X < b)
$$

3. pdf needs not to be continuous
$$
f (x) = 1 2, 0 < x < 1, 2 < x ≤ 3 0, otherwise
$$

4. pdf needs not to be bounded, e.g., the Gamma distribution

### Cumulative distribution function

**Definition:**

cdf F(x) : R → [0, 1]

$$
F(x) = P(X ≤ x) = Z x −∞ f (t)dt
$$

1. F(x) is nondecreasing
2. relation between the probability function and the cdf
P(a ≤ X ≤ b) = F(b) − F(a)

3. relation between the pdf and the cdf
$$
f (x) = F′ (x)
$$

for those values of x at which F(x) is differentiable


### Example 1 [Uniform Distribution]

Let the RV X denote the outcome when a point is selected

$$
randomly from [a, b] with −∞ < a < b < ∞.
$$

Define the pdf of X

$$
f (x) = 1 b−a, a ≤ x ≤ b 0, otherwise
$$

What is the cdf of X?

$$
F(x) = 0, x < a x−a b−a, a ≤ x ≤ b 1, x > b
$$


### Uniform Distribution

For any x ∈ [a, b], P(X ≤ x) = P(a ≤ X ≤ x) = x − a b − a implies the probability of selecting a point from the interval [a, x] is proportional to the length of [a, x]. Such distribution is called uniform distribution and denoted by X ∼ U(a, b). For example, let X ∼ U(0.1, 0.2) 10 f(x) 0.1 0.2 x F(x) x 1 0.1 0.2

$$
f(x)>1?
$$


### Example 2, page 96

Let Y be a continuous RV with pdf g(y) = 2y, 0 < y < 1. What is the cdf of Y , P(1 2 < Y ≤ 3 4), P(1

$$
4 < Y < 2)? G(y) = P(Y ≤ y) = Z y −∞ g(t)dt = 0, y ≤ 0 y2, 0 < y < 1 1, y ≥ 1 1 2 1 1 1 g(y) G(y) y y P(1 2 < Y ≤ 3 4) = G(3 4) − G(1 2) = 5 16 P(1 4 < Y < 2) = G(2) − G(1 4) = 15 16
$$


# Lecture 10


### Review of the Last Lecture

Key concepts and/or techniques:

- Continuous RV: A RV X : S → S with S being an interval or unions of intervals is said to be a continuous RV.
- pdf: Probability Density Function (pdf) For a continuous RV X with range S, if there exists a function f (x):S → (0, ∞) such that
1. f (x) > 0, x ∈ S
2. R S

$$
f (x)dx = 1
$$

3. If [a, b] ⊆ S
P(a ≤ X ≤ b) ∆ = Z b a f (x)dx then f is called the probability density function (pdf).


Key concepts and/or techniques:

- Interpretation of pdf:
**Interpretation:**

For [a, b] ⊆ S, P(a ≤ X ≤ b) = Z b a f (x)dx f(x) x area is P(a ≤ X ≤ b)


Key concepts and/or techniques:

- cdf:
**Definition:**

cdf F(x) : R → [0, 1]

$$
F(x) = P(X ≤ x) = Z x −∞ f (t)dt
$$

1. relation between the pdf and the cdf
$$
f (x) = F′ (x)
$$

for those values of x at which F(x) is differentiable

2. relation between the probability function and the cdf
P(a ≤ X ≤ b) = F(b) − F(a)


### Mathematical Expectation

Mathematical Expectation Let X be a continuous RV with pdf f (x) : S → (0, ∞). If R S g(x)f (x)dx exists, it is called the mathematical expectation for g(X) and denoted by E[g(X)] = Z S g(x)f (x)dx If the range of X is extended from S to R with f (x) = 0 for x / ∈ S, then E[g(X)] = Z ∞ −∞ g(x)f (x)dx Expectation is a linear operator [Theorem 2.2-1, page 60]. E[c1g1(X) + c2g2(X)] = c1E[g1(X)] + c2E[g2(X)]


### Special Mathematical Expectations

1. [g(X) = X]: Mean of X, E[X] =
R S xf (x)dx

2. [g(X) = (X − E[X])2]: Variance of X,
Var[X] = E[(X − E[X])2 ] = Z S (x − E[X])2 f (x)dx

3. [g(X) = Xr ], Moments of X:
E[Xr ] = Z S xr f (x)dx


4. [g(X) = etX ]: Moment generating function (mgf). If there
exists h > 0, such that

$$
M(t) = E[etX ] = Z S etx f (x)dx, −h < t < h for some h > 0
$$

Mgf determines the distribution of X and all moments exist and are finite M(r) (0) = E[Xr which can be used to derive the mean and variance of a RV X E[X] = M′ (0), Var[X] = M′′ (0) − (M′ (0))2


### Example 3, page 98

Let X have the pdf

$$
f (x) = 1 100, 0 < x < 100 0, otherwise. ⇔ X ∼ U(0, 100) E[X] = \int_{-\infty}^{\infty} xf (x)dx = Z 100 0 x 1 100 dx = 1 100 · 1 2 x2 100 0 = 50
$$

Var[X] = E[(X − E[X])2 ] = Z 100 0 (x − 50)2 1 100 dx = 2500 3 .


### Mean and Variance for U(a, b)

Actually, for X ∼ U(a, b) E[X] = a + b 2 , Var[X] = (b − a)2 12 , They can be derived by

1. the definition
2. the mgf technique?
$$
M(t) = etb−eta t(b−a), t ̸= 0 1, t = 0
$$

It does not work as usual and is skipped.


### Example 4, page 99

**Question:**

Let X be a continuous RV and have the pdf

$$
f (x) = xe−x, 0 < x < ∞ 0, otherwise E[X] and Var[X] ? M(t) = E[etX ] = \int_{-\infty}^{\infty} etx f (x)dx = \int_0^\infty xe−x etx dx = \int_0^\infty xe−(1−t)x dx = " − xe−(1−t)x 1 − t − e−(1−t)x (1 − t)2 # ∞ 0
$$


$$
M(t) = lim b→∞ " − be−(1−t)b 1 − t − e−(1−t)b (1 − t)2 # + 1 (1 − t)2 whent<1,i.e.,1−t>0 = = = = = = = = = = = = = = 1 (1 − t)2 M′ (t) = 2 · 1 (1 − t)3 ⇒ M′ (0) = 2 M′′ (t) = 6 · 1 (1 − t)4 ⇒ M′′ (0) = 6 E[X] = M′ (0) = 2,
$$

Var[X] = E[X2 ] − (E[X])2 = M′′ (0) − (M′ (0))2 = 2


### (100p)th percentile

**Definition:**

Given p ∈ (0, 1), πp is a number such that the area under f (x) to the left of πp is p. That is p = Z πp −∞

$$
f (x)dx = F(πp)
$$

The 50th percentile is called the median. The 25th and 75th percentiles are called the first and third quantiles, respectively. The median is also called the 2nd quantile. π0.25 π0.5 π0.75 πp p f(x) x F(x) x 0.25 0.5 0.75 1 p π0.25 π0.5 π0.75


### Example 5

Let X be a continuous RV with the pdf

$$
f (x) = 3x2 43 e−(x 4)3, 0 < x < ∞
$$

What is π0.3?

$$
F(x) = Z x −∞ f (y)dy = 0, −∞ < x < 0 1 − e(−x 4)3, 0 ≤ x < ∞ F(π0.3) = P(X ≤ π0.3) = 0.3 ⇒ 1 − e(− π0.3 4)3 = 0.3, ln 0.7 = (− π0.3 4)3 ⇒ π0.3 = −4(ln 0.7) 1 3 = 2.84
$$


## Section 3.2 Exponential, Gamma and Chi-square

Distribution


### Poisson Distribution

Now consider the approximate Poisson process (APP) with average number of occurrence λ in a unit interval. Poisson distribution: let X be the number of occurrences of some events in the unit interval with

$$
f (x) = λx e−λ x!, x = 0, 1, · · ·. E[X] = λ, Var[X] = λ
$$


### Number of occurrences in an interval with length T

Let Y be the number of occurrences of some events in the interval with length T. Naturally, the interval with length T is treated as a new “unit interval”, and then Y has a Poisson distribution with E[Y ] = λT and thus its pmf is

$$
f (y) = (λT)y e−λT y!, y = 0, 1, · · ·
$$

Therefore, we have for any APP with average number of occurrence λ in a unit interval, the probability of having no occurrence in an interval with length T is

$$
P(Y = 0) = e−λT
$$

= P(no occurrence in the interval with length T)


### Exponential distribution

1. Description: Consider an APP. We are interested in the
waiting time until the first occurrence.

2. Define the waiting time by W . Then our goal is to derive the
pdf of W . Idea: 1.derive cdf of W, F(w) 2.f (w) = F′(w)

$$
F(w) = P(W ≤ w)
$$

Assume that the waiting time is nonnegative. Then,

$$
F(w) = 0, for w < 0.
$$

For w ≥ 0,

$$
F(w) = P(W ≤ w) = 1 − P(W > w)
$$


where

$$
P(W > w) = P(no occurrences in [0,w]) = e−λw
$$

Therefore,

$$
F(w) = 1 − e−λw for w ≥ 0 leading to f (w) = F′ (w) = λe−λw, w ≥ 0
$$


### Exponential Distribution

**Definition:**

A RV X has an exponential distribution if its pdf is

$$
f (x) = 1 θ e− x θ, x ≥ 0, θ > 0
$$

Accordingly, the waiting time until the first occurrence for an APP has an exponential distribution with θ = 1 λ [λ: the average number of occurrences per unit time] 1 θ x f(x) decay exponentially 0


### Mathematical expectations

3. mgf, mean and variance
$$
M(t) = E[etX ] = \int_0^\infty etx · 1 θ e− x θ dx = 1 θ 1 (t − 1 θ) e(t− 1 θ)x ∞ 0 = 1 1 − tθ, t < 1 θ ⇒ M′ (t) = θ (1 − θt)2, M′′ (t) = 2θ2 (1 − θt)3 ⇒ M′ (0) = θ = E[X], M′′ (0) = 2θ2 ⇒ Var[X] = θ2
$$

Therefore, θ is the average waiting time for one customer and the unit of the waiting time is the same as the unit interval of the APP.


### Example 1, page 105

**Question:**

Customers arrive in a shop according to APP at a mean rate of 20 per hour. What’s the probability that the shopkeeper will have to wait more than 5 minutes for the arrival of the first customer? Let X denote the waiting time in minute until the first customer arrives and note that λ = 1 3 is the average number of customers per minute. Thus θ = 1 λ

$$
= 3 and f (x) = 1 3 e− 1 3 x, x ≥ 0
$$

Hence

$$
P(X > 5) = Z ∞ 5 1 3 e−1 3 x dx = e−5 3 ≈ 0.18
$$


# Lecture 11


### Review of the Last Lecture

Key concepts and/or techniques:

- Mathematical Expectations: E[g(X)] = R S g(x)f (x)dx
1. [g(X) = X]: Mean of X, E[X] =
R S xf (x)dx

2. [g(X) = (X − E[X])2
]: Variance of X, Var[X] = E[(X − E[X])2 ] = Z S (x − E[X])2 f (x)dx

3. [g(X) = Xr
], Moments of X: E[Xr ] = Z S xr f (x)dx

4. [g(X) = etX
]: mgf, if there exists h > 0, such that

$$
M(t) = E[etX ] = Z S etx f (x)dx, −h < t < h for some h > 0 M(r) (0) = E[Xr ], E[X] = M′ (0), Var[X] = M′′ (0) − (M′ (0))2
$$


- (100p)th percentile: Given p ∈ (0, 1), πp is a number such that the area under f (x) to the left of πp is p. That is p = Z πp −∞
$$
f (x)dx = F(πp)
$$

The 50th percentile is called the median. The 25th and 75th percentiles are called the first and third quantiles, respectively. The median is also called the 2nd quantile. π0.25 π0.5 π0.75 πp p f(x) x F(x) x 0.25 0.5 0.75 1 p π0.25 π0.5 π0.75


- Exponential distribution with parameter θ = 1 λ : X, the waiting time until the first occurrence in an approximate Poisson process with parameter λ > 0 and its pdf takes the form of
$$
f (x) = 1 θ e− x θ, x ≥ 0, θ > 0 1 θ x f(x) decay exponentially 0
$$

Mean and Variance:

$$
E[X] = θ, Var[X] = θ2
$$

Mgf:

$$
M(t) = 1 1 − tθ, t < 1 θ
$$


### Poisson Distribution

Let X describe the number of occurrences of some events in a unit interval with

$$
f (x) = λx e−λ x!, x = 0, 1, · · ·, E[X] = Var[X] = λ
$$

For an interval with length T, which should be treated as a new “unit interval”, the number of occurrences Y has E[Y ] = λT and thus its pmf is

$$
f (y) = (λT)y e−λT y!, y = 0, 1, · · ·
$$

Then for α = 1, 2, . . .,

$$
P(Y < α) = α−1 X k=0 (λT)ke−λT k! = P({the number of occurrence smaller than α
$$

in the interval with length T})


### Gamma distribution

1. Description: Consider an APP. We are interested in the
waiting time until the αth occurrence, α = 1, 2, . . ..

2. Define the waiting time by W . Then our goal is to derive the
pdf of W . Idea: 1.derive cdf of W, F(w) 2.f (w) = F′(w)

$$
F(w) = P(W ≤ w)
$$

Assume that the waiting time is nonnegative. Then,

$$
F(w) = 0, for w < 0.
$$

For w ≥ 0,

$$
F(w) = P(W ≤ w) = 1 − P(W > w) P(W > w) = P({number of occurrences in [0, w] smaller than α})
$$


$$
P(W > w) = P({number of occurrences in [0, w] smaller than α}) = α−1 X k=0 (λw)ke−λw k! f (w) = F′ (w) = λαwα−1 (α − 1)! e−λw, w > 0.
$$

pdf of this form is said to be of the Gamma type and W is said to have Gamma distribution. The waiting time until the αth occurrence in the APP, has a Gamma distribution with parameters α and λ.


### Gamma Function

With the so-called Gamma function, we can obtain a more general definition of Gamma distribution with α > 0.

**Definition [Gamma function(generalized factorial)]:**

Γ(t) = Z ∞ 0 yt−1 e−y dy, t > 0 For t > 1, the following recurrence property holds: Γ(t) = −yt−1 e−y ∞ 0 + Z ∞ 0 (t − 1)yt−2 e−y dy = (t − 1)Γ(t − 1) As a result,

$$
Γ(n) = (n − 1)Γ(n − 1) = (n − 1)(n − 2)Γ(n − 2) = · · · = (n − 1) · · · 2Γ(1) = (n − 1)!(Γ(1) = 1)
$$


With the so-called Gamma function, we can obtain a more general definition of Gamma distribution with α > 0.


### Gamma Distribution

**Definition:**

A RV X has a Gamma distribution if its pdf is

$$
f (x) = 1 Γ(α)θα xα−1 e− x θ, x ≥ 0, α > 0, θ > 0,
$$

where θ and α are the two parameters.

- Gamma pdf f (x) is well-defined pdf (by the definition of Γ(α))
- mgf (exercise 3.2-7)
$$
M(t) = 1 (1 − θt)α, t < 1 θ E[X] = αθ, Var[X] = αθ2
$$

A special case: when α = 1, Gamma distribution reduces to exponential distribution.


### Chi-square Distribution

**Definition:**

Let X have a Gamma distribution with θ = 2, α = r 2, r is an integer. The pdf of X is

$$
f (x) = 1 Γ(r 2)2 r 2 x r 2 −1 e−x 2, x > 0
$$

Then X has chi-square distribution with degrees of freedom r, and denoted by X ∼ χ2(r)

$$
E[X] = αθ = r 2 · 2 = r Var[X] = αθ2 = r 2 · 22 = 2r
$$

Mgf : M(t) = (1 − 2t)− r 2 , t < 1 2 Note: The interpretation of Chi-square distribution is deferred.


### Remark

Chi-square distribution plays an important role in statistics, the tables of cdf of chi-square distribution are given

$$
F(x) = P(X ≤ x) = \int_0^x f (t)dt.
$$


### Example 2

Let X have a chi-square distribution with r = 5 degrees of freedom. Then using table IV in Appendix B on page 501, we have P(1.145 ≤ X ≤ 12.83) = F(12.83) − F(1.145)


Let X have a chi-square distribution with r = 5 degrees of freedom. Then using table IV in Appendix B on page 501, we have P(1.145 ≤ X ≤ 12.83) = F(12.83) − F(1.145)

$$
= 0.975 − 0.05 = 0.925.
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
f (x) = 1 / \sqrt{2πσ2} exp(− 1 2 · (x − µ)2 σ2), x ∈ R
$$

where µ ∈ R and σ2 > 0 are two parameters characterizing the normal distribution. Briefly, X ∼ N(µ, σ2)


### pdf of Normal Distribution

f (x) is a well-defined pdf

1. f (x) > 0 for all x ∈ R.
2. R ∞ −∞ f (x)dx = 1 If time permits, we will prove R ∞ −∞ f (x)dx = 1 in the end of this lecture. In any case, the proof can be found in the supplementary materials to this lecture.


### mgf, mean, variance

Assume X ∼ N(µ, σ2)

$$
M(t) = E[etX ] = \int_{-\infty}^{\infty} etx 1 / \sqrt{2πσ2} e−1 2 (x−µ)2 σ2 dx etx e−1 2 (x−µ)2 σ2 = exp − 1 2σ2 [x2 − 2(µ + σ2 t)x + µ2
$$


Consider x2 − 2(µ + σ2 t)x + µ2 = [x − (µ + σ2 t)]2 − 2µσ2 t − σ4 t2

$$
M(t) = \int_{-\infty}^{\infty} 1 / \sqrt{2πσ2} exp − 1 2σ2 x − (µ + σ2 t) ]2 dx · exp −2µσ2t − σ4t2 −2σ2
$$


Recall that

- = Z ∞ −∞ 1 / \sqrt{2πσ2} exp − (x − µ)2 2σ2 dx = 1, independent of µ Therefore, Z ∞ −∞ 1 / \sqrt{2πσ2} exp − 1 2σ2 [x − (µ + σt)]2 dx = 1
$$
M(t) = exp µt + 1 2 σ2 t2
$$


$$
M(t) = exp µt + 1 2 σ2 t2 =⇒ M(0) = 1; M′ (t) = (µ + σ2 t)exp µt + 1 2 σ2 t2 =⇒ M′ (0) = µ M′′ (t) = σ2 exp µt + 1 2 σ2 t2 + (µ + σ2 t)2 exp µt + 1 2 σ2 t2 =⇒ M′′ (0) = µ2 + σ2
$$


Recall that E[X] = M′ (0) = µ Var[X] = E[X2 ] − (E[X])2 = M′′ (0) − M′ (0)2 = σ2 For X ∼ N(µ, σ2),

$$
E[X] = µ, Var[X] = σ2
$$

The two parameters µ, σ2 are the mean and variance, respectively.


# Lecture 11: Supplementary


### Proof of

R ∞ −∞ f (s)ds = 1 Let

- = Z ∞ −∞
$$
f (s)ds = \int_{-\infty}^{\infty} 1 / \sqrt{2πσ2} exp − 1 2 (s − µ)2 σ2 ds = 1
$$

Take a coordinate change x = s−µ σ

- = Z ∞ −∞ 1 / \sqrt{2π} e− x2 2 dx = 1. Since
- > 0, then if I2 = 1, then
- = 1. I2 = 1 2π Z ∞ −∞ e−x2 2 dx Z ∞ −∞ e−y2 2 dy = 1 2π Z ∞ −∞ Z ∞ −∞ e−x2+y2 2 dxdy

### Geometric interpretation of double integral

For f (x, y) ≥ 0 Volume = ZZ A f (x, y)dxdy The double integral calculates the volume under the surface f (x, y) over the definition domain of f (x, y) or any region of interest A.


### Geometric interpretation of double integral in polar

coordinate system Take a coordinate change x = r cos θ y = r sin θ (polar coordinate) The double integral calculates the volume under the surface f (x, y) over the definition domain of f (x, y) or any region of interest.


coordinate system Take a coordinate change x = r cos θ y = r sin θ (polar coordinate) The problem lies in to how to calculate the area of small trapezoid.


### Proof of

R ∞ −∞ f (s)ds = 1 Take a coordinate change x = r cos θ y = r sin θ (polar coordinate) I2 = 1 2π Z 2π 0 Z ∞ 0 e−r2 2 rdrdθ = 1 2π Z 2π 0 dθ Z ∞ 0 e−r2 2 d r2 2 = 1 2π · 2π · (−1) · e−r2 2 ∞ 0 = 1


# Lecture 12


### Review of the Last Lecture

Key concepts and/or techniques:

- Gamma distribution: X, the waiting time until the αth occurrence, and its pdf takes the form of
$$
f (x) = 1 Γ(α)θα xα−1 e− x θ, x ≥ 0,
$$

where θ > 0 and α > 0 are the two parameters, Γ(t) = Z ∞ 0 yt−1 e−y dy, t > 0

$$
Γ(t) = (t − 1)Γ(t − 1), t > 1, ⇒ Γ(n) = (n − 1)!
$$

- α = 1, exponential distribution.
- θ = 2, α = r 2 , r is an integer, chi square distribution (r is called the degrees of freedom).

Be able to calculate probabilities of events by looking up tables. For example, the tables of cdf of chi-square distribution are given

$$
F(x) = P(X ≤ x) = \int_0^x f (t)dt.
$$


**Definition:**

When observed over a large population, many things of interests have a “bell-shaped” relative frequency distribution. A RV X is said to be normal or Gaussian if its pdf is

$$
f (x) = 1 / \sqrt{2πσ2} exp(− 1 2 · (x − µ)2 σ2), x ∈ R
$$

where µ ∈ R, σ2 > 0 are two parameters, and X ∼ N(µ, σ2).

-  R ∞ −∞ 1 / \sqrt{2πσ2} exp −1 2 (x−µ)2 σ2
$$
dx = 1, for any µ ∈ R, σ2 > 0
$$

- M(t) = exp µt + 1 2σ2t2 , t ∈ R
- E(X) = µ, Var(X) = σ2

### Example 1, page 115

A RV X has its pdf in the form of

$$
f (x) = 1 / \sqrt{32π} exp − (x + 7)2 32, x ∈ R ⇔ X ∼ N(−7, 16)
$$

⇔ M(t) = exp(−7t + 8t2), t ∈ R

$$
⇔ X has a normal distribution with E(X) = −7, Var(X) = 16
$$


### Standard Normal Distribution

Z is said to be a standard normal distribution if Z ∼ N(0, 1) ⇔ its pdf f (z) = 1 / \sqrt{2π} e−z2 2 , z ∈ R Its cdf

$$
Φ(z) = P(Z ≤ z) = Z z −∞ f (t)dt = Z z −∞ 1 / \sqrt{2π} e−t2 2 dt.
$$

Due to the symmetry of f (z), Φ(−y) = 1 − Φ(y), for any y ∈ R


### pdf of N(0, 1)

Z ∼ N(0, 1) ⇔ its pdf f (z) = 1 / \sqrt{2π} e−z2 2 , z ∈ R Due to the symmetry of f (z), Φ(−y) = 1 − Φ(y), for any y ∈ R


Values of Φ(z) for values of z ≥ 0 are in Appendix B (page 502).


Values of Φ(z) for values of z ≥ 0 are in Appendix B (page 502). Recall that P(a ≤ Z ≤ b) = Φ(b) − Φ(a), and thus for Z ∼ N(0, 1), P(a ≤ Z ≤ b) can be calculated by looking up tables of probabilities of N(0, 1).


### Example 2, page 116

Z ∼ N(0, 1). Then compute

$$
P(Z ≤ 1.24) = Φ(1.24) = 0.8925
$$

P(1.24 ≤ Z ≤ 2.37) = Φ(2.37) − Φ(1.24)

$$
= 0.9911 − 0.8925 = 0.0986 P(−2.37 ≤ Z ≤ −1.24) = P(1.24 ≤ Z ≤ 2.37) = 0.0986
$$


### The upper 100α percent point

**Definition:**

The number zα such that P(Z ≥ zα) = α. P(Z ≤ πp) = p, πp is 100pth percentile. Note:

$$
P(Z < zα) = 1 − P(Z ≥ zα) = 1 − α
$$

So zα is the 100(1 − α)th percentile


### Example 3, page 117

Z ∼ N(0, 1), find Z′.0125. That is, P(Z ≥ z0.0125) = 0.0125 check the table ⇒ z0.0125 = 2.24 What about z0.05 and z0.025?

$$
⇒ z0.05 = 1.645, z0.025 = 1.960
$$

For Z ∼ N(0, 1), P(a ≤ Z ≤ b) = Φ(b) − Φ(a) can be calculated by looking up tables of probabilities of N(0, 1), but what if Z is not N(0, 1)?


### Theorem 3.3-1

**Theorem:**

If X is N(µ, σ2), then Z = X−µ σ is N(0, 1) Proof: The idea is to show Z has the same cdf as N(0, 1) P(Z ≤ z) = P( X − µ σ

$$
≤ z) = P(X ≤ σz + µ) = Z σz+µ −∞ f (x)dx = Z σz+µ −∞ 1 / \sqrt{2πσ2} exp − 1 2 (x − µ)2 σ2 dx
$$


taking the following coordinate change leads to w = x − µ σ =⇒ Z z −∞ 1 / \sqrt{2π} exp(− 1 2 w2 )dw = Φ(z) −→ cdf of N(0, 1). Therefore, this completes the proof. With the above theorem, for X ∼ N(µ, σ2) P(a ≤ X ≤ b) = P( a − µ σ ≤ X − µ σ ≤ b − µ σ = Φ b − µ σ − Φ a − µ σ where Φ(·) is the cdf of N(0, 1).


### Example 4, page 118

X ∼ N(3, 16) Compute P(4 ≤ X ≤ 8), P(0 ≤ X ≤ 5). P(4 ≤ X ≤ 8) = P( 4 − 3 4 ≤ X − 3 4 ≤ 8 − 3 4

$$
= Φ(1.25) − Φ(0.25) = 0.8944 − 0.5987 P(0 ≤ X ≤ 5) = P(0 − 3 4 ≤ X − 3 4 ≤ 5 − 3 4 = Φ(0.5) − Φ(−0.75) = 0.6915 − 0.2266.
$$


### Relation between normal and χ2

distribution

**Theorem 3.3-2:**

If X is N(µ, σ2) with σ2 > 0, then (X − µ)2 σ2 ∼ χ2 (1) Proof: Let V = (X−µ)2 σ2 . Then consider the cdf of V ,

$$
G(v) = P(V ≤ v) = P(Z2 ≤ v) = P(− \sqrt{v} ≤ Z ≤ \sqrt{v}) where v ≥ 0, and Z = X−µ
$$

σ ∼ N(0, 1) by Theorem 3.3-1.


### Proof of Theorem 3.3-2

G(v) = Z \sqrt{v} − \sqrt{v} 1 / \sqrt{2π} e−1 2 z2 dz = 2 Z \sqrt{v} 0 1 / \sqrt{2π} e−1 2 z2 dz Let h(w) = 2 R w 0 1 / \sqrt{2π} e−1 2 z2 dz and then G(v) = h( \sqrt{v}) ⇒ G′ (v) = h′

$$
(z)|z= \sqrt{v} (\sqrt{v})′ which gives g(v) = G′ (v) = 2 1 / \sqrt{2π} e−1 2 v × 1 2 v−1 2, = 1 / \sqrt{2π} v−1 2 e−1 2 v, v ≥ 0
$$

Now recall the pdf of χ2(1):

$$
f (x) = 1 Γ(1 2)2 1 2 x−1 2 e−1 2 x, x ≥ 0,
$$


Clearly, it remains to prove Γ(1 2) = √ π. Since g(v) is a pdf, then R ∞ 0 g(v)dv = 1 1 = Z ∞ 0 1 / \sqrt{2π} v 1 2 −1 e−1 2 v dv x= 1 2 v = = = = = 1 √ π Z ∞ 0 x 1 2 −1 e−x dx = 1 √ π Γ( 1 2 ) ⇒ Γ( 1 2 ) = √ π

$$
=⇒ g(v) = 1 Γ(1 2)2 1 2 v 1 2 −1 e−v 2, v > 0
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
P(A) = lim n→∞ N(A) n
$$

0 1000 2000 3000 4000 5000 0 0.1 0.2 0.3 0.4


### A more formal definition of probability

Probability function is a function that assigns P(A) to an event A, A ⊆ S such that the following three conditions (Probability Axioms) are satisfied

1. P(A) ≥ 0
2. P(S) = 1
3. A1, A2, · · · mutually exclusive
P(A1 ∪ A2 ∪ · · · ) = P(A1) + P(A2) + · · · Properties for probability function

- P(A) = 1 − P(A′)
- P(∅) = 0
- P(A) ≤ 1
- P(A ∪ B) = P(A) + P(B) − P(A ∩ B)

### How to calculate probability of an event

For random experiments that satisfy Assumption 1: S contains m possible outcomes

$$
ek, k = 1, 2, · · ·, m, i.e., S = {e1, e2, · · ·, em}.
$$

Assumption 2: The m outcomes are “equally likely”

$$
P({ek}) = 1 m, k = 1, · · ·, m. P(A) = N(A) N(S),
$$

where N(X) is the number of outcomes in X ⊆ S.


### Counting techniques — tools to calculate probability

Multiplication principle: → Experiment E1 → Experiment E2 → n1n2 possible outcomes

- Permutation (ordered sampling with or without replacement)
- Combination (unordered sampling without replacement)
- Unordered sampling with replacement For a set with n elements, we draw r samples in different ways: ordered sampling without replacement nPr ordered sampling with replacement nr unordered sampling without replacement n r unordered sampling with replacement n + r − 1 r
- Distinguishable permutation: permutation of n objects of two types with r of one type and n − r of the other type: n r

### Conditional Probability

Conditional probability of an event A, given that event B has occurred, is defined by

$$
P(A|B) = P(A ∩ B) P(B) provided that P(B) > 0.
$$

- The sample space shrinks to B.
- Conditional probability is a probability function.
- P(A ∩ B) = P(A)P(B|A) = P(B)P(A|B).

### Independent Events

Events A and B are independent if P(A ∩ B) = P(A)P(B). The occurrence of one of them does NOT change the probability of the occurrence of the other.

- A and B are independent, if and only if any pair of the following events are independent (a) A and B’ (b) A’ and B (c) A’ and B’
- A, B, C are independent if
1. pairwise independent
2. P(A ∩ B ∩ C) = P(A)P(B)P(C)

### Bayes’ Theorem

B1 B2 B3 Bi A Bm Assume

1. S = B1 ∪ B2 ∪ · · · Bm, Bi ∩ Bj = ∅
2. P(Bi ) > 0
Then

$$
P(A) = m X i=1 P(A∩Bi) = m X i=1
$$

P(Bi )P(A|Bi ) → law of total probability If P(A) > 0, then

$$
P(Bk|A) = P(Bk ∩ A) P(A), k = 1, · · ·, m P(Bk|A) = P(Bk)P(A|Bk)
$$

Pm

$$
i=1 P(Bi)P(A|Bi) → Bayes’ rule
$$


### Random variable

**Definition [Random Variable]:**

Given a random experiment with sample space S, a function X : S → S ⊆ R that assign one real number X(s) = x to each s ∈ S is called Random Variable (RV). Note: repeat a random experiment ⇔ generate a number from S Depending on the property of S

1. Discrete RV, if S is finite or countably infinite.
2. Continuous RV, if S is union of intervals.

### Discrete RV Vs. Continuous RV

RV X is a function X : S → S ⊆ R Discrete RV: pmf f (x) : S → (0, 1]

1. f (x) > 0
2. P x∈S f (x) = 1

3. P(X ∈ A) =
P x∈Af (x) Continuous RV: pdf f (x) : S → (0, ∞)

1. f (x) > 0
2. R S f (x)dx = 1

3. P(X ∈ A) =
R Af (x)dx Very often, we extend the definition domain of f (x) from S to R by letting f (x) = 0 for x / ∈ S.


RV X is a function X : S → S ⊆ R Discrete RV: pmf f (x) : R → [0, 1]

1. f (x) ≥ 0
2. P x∈S f (x) = 1

3. P(X ∈ A) =
P x∈Af (x) Continuous RV: pdf f (x) : R → [0, ∞)

1. f (x) ≥ 0
2. R ∞ −∞f (x)dx = 1

3. P(X ∈ A) =
R Af (x)dx with f (x) = 0 for x / ∈ S; S is called the support set of f (x).


### Interpretation of pdf

**Interpretation:**

P(a ≤ X ≤ b) = Z b a f (x)dx f(x) x area is P(a ≤ X ≤ b) a b


### Cdf and its properties

**Definition:**

cdf F(x) : R → [0, 1]

$$
F(x) = P(X ≤ x), nondecreasing function!
$$

1. relation between the probability function and the cdf
$$
P(a < X ≤ b) = F(b) − F(a)
$$

2. for continuous RV,
$$
f (x) = F′ (x)
$$

for those values of x at which F(x) is differentiable.


### Mathematical Expectation

**Definition [Mathematical Expectation]:**

Let X be a RV with range S and f (x) be its pmf or pdf. The mathematical expectation of g(X), if exists, is denoted by E[g(X)] = (P x∈S g(x)f (x), discrete RV R x∈S g(x)f (x)dx, continuous RV Property[Mathematical Expectation] Mathematical expectation is a linear operator, i.e., E[c1g1(X) + c2g2(X)] = c1E[g1(X)] + c2E[g2(X)]


### Special mathematical expectation

**Definition [Special mathematical expectation]:**

E[g(X)] = (P x∈S g(x)f (x), discrete RV R x∈S g(x)f (x)dx, continuous RV

$$
g(X) = X → Mean (X − E[X])2 → Variance, Var(X) = E[X2 ] − (E[X])2
$$

Xr → Moment etX

$$
, for |t| < h, → Mgf:M(r) (0) = E[Xr
$$


### (100p)th percentile, the upper 100α percent point

Definition [(100p)th percentile] The number πp such that P(X ≤ πp) = p. π0.5, π025 and π0.75 are called the median (the second quantile), the first and third quantiles, respectively. Definition [the upper (100α) percent point] The number zα such that P(X ≥ zα) = α.


### Table of distributions


### Descriptions of distributions


### Univariate normal distribution

**Definition:**

A continuous RV X is said to be normal or Gaussian if it has a pdf of the form.

$$
f (x) = 1 / \sqrt{2πσ2} exp(− 1 2 · (x − µ)2 σ2), x ∈ R
$$

where µ ∈ R and σ2 > 0 are two parameters characterizing the normal distribution. Briefly, X ∼ N(µ, σ2) Z ∞ −∞ 1 / \sqrt{2πσ2} exp − 1 2 (x − µ)2 σ2 dx = 1, ∀µ ∈ R, σ2 > 0


1. Mgf:
$$
M(t) = exp µt + 1 2 σ2 t2, t ∈ R
$$

2. Y is said to be a standard normal distribution if
Y ∼ N(0, 1) ⇔ f (y) = 1 / \sqrt{2π} e−y2 2 , y ∈ R

3. for Y ∼ N(0, 1), P(a ≤ Y ≤ b) = Φ(b) − Φ(a)
4. if X ∼ N(µ, σ2), (X − µ)/σ ∼ N(0, 1) and
P(a ≤ X ≤ b) = P( a − µ σ ≤ X − µ σ ≤ b − µ σ = Φ b − µ σ − Φ a − µ σ

5. if Y ∼ N(0, 1), Y 2 ∼ χ2(1)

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

# Lecture 14


## Chapter 4. Bivariate Distribution


## Section 4.1 Bivariate Distribution of Discrete Type


### Motivation

Very often, we are interested to study two random experiments jointly, each of whose outcome is a scalar, or a random experiment whose outcome is a pair of two scalars.

1. observe college students to obtain information such as height
x and weight y.

2. observe high school students to obtain information such as
rank x and score of college entrance examination y.

- a random experiment whose outcome is a scalar, → univariate RV
- two random experiments jointly each of whose outcome is a scalar, or a random experiment whose outcome is a pair of two scalars, → bivariate RV

### Bivariate RV

**Definition:**

Let (X, Y ) be a pair of RVs with their range denoted by S ⊆ R2. Then (X, Y ) or X and Y is said to be a bivariate RV. If S is finite or countably infinite, then (X, Y ) or X and Y is said to be a discrete bivariate RV. Moreover, let SX ⊆ R and SY ⊆ R denote the range of X and Y , respectively.

$$
S = {all possible values of (X, Y)} SX = {all possible values of X} = x|(x, y) ∈ S SY = {all possible values of Y } = y|(x, y) ∈ S
$$

Then, it holds that S ⊆ SX × SY = (x, y)|x ∈ SX , y ∈ SY


### Example 1, Page 134

Roll a pair of 4-sided fair dice. Then the original sample space

$$
S =
$$

(1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4), (4, 1), (4, 2), (4, 3), (4, 4) , where the two numbers in each pair (·, ·) represent the outcome of the first die and the second die, respectively. Now let X denote the smaller and Y the larger outcome of the pair

$$
of dice, e.g., if the outcome is (3,2) or (2,3), then X = 2, Y = 3.
$$

Sample space S ⊆ SX × SY :

$$
SX = {1, 2, 3, 4}, SY = {1, 2, 3, 4}, S =
$$

(1, 1)∗, (1, 2)∗, (1, 3)∗, (1, 4)∗, (2, 2)∗, (2, 3)∗, (2, 4)∗, (3, 3)∗, (3, 4)∗, (4, 4)∗ , where the two numbers in each pair (·, ·)∗ represent the possible values of X and Y , respectively.


### Joint pmf

**Definition:**

The function f (x, y) : S → (0, 1] is called the joint probability mass function (joint pmf) of X and Y or (X, Y ), if

1. f (x, y) > 0 for (x, y) ∈ S,
2. P (x,y)∈S f (x, y) = 1,

3. For A ⊆ S,
P[(X, Y ) ∈ A] ∆

$$
= P({(X, Y) ∈ A}) = X (x,y)∈A f (x, y)
$$

which defines the probability function for a set A. In

$$
particular, taking A = {(x, y)} yields the probability of X = x and Y = y, i.e., P(X = x, Y = y) = f (x, y)
$$


### Example 1 [Continued]

Roll a pair of 4-sided fair dice. Now let X denote the smaller and Y the larger outcome of the pair of dice, e.g., if the outcome is

$$
(3,2) or (2,3), then X = 2, Y = 3. S =
$$

(1, 1)∗, (1, 2)∗, (1, 3)∗, (1, 4)∗, (2, 2)∗, (2, 3)∗, (2, 4)∗, (3, 3)∗, (3, 4)∗, (4, 4)∗ , Question: What is the joint pmf f (x, y)? f (x, y) = 2 16, 1 ≤ x < y ≤ 4 1 16, 1 ≤ x = y ≤ 4.


### A Remark on Computation of The Probability

f (x, y) = 2 16, 1 ≤ x < y ≤ 4 1 16, 1 ≤ x = y ≤ 4. P[(X, Y ) ∈ A] = X (x,y)∈A

$$
f (x, y) =?
$$


f (x, y) = 2 16, 1 ≤ x < y ≤ 4 1 16, 1 ≤ x = y ≤ 4. P[(X, Y ) ∈ A] = X (x,y)∈A f (x, y) = 10 16


Let

$$
AX = {x|(x, y) ∈ A}, AY (x) = {y|(x, y) ∈ A}, for x ∈ AX
$$

Then P((X, Y ) ∈ A) = X x∈AX X y∈AY (x) f (x, y)

$$
AX = {1, 2, 3}, AY (1) = {3}, AY (2) = {2, 3, 4}, AY (3) = {3, 4},
$$


Let

$$
AY = {y|(x, y) ∈ A}, AX (y) = {x|(x, y) ∈ A}, for y ∈ AY
$$

Then P((X, Y ) ∈ A) = X y∈AY X x∈AX (y) f (x, y)

$$
AY = {2, 3, 4}, AX (2) = {2}, AX (3) = {1, 2, 3}, AX (4) = {2, 3},
$$


### Marginal pmf

**Definition:**

Let (X, Y ) or X and Y be a bivariate RV and have the joint pmf f (x, y) : S → (0, 1]. Sometimes, we are interested in the pmf of X or Y alone, which is called the marginal pmf of X or Y and described by For x ∈ SX ,

$$
fX (x) = PX (X = x) ∆ = P X = x, Y ∈ SY (x) = X y∈SY (x) f (x, y) where SY (x) =
$$

y|(x, y) ∈ S for the given x ∈ SX .


### Example 1 [Continued]

f (x, y) = 2 16, 1 ≤ x < y ≤ 4 1 16, 1 ≤ x = y ≤ 4. What is fX (x), fY (y)?

$$
First, SX = SY = {1, 2, 3, 4}. fX (x) = X y∈SY (x) f (x, y), x ∈ SX = {1, 2, 3, 4} =⇒fX (1) = 7 16, fX (2) = 5 16, fX (3) = 3 16, fX (4) = 1 16
$$


### Marginal pmf

**Definition:**

Let (X, Y ) or X and Y be a bivariate RV and have the joint pmf f (x, y) : S → (0, 1]. Sometimes, we are interested in the pmf of X or Y alone, which is called the marginal pmf of X or Y and described by For y ∈ SY ,

$$
fY (y) = PY (Y = y) ∆ = P X ∈ SX (y), Y = y = X x∈SX (y) f (x, y) where SX (y) =
$$

x|(x, y) ∈ S for the given y ∈ SY .


### Example 1 [Continued]

f (x, y) = 2 16, 1 ≤ x < y ≤ 4 1 16, 1 ≤ x = y ≤ 4. What is fX (x), fY (y)?

$$
First, SX = SY = {1, 2, 3, 4}. fX (x) = X y∈SY (x) f (x, y), x ∈ SX = {1, 2, 3, 4} =⇒fX (1) = 7 16, fX (2) = 5 16, fX (3) = 3 16, fX (4) = 1 16 fY (y) = X x∈SX (y) f (x, y), y ∈ SY = {1, 2, 3, 4} =⇒fY (1) = 1 16, fY (2) = 3 16, fY (3) = 5 16, fY (4) = 7 16
$$


### Remarks on Marginal pmf

It is crucial to understand the following definitions S, SX , SY , SX (y), SY (x)

$$
S = {all possible values of (X, Y)} SX = {all possible values of X} = x|(x, y) ∈ S SY = {all possible values of Y } = y|(x, y) ∈ S SX (y) =
$$

x|(x, y) ∈ S for a given y ∈ SY SY (x) = y|(x, y) ∈ S for a given x ∈ SX


### Trinomial Distribution: Description

Description: The random experiment has three mutually exclusive and exhaustive outcomes:

- “perfect”,
- “second”
- “defective” We repeat the experiment n independent times, and moreover, the probabilities
- pX : the probability of “perfect”,
- pY : the probability of “second”
- 1 − pX − pY : the probability of “defective” remain the same for each repetition. Such n repetitions can be called a trinomial experiment. For the trinomial experiment, we are interested in the number of perfects, the number of seconds and the number of defectives.

### Trinomial Distribution: Define Bivariate RV

For the trinomial experiment with n repetitions, we let

- X be number of perfects,
- Y be number of seconds,
- n − X − Y be the number of defectives We are interested in the joint pmf of (X, Y ), f (x, y) : S → R2
- S = {(x, y)|x + y ≤ n, x = 0, 1, · · · , n, y = 0, 1, · · · , n}
- f (x, y) = P(X = x, Y = y) which is the probability of having x perfects, y seconds, and n − x − y defectives

### Trinomial Distribution: Derive Joint Pmf

$$
Joint pmf: to calculate f (x, y) = P(X = x, Y = y),
$$

- the probability for each way of having x perfects, y seconds, and n − x − y defectives is px X py Y (1 − pX − pY )n−x−y
- the total number of ways of having x perfects, y seconds, and n − x − y defectives is n x, y, n − x − y = n! x!y!(n − x − y)! Therefore, the joint pmf for trinomial distribution is f (x, y) = n! x!y!(n − x − y)! px X py Y (1 − pX − pY )n−x−y , (x, y) ∈ S It’s called trinomial distribution because of the trinomial expansion.

### Trinomial Distribution: Derive Marginal Pmf

(a + b + c)n = n X x=0 n x ax (b + c)n−x = n X x=0 n x ax n−x X y=0 n − x y by cn−x−y = n X x=0 n−x X y=0 n! x!y!(n − x − y)! ax by cn−x−y Marginal pmf: to calculate fX (x) or fY (y) fX (x) = X y∈SY (x) f (x, y) = n−x X y=0 n x ) ( n − x y px X py Y (1 − pX − pY )n−x−y = n x px X (1 − pX )n−x ⇒ X ∼ b(n, pX ) Similarly, we can also obtain Y ∼ b(n, pY ).


### Independent Random Variables

**Definition:**

The random variables X and Y are said to be independent if for every x ∈ SX and y ∈ SY f (x, y) = fX (x)fY (y) or equivalently,

$$
P(X = x, Y = y) = PX (X = x)PY (Y = y).
$$

X and Y are said to be dependent if otherwise. When X and Y are independent,

$$
S = SX × SY, S is said to be rectangular
$$

which is a necessary condition for independence of X and Y .


**Definition:**

The random variables X and Y are said to be independent if for every x ∈ SX and y ∈ SY f (x, y) = fX (x)fY (y) or equivalently,

$$
P(X = x, Y = y) = PX (X = x)PY (Y = y).
$$

The definition of independent RVs has root in the definition of independent events.

$$
A = {X = x, Y ∈ SY (x)}, B = {X ∈ SX (y), Y = y}
$$

X and Y are independent if and only if A and B are independent.


### Example 2, Page 135

Let the joint pmf of X and Y be defined by f (x, y) = x + y 21

$$
, x = 1, 2, 3, y = 1, 2. S = {(x, y)|x = 1, 2, 3, y = 1, 2.} f: S −→ (0, 1] with SX = {1, 2, 3}, SY = {1, 2}.
$$

**Question:**

Are X and Y independent or dependent?


fX (x) = X y∈SY (x) f (x, y) = 2 X y=1 x + y 21 = 2x + 3 21 , x = 1, 2, 3. fY (y) = X x∈SX (y) f (x, y) = 3 X x=1 x + y 21 = 3y + 6 21 , y = 1, 2 f (x, y) = x + y 21 ̸= 2x + 3 21 · 3y + 6 21 = fX (x)fY (y) ⇒ X and Y are dependent What is the implication of independent RVs?


### Implication of Independent RVs

Implication of independent RVs For any A ⊆ SX and B ⊆ SY , the two events X ∈ A and Y ∈ B are independent. P(X ∈ A ∩ Y ∈ B) ≜ P(X ∈ A, Y ∈ B) = X x∈A,y∈B f (x, y) = X x∈A X y∈B fX (x)fY (y) = X x∈A fX (x) X y∈B fY (y) = P(X ∈ A)P(Y ∈ B) which further implies that

$$
P(X ∈ A|Y ∈ B) = P(X ∈ A), and P(Y ∈ B|X ∈ A) = P(Y ∈ B)
$$


# Lecture 15


### Review of the last lecture

Key concepts and/or techniques:

- Bivariate RV: (X, Y ) or X and Y with range S ⊆ SX × SY ⊆ R2
- Joint pmf f (x, y) : S → (0, 1]
- How to derive marginal pmf from the joint pmf
$$
fX (x) = PX (X = x) ∆ = P X = x, Y ∈ SY (x) = X y∈SY (x) f (x, y)
$$

- Trinomial distribution: (X, Y ) ∼ Trinomial(n, pX , pY ) f (x, y) = n! x!y!(n − x − y)! px X py Y (1 − pX − pY )n−x−y , (x, y) ∈ S,
$$
S = {(x, y)|x + y ≤ n, x = 0, 1, · · ·, n, y = 0, 1, · · ·, n}
$$

- X and Y are independent if f (x, y) = fX (x)fY (y)

**Definition [Joint pmf]:**

The function f (x, y) : S → (0, 1] is called the joint probability mass function (joint pmf) of X and Y or (X, Y ), if

1. f (x, y) > 0 for (x, y) ∈ S,
2. P (x,y)∈S f (x, y) = 1,

3. For A ⊆ S,
P[(X, Y ) ∈ A] ∆

$$
= P({(X, Y) ∈ A}) = X (x,y)∈A f (x, y)
$$

which defines the probability function for a set A. In

$$
particular, taking A = {(x, y)} yields the probability of X = x and Y = y, i.e., P(X = x, Y = y) = f (x, y)
$$


**Definition [Marginal pmf]:**

Let (X, Y ) or X and Y be a bivariate RV and have the joint pmf f (x, y) : S → (0, 1]. Sometimes, we are interested in the pmf of X or Y alone, which is called the marginal pmf of X or Y and described by For x ∈ SX ,

$$
fX (x) = PX (X = x) ∆ = P X = x, Y ∈ SY (x) = X y∈SY (x) f (x, y) where SY (x) =
$$

y|(x, y) ∈ S for the given x ∈ SX .


It is crucial to understand the following definitions S, SX , SY , SX (y), SY (x)

$$
S = {all possible values of (X, Y)} SX = {all possible values of X} = x|(x, y) ∈ S SY = {all possible values of Y } = y|(x, y) ∈ S SX (y) =
$$

x|(x, y) ∈ S for a given y ∈ SY SY (x) = y|(x, y) ∈ S for a given x ∈ SX


**Definition:**

The random variables X and Y are said to be independent if for every x ∈ SX and y ∈ SY f (x, y) = fX (x)fY (y) or equivalently,

$$
P(X = x, Y = y) = PX (X = x)PY (Y = y).
$$

X and Y are said to be dependent if otherwise. When X and Y are independent,

$$
S = SX × SY, S is said to be rectangular
$$

which is a necessary condition for independence of X and Y .


### Mathematical Expectation

Let X and Y be discrete RVs with their joint pmf f (x, y) : S → (0, 1] Consider a function g(X, Y ) of X and Y . Then the expectation of g(X, Y ) is E[g(X, Y )] = X (x,y)∈S g(x, y)f (x, y) Note: the mathematical expectation is linear operator: E[c1g1(X, Y ) + c2g2(X, Y )] = c1E[g1(X, Y )] + c2E[g2(X, Y )]


When g(X, Y ) = X, E[X] is the mean of X When g(X, Y ) = (X − E[X])2 , E[(X − E[X])2 ] is the variance of X There are seemingly two ways to calculate E[X]: E[X] = Marginal pmf

$$
z }| { X x∈SX xfx (x) E[X] = X (x,y)∈S xf (x, y) | {z }
$$

Joint pmf


When g(X, Y ) = X, E[X] is the mean of X When g(X, Y ) = (X − E[X])2 , E[(X − E[X])2 ] is the variance of X There seems two ways to calculate E[X]: Equivalent

$$
E(X) =
$$

Marginal pmf

$$
z }| { X x∈SX xfx (x) E(X) = X (x,y)∈S xf (x, y) | {z }
$$

Joint pmf = P x∈SX x X y∈SY (x) f (x, y)

$$
| {z } =fx (x)
$$


### Example 1, [Page 134] —– Revisited

**Question:**

Recall that X and Y are discrete RVs with joint pmf

$$
f (x, y): S → (0, 1] with SX = SY = {1, 2, 3, 4} f (x, y) = 2 16 1 ≤ x < y ≤ 4 1 16 1 ≤ x = y ≤ 4
$$

What is E[X + Y ]?


E(X + Y ) = X (x,y)∈S (x + y)f (x, y) = X 1≤x=y≤4 (x + y) 1 16 + X 1≤x<y≤4 (x + y) 2 16 = 4 X x=1 (2x) 1 16 + 4 X x=1 X y∈SY (x),x<y (x + y) 2 16 Note: the expectation is w.r.t all random variable, i.e. X and Y .


## Section 4.2 The correlation coefficient


### Motivation

Study the relation between two RVs (random phenomena)


### Covariance of X and Y

**Definition:**

Let X and Y be RVs with joint pmf f (x, y) : S → (0, 1] Take g(X, Y ) = (X − E(X))(Y − E(Y )) Cov(X, Y ) ∆ = E[(X − E(X))(Y − E(Y ))] = X (x,y)∈S (x − E(X))(y − E(Y ))f (x, y) Moreover, by the linear operator property of the mathematical expectation, we have Cov(X, Y )=E(XY ) − E(X)E(Y )


- Cov(X, Y ) = E(XY ) − E(X)E(Y ) When Cov(X, Y ) = 0, X and Y are uncorrelated. When Cov(X, Y ) > 0, X and Y are positively correlated. When Cov(X, Y ) < 0, X and Y are negatively correlated.
- Interpretation: Roughly speaking, a positive or negative covariance indicate that the values of X − E(X) and Y − E(Y ) obtained in a single experiment “tend” to have the same or the opposite sign respectively. Cov(X, Y ) = X (x,y)∈S (x − E(X))(y − E(Y ))f (x, y)

### Example 1 [Positively Correlated and Negatively

Correlated RVs] Assume that X and Y are uniformly distributed over the ellipses. Question: which figure shows that X and Y are positively correlated?


Correlated RVs] Assume that X and Y are uniformly distributed over the ellipses.


### Independence ⇒ Uncorrelation

- If X and Y are independent, we have
$$
f (x, y) = fX (x)fY (y) ⇒ S = SX × SY E(XY) = X (x,y)∈S xyf (x, y) = X x∈SX X y∈SY xyfX (x)fY (y) = X x∈SX xfX (x) X y∈SY yfY (y) ] = E(X)E(Y)
$$


Therefore

$$
Cov(X, Y) = E(XY) − E(X)E(Y) = 0
$$

Independence of two RVs ⇒ uncorrelation of two RVs. However, the converse is not true , i.e, there exist X and Y which are uncorrelated but not independent.


### Example 2 [Uncorrelation ⇏ Independence]

**Question:**

Let (X, Y ) be a bivariate RV that takes values (1, 0), (0, 1), (−1, 0),(0, −1), each with probability 1 4, as shown in the figure below Question 1 What are the marginal pmf of X and Y ? Question 2 What is Cov(X, Y )? Question 3 Are X and Y independent?


$$
To find marginal pmf of X and Y, SX = SY = {−1, 0, 1} fX (x) = 1 4, x = 1 1 2, x = 0 1 4, x = −1 fY (y) = 1 4, y = 1 1 2, y = 0 1 4, y = −1 Cov(X, Y) = E(XY) − E(X)E(Y) = 0 − 0 × 0 = 0
$$

which shows that X and Y are uncorrelated. fX (0)fY (1) = 1 2 × 1 4 = 1 8

$$
̸= f (0, 1) = 1 4
$$

which shows that X and Y are NOT independent.


### Correlation Coefficient

**Definition:**

The correlation coefficient of X and Y that have nonzero variance is defined as ρ(X, Y ) = Cov(X, Y ) p Var(X) p Var(Y )

- Interpretation : ρ > 0 (or ρ < 0) indicate the values of X − E[X] and Y − E[Y ] “tend” to have the same (or negative, respectively) sign.

### Properties of the Correlation Coefficient

- It is a normalized version of Cov(X, Y ) and in fact −1 ≤ ρ(X, Y ) ≤ 1.
- ρ = 1 (resp. ρ = −1) if and only if there exists a positive (resp. negative) constant c such that Y − E(Y ) = c(X − E(X)),
$$
and the size of |ρ| provides a normalized measure of the
$$

extent to which this is true.


### Proof for Properties of Correlation Coefficient (1/3)

$$
To prove |ρ(X, Y)| ≤ 1 is equivalent to prove that
$$

Cov(X, Y )2 ≤ Var(X)Var(Y ) To this goal, we consider E((V + tW )2 ) ≥ 0, where t ∈ R, V = X − E(X), W = Y − E(Y ). Then we have E((V + tW )2 ) = E(V 2 + 2tVW + W 2 = E(V 2 ) + 2tE(VW ) + t2 E(W 2 ) ≥ 0


### Proof for Properties of Correlation Coefficient (2/3)

Noting that E(V 2 ) = Var(X), E(W 2

$$
) = Var(Y), E(VW) = Cov(X, Y) yields that for t ∈ R, E((V + tW)2
$$

) = Var(X) + 2Cov(X, Y )t + Var(Y )t2 ≥ 0 Since the above equation is true for any t ∈ R, it must hold that 4Cov(X, Y )2 − 4Var(X)Var(Y ) ≤ 0, i.e., Cov(X, Y )2 ≤ Var(X)Var(Y ) which implies that |ρ(X, Y )| ≤ 1.


### Proof for Properties of Correlation Coefficient (3/3)

$$
When ρ(X, Y) = ±1, Cov(X, Y) = ± p
$$

Var(X)Var(Y ), and thus E((V + tW )2 ) = Var(X) + 2Cov(X, Y )t + Var(Y )t2 = 0 = Var(X) ± 2 p Var(X) p Var(Y )t + Var(Y )t2 = 0 = ( p Var(X) ± p Var(Y )t)2 = 0 Let t∗ = ∓ p Var(X) p Var(Y ) , and insert t∗ back in E((V + tW )2 ) yields E((V + t∗ W )2

$$
) = 0 =⇒ V = −t∗ W X − E(X) = ± p
$$

Var(X) p Var(Y ) (Y − E(Y )), where ρ = 1 (resp. ρ = −1) corresponds to + (resp. −).


### Example

**Question:**

Consider n independent tosses of a coin with probability of a head equal to p. Let X and Y be the number of heads and of tails in the n tosses, respectively. Calculate the correlation coefficient of X and Y .

$$
X + Y = n ⇒ E[X] + E[Y ] = n ⇒ X − E(X) = −[Y − E(Y)]
$$

Cov(X, Y ) = E[(X − E(X))(Y − E(Y ))] = −E[(Y − E(Y ))2 ] = −Var(Y )

$$
Var(X) = E[(X − E(X))2 ] = E[(Y − E(Y))2 ] = Var(Y) ρ(X, Y) = −Var(Y) p
$$

Var(X) p Var(Y ) = −Var(Y ) p Var(Y ) p Var(Y ) = −1


# Lecture 16


### Review of the last lecture

Key concepts and/or techniques:

- Mathematical Expectation: E(g(X, Y )) = X (x,y)∈S g(x, y)f (x, y)
- Covariance and correlation coefficient: To study the relation between 2 RVs
$$
Cov(X, Y) = E[(X − E[X])(Y − E[Y ])] = E[XY ] − E[X]E[Y ] ρ(X, Y) =
$$

Cov(X, Y ) p Var(X) p Var(Y )

$$
, Var(X) > 0, Var(Y) > 0.
$$

- Interpretation and properties of covariance and correlation coefficient

- Cov(X, Y ) = E(XY ) − E(X)E(Y ) When Cov(X, Y ) = 0, X and Y are uncorrelated. When Cov(X, Y ) > 0, X and Y are positively correlated. When Cov(X, Y ) < 0, X and Y are negatively correlated.
- Interpretation: Roughly speaking, a positive or negative covariance indicate that the values of X − E(X) and Y − E(Y ) obtained in a single experiment “tend” to have the same or the opposite sign respectively.
- Independence of X and Y ⇒ uncorrelation of X and Y , but the converse is in general not true.

Correlation coefficient ρ(X, Y ) = Cov(X, Y ) p Var(X) p Var(Y )

- It is a normalized version of Cov(X, Y ) and in fact
$$
−1 ≤ ρ(X, Y) ≤ 1 and the size of |ρ| provides a normalized
$$

measure of the extent to which this is true.

- ρ = 1 or (ρ = −1) if and only if there exists a positive. (or negative,respectively) constant c such that Y − E(Y ) = c(X − E(X))

## Section 4.3 Conditional distribution


### Conditional Distribution

Motivation: the conditional probability distribution is a probability distribution that describes the distribution of a RV given the occurrence of a particular event of the other RV. Assume that X and Y have a joint pmf f (x, y) : S → (0, 1]. The marginal pmf of X and Y are fX (x) : SX → (0, 1] fY (y) : SY → (0, 1]

$$
SX = {all possible values of X in S} SX (y) = {x|(x, y) ∈ S} for y ∈ SY SY = {all possible values of Y in S} SY (x) = {y|(x, y) ∈ S} for x ∈ SX
$$


By definition,

$$
f (x, y) = P(X = x, Y = y) ∆ = P({X = x, Y = y}), (x, y) ∈ S fX (x) = PX (X = x) ∆ = P({X = x, Y ∈ SY (x)}) = X y∈SY (x) f (x, y) fY (y) = PY (Y = y) ∆ = P({X ∈ SX (y), Y = y}) = X x∈SX (y) f (x, y)
$$


Let

$$
A = {X = x, Y ∈ SY (x)} B = {X ∈ SX (y), Y = y}
$$

Then for (x, y) ∈ S,

$$
A ∩ B = {X = x, Y = y}
$$

and recall the conditional probability of event A given event B is

$$
P(A|B) = P(A ∩ B) P(B) = f (x, y) fY (y) under the assumption P(B) > 0, i.e., fY (y) > 0.
$$


### Conditional pmf

**Definition:**

Conditional pmf of X given Y = y is defined by

$$
g(x|y) = f (x, y) fY (y), x ∈ SX (y) provided that fY (y) > 0.
$$

Similarly, the conditional pmf of Y given that X = x is defined by

$$
h(y|x) = f (x, y) fX (x), y ∈ SY (x) provided that fX (x) > 0.
$$

- What is the interpretation of the conditional pmf g(x|y)?
- What if X and Y are independent?

### Some Remarks

Conditional pmf is a well-defined pmf:

1. h(y|x) > 0
2. P y∈SY (x)

$$
h(y|x) = 1 X y∈SY (x) h(y|x) = X y∈SY (x) f (x, y) fX (x) = P y∈SY (x) f (x, y) fX (x) = fX (x) fX (x) = 1
$$

3. for A ⊆ SY (x)
$$
P(Y ∈A|X = x) = P(X = x, Y ∈ A) P(X = x) = P y∈A f (x, y) fX (x) = X y∈A h(y|x)
$$

Therefore, h(y|x) (resp. g(x|y)) determines the distribution of

$$
probability of events of Y (resp. X) given X = x (resp. Y = y).
$$


If X and Y are independent, then f (x, y) = fX (x)fY (y) and thus

$$
g(x|y) = fX (x), and h(y|x) = fY (y), which implies
$$

- the occurrence of the event Y = y does not change the probability of the occurrence of events of X
- the occurrence of the event X = x does not change the probability of the occurrence of events of Y

### Example 1

**Question:**

Let X and Y have the joint pmf f (x, y) = x + y 21

$$
, x = 1, 2, 3; y = 1, 2.
$$

We have showed fX (x) = 2x + 3 21 , x = 1, 2, 3 fY (y) = y + 2 7 , y = 1, 2. Q1: What is the conditional pmf of X given Y = y? Q2: What is the conditional pmf of Y given X = x? Q3: What is P(1 ≤ X ≤ 2|Y = 1)?


Q1: The conditional pmf of X given Y = y is

$$
g(x|y) = f (x, y) fY (y) = x + y 21 y + 2 7) = x + y 3(y + 2), x = 1, 2, 3; y = 1, 2.
$$

Q2: The conditional pmf of Y given X = x is

$$
h(y|x) = f (x, y) fX (x) = x + y 21 2x + 3 21) = x + y 2x + 3 x = 1, 2, 3; y = 1, 2. Q3: P(1 ≤ X ≤ 2|Y = 1) = 2 X x=1 g(x|1) = 2 X x=1 x + 1 3(1 + 2) = 5 9
$$


### Example 2: Conditionals of Trinomial Distribution

Assume that (X, Y ) ∼ Trinomial(n, pX , pY ). Then what is the

$$
conditional pmf of Y given X = x, i.e., h(y|x)?
$$

First, we recall that X ∼ b(n, pX ), Y ∼ b(n, PY ), and moreover, f (x, y) = n! x!y!(n − x − y)! px X py Y (1 − pX − pY )n−x−y , (x, y) ∈ S,

$$
S = {(x, y)|x + y ≤ n, x = 0, 1, · · ·, n, y = 0, 1, · · ·, n} and fX (x) = n! x!(n−x)!px X (1 − pX)n−x, x ∈ SX = {0, 1, · · ·, n}.
$$

Then we have SY (x) = {0, · · · , n − x}, and for any y ∈ SY (x),

$$
h(y|x) = f (x, y) fX (x) = n! x!y!(n−x−y)! px X py Y (1 − pX − pY)n−x−y n! x!(n−x)!px X (1 − pX)n−x = (n − x)! y!(n − x − y)! py Y (1 − pX − pY)n−x−y (1 − pX)y (1 − pX)n−x−y
$$


Then we have SY (x) = {0, · · · , n − x}, and for any y ∈ SY (x),

$$
h(y|x) = (n − x)! y!(n − x − y)! pY 1 − pX)y (1 − pY 1 − pX)n−x−y
$$

which implies that the conditional distribution of Y given X = x is

$$
Y |X = x ∼ b(n − x, pY 1 − pX).
$$

Similarly, the conditional distribution of X given Y = y is

$$
X|Y = y ∼ b(n − y, pX 1 − pY).
$$


### Conditional Mathematical Expectation

[Conditional Mathematical Expectation] Let g(Y ) be a function of Y . Then the conditional expectation of g(Y ) given X = x

$$
E(g(Y)|X = x) = X y∈SY (x) g(y)h(y|x)
$$

Note: Conditional mathematical expectation is a function.


- When g(Y ) = Y ,
$$
E(Y |X = x) = X y∈SY (x)
$$

yh(y|x) → conditional mean

- When g(Y ) = [Y − E(Y |X = x)]2
$$
Var(Y |X = x) ∆ = E{[Y − E(Y |X = x)]2 |X = x} = X y∈SY (x) [y − E(Y |X = x)]2 h(y|x) = E(Y 2 |X = x) − [E(Y |X = x)]2 → conditional variance
$$


### Example 1, continued

**Question:**

Let X and Y have the joint pmf f (x, y) = x + y 21

$$
, x = 1, 2, 3; y = 1, 2.
$$

We have showed fX (x) = 2x + 3 21 , x = 1, 2, 3 fY (y) = y + 2 7 , y = 1, 2. Q1: What is the expectation of Y given X = 3? Q2: What is the variance of Y given X = 3?


Q1 : E(Y |X = 3) = X y∈SY (3)

$$
yh(y|3) = 2 X y=1 y(3 + y 9) = 14 9 Q2: Var(Y |X = 3) = X y∈SY (3) [y − E(Y |X = 3)]2 h(y|3) = 2 X y=1 (y − 14 9)2 3 + y 9 = 20 81
$$


### E(XY ) through Conditional pmf and Marginal pmf

Calculate E(XY ) through the conditional and marginal pmf. E(XY ) = X (x,y)∈S xyf (x, y) = X x∈SX x X y∈SY (x) yf (x, y) = X x∈SX x X y∈SY (x) yh(y|x)

$$
| {z } conditional expectation of Y |X = x fX (x) | {z }
$$

expectation of function of X = X x∈SX

$$
xE(Y |X = x)fX (x) = E(XE(Y |X))
$$

- With h(y|x), E(Y |X = x) can be computed.
- With E(Y |X = x) and fX (x), E(XY ) can be computed.
- E(Y |X) is a RV whose numerical outcome is E(Y |X = x)

### Example 3: Covariance of Trinomial Distribution

Assume that (X, Y ) ∼ Trinomial(n, pX , pY ). Then what is Cov(X, Y )? First, recall that Cov(X, Y ) = E(XY ) − E(X)E(Y )

- (X, Y ) ∼ Trinomial(n, pX , pY )
- X ∼ b(n, pX ), Y ∼ b(n, pY )
- Y |X = x ∼ b(n − x, pY 1−pX
$$
), X|Y = y ∼ b(n − y, pX 1−pY we have
$$

- E(X) = npX , E(Y ) = npY
- Var(X) = npX (1 − pX ), Var(Y ) = npY (1 − pY )
- E(Y |X = x) = (n − x) pY 1−pX
$$
, E(X|y = y) = (n − y) pX 1−pY
$$


Then recall that E(XY ) = E(XE(Y |X)) E(XY ) = X x∈SX

$$
xE(Y |X = x)fX (x) = X x∈SX x(n − x) pY 1 − pX fX (x) = pY 1 − pX X x∈SX (nx − x2)fX (x) = pY 1 − pX nE(X) − E(X2 = pY 1 − pX nE(X) − Var(X) − (E(X))2 = pY 1 − pX n2 pX − npX (1 − pX) − n2 p2 X = pY 1 − pX (n2 − n)pX (1 − pX) = (n2 − n)pX pY which implies
$$

Cov(X, Y ) = E(XY ) − E(X)E(Y ) = (n2 − n)pX pY − npX npY = −npX pY


## Section 4.4 Bivariate Distribution of Continuous Type


### Bivariate Continuous RV

**Definition:**

Let X and Y be two continuous random variables and (X, Y ) be a pair of RVs with their range denoted by S ⊆ R2. Then (X, Y ) or X and Y is said to be a bivariate continuous RV. Moreover, let SX ⊆ R and SY ⊆ R denote the range of X and Y , respectively.

$$
S = {all possible values of (X, Y)} SX = {all possible values of X} = x|(x, y) ∈ S SY = {all possible values of Y } = y|(x, y) ∈ S
$$

Then, it holds that S ⊆ SX × SY = (x, y)|x ∈ SX , y ∈ SY


### Roadmap for bivariate continuous random

distributions To study the bivariate continuous random variable discrete RV −→ continuous RV Mathematical expectations pmf −→ pdf mean joint pmf −→ joint pdf variance marginal pmf −→ marginal pdf covariance conditional pmf −→ conditional pdf correlation coefficient


# Lecture 17


### Review of the last lecture

Key concepts and/or techniques:

- Conditional distribution Motivation: it is a probability distribution that describes the distribution of a RV given the occurrence of a particular event of the other RV. For example, the conditional pmf of X given Y = y is
$$
g(x|y) = f (x, y) fY (y), x ∈ SX (y) provided that fY (y) > 0.
$$

- Conditional mathematical expectations The conditional expectation of g(Y ) given X = x
$$
E(g(Y)|X = x) = X y∈SY (x) g(y)h(y|x)
$$


[Conditional pmf] Conditional pmf of X given Y = y is defined by

$$
g(x|y) = f (x, y) fY (y), x ∈ SX (y) provided that fY (y) > 0.
$$

Similarly, conditional pmf of Y given that X = x is defined by

$$
h(y|x) = f (x, y) fX (x), y ∈ SY (x) provided that fX (x) > 0.
$$


Conditional pmf Conditional pmf is a well-defined pmf

1. h(y|x) > 0
2. P y∈SY (x)

$$
h(y|x) = 1
$$

3. for A ⊆ SY (x)
$$
P(Y ∈A|X = x) = X y∈A h(y|x)
$$


[Conditional Mathematical Expectation] Let g(Y ) be a function of Y . Then the conditional expectation of g(Y ) given X = x

$$
E(g(Y)|X = x) = X y∈SY (x) g(y)h(y|x)
$$

- When g(Y ) = Y , conditional mean
$$
E(Y |X = x) = X y∈SY (x) yh(y|x)
$$

- When g(Y ) = [Y − E(Y |X = x)]2, conditional variance
$$
Var(Y |X = x) ∆ = E{[Y − E(Y |X = x)]2 |X = x}
$$


## Section 4.4 Bivariate Distribution of Continuous Type


### Bivariate Continuous RV

**Definition:**

Let X and Y be two continuous random variables and (X, Y ) be a pair of RVs with their range denoted by S ⊆ R2. Then (X, Y ) or X and Y is said to be a bivariate continuous RV. Moreover, let SX ⊆ R and SY ⊆ R denote the range of X and Y , respectively.

$$
S = {all possible values of (X, Y)} SX = {all possible values of X} = x|(x, y) ∈ S SY = {all possible values of Y } = y|(x, y) ∈ S
$$

Then, it holds that S ⊆ SX × SY = (x, y)|x ∈ SX , y ∈ SY


### Roadmap for bivariate continuous random

distributions To study the bivariate continuous random variable discrete RV −→ continuous RV Mathematical expectations pmf −→ pdf mean joint pmf −→ joint pdf variance marginal pmf −→ marginal pdf covariance conditional pmf −→ conditional pdf correlation coefficient


distributions To study the bivariate continuous random variable discrete RV −→ continuous RV Mathematical expectations pmf −→ pdf mean joint pmf −→ joint pdf variance marginal pmf −→ marginal pdf covariance conditional pmf −→ conditional pdf correlation coefficient


### Joint pdf

**Definition:**

The joint pdf of two continuous RVs X and Y is a function f (x, y) : S → (0, ∞) with the following properties:

1. f (x, y) > 0, (x, y) ∈ S
2. RR S f (x, y)dxdy = 1 3. P((X, Y ) ∈ A) ∆

$$
= P({(X, Y) ∈ A}) = ZZ A f (x, y)dxdy, A ⊆ S
$$


### Remarks

Recall the geometric interpretation of double integral: P((X, Y ) ∈ A) = ZZ A f (x, y)dxdy calculates the volume of the solid under the surface z = f (x, y) over the region A in the the xy-plane.


- Very often, we extend the definition domain of f (x, y) from S to R × R by letting f (x, y) = 0, for (x, y) / ∈ S and R ∞ −∞ R ∞ −∞ f (x, y)dxdy = 1
- Bottom line: If the set A is rectangular with its line segments parallel to the coordinate axes, i.e.,
$$
A = {(x, y)|a ≤ x ≤ b, c ≤ y ≤ d},
$$

then the double integral becomes P((X, Y ) ∈ A) = Z b a Z d c f (x, y)dydx = Z d c Z b a f (x, y)dxdy


- General case: P((X, Y ) ∈ A) = ZZ A f (x, y)dxdy

- General case: Let
$$
AX = {x|(x, y) ∈ A}, AY (x) = {y|(x, y) ∈ A} for x ∈ AX
$$

Then P((X, Y ) ∈ A) = Z AX Z AY (x) f (x, y)dydx


- General case: Let
$$
AY = {y|(x, y) ∈ A}, AX (y) = {x|(x, y) ∈ A} for y ∈ AY
$$

Then P((X, Y ) ∈ A) = Z AY Z AX (y) f (x, y)dxdy


### Marginal pdf

**Definition:**

The marginal pdf of X, fX (x) : SX → (0, ∞) fX (x) = Z SY (x) f (x, y)dy

$$
SY (x) = {y|(x, y) ∈ S} for x ∈ SX
$$

The marginal pdf of Y , fY (y) : SY → (0, ∞) fY (y) = Z SX (y)f (x, y)dx

$$
SX (y) = {x|(x, y) ∈ S} for y ∈ SY
$$


### Example 1, page 156

**Question:**

Let X and Y have the joint pdf f (x, y) = 3 2 x2

$$
(1 − |y|), −1 < x < 1, −1 < y < 1 =⇒ SX = {x| − 1 < x < 1} SY = {y| − 1 < y < 1} S = {(x, y)| − 1 < x < 1, −1 < y < 1}
$$

Q1: Let A = {(x, y)|0 < x < 1, 0 < y < x}. What is the probability of A? Q2: What is the marginal pdf of X and Y ? Q3: What is the expectation of X?


Q1:

$$
P(A) = Z 1 0 \int_0^x 3 2 x2 (1 − |y|)dydx = Z 1 0 3 2 x2 (x − 1 2 x2)dx = 3 2 · 1 4 x4 1 0 − 3 4 · 1 5 x5 1 0 = Z 1 0 Z 1 y 3 2 x2 (1 − |y|)dxdy = Z 1 0 3 2 · 1 3 x3 1 y (1 − |y|)dy = 9 40
$$


Q2: For x ∈ SX , fX (x) = Z SY (x) f (x, y)dy = Z 1 −1 3 2 x2

$$
(1 − |y|)dy = 3 2 x2 (2 + (−1)) = 3 2 x2
$$

For y ∈ SY , fY (y) = Z SX (y) f (x, y)dx = Z 1 −1 3 2 x2

$$
(1 − |y|)dx = 3 2 (1 − |y|) 1 3 x3 1 −1 = 1 − |y|
$$


Q3:

$$
E(X) = Z SX xfX (x)dx = Z 1 −1 x 3 2 x2 dx = 0 E(X) = Z Z S xf (x, y)dxdy = Z 1 −1 Z 1 −1 3 2 x3 (1 − |y|)dxdy = Z 1 −1 3 2 x3 dx Z 1 −1 (1 − |y|)dy = 0
$$


### Mathematical Expectation

**Definition:**

Let g(X, Y ) be a function of X and Y , whose joint pdf f (x, y) : S → (0, ∞). Then E[g(X, Y )] = ZZ S g(x, y)f (x, y)dxdy Note: Mathematical expectation is a linear operator: E[c1g1(X, Y ) + c2g2(X, Y )] = c1E[g1(X, Y )] + c2E[g2(X, Y )]


- g(X, Y ) = X → mean of X E[X] = ZZ S xf (x, y)dxdy = Z SX x Z SY (x) f (x, y)dydx = Z SX xfX (x)dx
- g(X, Y ) = (X − E[X])2 → variance of X Var[X] = ZZ S (x − E[X])2 f (x, y)dxdy = Z SX (x − E[X])2 Z SY (x) f (x, y)dydx = Z SX (x − E[X])2 fX (x)dx

### Example 2, page 155

**Question:**

Let X and Y have the joint pdf f (x, y) = ( 4 3 )(1 − xy) with 0 ≤ x ≤ 1, 0 ≤ y ≤ 1 Q1 Find the marginal pdfs of X and Y ? Q2 Find the expectation of X? Q3 Find the variance of X Q1 : fX (x) = Z SY (x) f (x, y)dy = Z 1 0 4 3 (1 − xy)dy = 4 3 − 4 3 x 1 2 y2 1 0 = 4 3 (1 − 1 2 x)


fY (y) = Z SX (y) f (x, y)dx = Z 1 0 4 3 (1 − xy)dx = 4 3 (1 − 1 2 y) Q2: E[X] = Z SX xfX (x)dx = Z 1 0 x 4 3 (1 − 1 2 x)dx = 4 3 · 1 2 x2 1 0 − 4 6 · 1 3 x3 1 0 = 4 9 Q3: Var[X] = Z SX (x − E[X])2 fX (x)dx = Z 1 0 (x − 4 9 )2 4 3 (1 − 1 2 x)dx


### Independent Continuous RVs

**Definition:**

Two continuous RVs X and Y are independent if f (x, y) = fX (x)fY (y), x ∈ SX , y ∈ SY If X and Y are not independent, then we say X and Y are dependent. When X and Y are independent,

$$
S = SX × SY. S is said to be rectangular
$$

which is a necessary condition for independence of X and Y .


### Example 2 — revisited

Note that f (x, y) = ( 4 3 )(1 − xy) with 0 ≤ x ≤ 1, 0 ≤ y ≤ 1 fX (x) = 4 3 (1 − 1 2 x) fY (y) = 4 3 (1 − 1 2 y) Since f (x, y) ̸= fX (x)fY (y), X and Y are NOT independent.


### Covariance and Correlation Coefficient

**Definition:**

Cov(X, Y ) = E[(X − E[X])(Y − E[Y ])] ρ(X, Y ) = Cov(X, Y ) p Var(X) p Var(Y )

$$
, Var(X) > 0, Var(Y) > 0.
$$

Moreover, by the linear operator property of the mathematical expectation, we have Cov(X, Y )=E(XY ) − E(X)E(Y )


### Conditional pdf

**Definition:**

Let X and Y have a joint pdf f (x, y) : S → (0, ∞) and marginal pdf fX (x) : SX → (0, ∞) and fY (y) : SY → (0, ∞).

- The conditional pdf of Y , given that X = x are
$$
h(y|x) = f (x, y) fX (x)
$$

for fX (x) > 0, y ∈ SY (x) For A ⊆ SY (x), P(Y ∈A|X = x) = Z y∈A h(y|x)dy.

- The conditional pdf of X, given that Y = y are
$$
g(x|y) = f (x, y) fY (y)
$$

for fY (y) > 0, x ∈ SX (y) For A ⊆ SX (y), P(X ∈A|Y = y) = Z x∈A g(x|y)dx.


### Conditional mathematical expectation

**Definition:**

The conditional mathematical expectation of a function of Y , g(Y ), given that X = x is

$$
E(g(Y)|X = x) = Z SY (x) g(y)h(y|x)dy
$$

The conditional mean and variance of Y , given that X = x are

$$
E(Y |X = x) = Z SY (x) yh(y|x)dy Var(Y |X = x) = E{[Y − E(Y |X = x)]2 |X = x} = Z SY (x) [y − E(Y |X = x)]2 h(y|x)dy = E[Y 2 |X = x] − [E(Y |X = x)]2
$$

Note: conditional mathematical expectation is a function.


### E(XY ) through Conditional pdf and Marginal pdf

Calculate E(XY ) through the conditional and marginal pdf. E(XY ) = ZZ S xyf (x, y)dxdy = Z SX x Z SY (x) yf (x, y)dydx = Z SX x Z SY (x) yh(y|x)dy

$$
| {z } conditonal expectation of Y |X = x fX (x)dx | {z }
$$

expectation of function of X = Z SX

$$
xE(Y |X = x)fX (x)dx = E(XE(Y |X))
$$

- With h(y|x), E(Y |X = x) can be computed.
- With E(Y |X = x) and fX (x), E(XY ) can be computed.
- E(Y |X) is a RV whose numerical outcome is E(Y |X = x)

### Example 3, page 157

**Question:**

Let X and Y be two continuous RVs with f (x, y) = 2, 0 ≤ x ≤ y ≤ 1

$$
S = {(x, y)|0 ≤ x ≤ y ≤ 1}, SX = SY = [0, 1]
$$

Q1: fX (x), fY (y), E(X), E(Y ) ? Q2: h(y|x), E(Y |X = x), Var(Y |X = x) ? Q3: P(3 4 ≤ Y ≤ 7

$$
8|X = 1 4) ?
$$


Q1: fX (x) = Z SY (x) f (x, y)dy = Z 1 x 2dy = 2(1 − x), 0 ≤ x ≤ 1 fY (y) = Z SX (y) f (x, y)dx = Z y 0 2dy = 2y, 0 ≤ y ≤ 1

$$
E(X) = Z SX xfX (x)dx = Z 1 0 x2(1 − x) = 1 3 E(Y) = Z SY yfY (y)dy = Z 1 0 2y2 dy = 2 3
$$


Q2:

$$
h(y|x) = f (x, y) fX (x) = 1 1 − x, 0 ≤ x ≤ y ≤ 1. E(Y |X = x) = Z SY (x) yh(y|x)dy = Z 1 x y 1 1 − x dy = 1 2(1 − x) (1 − x2) = 1 2 (1 + x) Var(Y |X = x) = Z SY (x) [y − 1 2 (1 + x)]2 h(y|x)dy = Z 1 x 1 1 − x [y − 1 2 (1 + x)]2 dy = 1 3 1 1 − x [y − 1 2 (1 + x)]3 1 x = 1 12 (1 − x)2
$$


Q3: P( 3 4 ≤ Y ≤ 7 8

$$
|X = 1 4 = Z 7 8 3 4 h(y| 1 4)dy = Z 7 8 3 4 1 1 − 1 4 dy = 4 3 7 8 − 3 4) = 1 6
$$


# Lecture 18


### Review of Last Lecture

Key concepts and/or techniques: Let X and Y be two continuous random variables and (X, Y ) be a pair of RVs with their range denoted by S ⊆ R2. Then (X, Y ) or X and Y is said to be a bivariate continuous RV. [Road map] To study the bivariate continuous random variable discrete RV −→ continuous RV Mathematical expectations pmf −→ pdf mean joint pmf −→ joint pdf variance marginal pmf −→ marginal pdf covariance conditional pmf −→ conditional pdf correlation coefficient


[Marginal pdf] The marginal pdf of X and Y are: fX (x) = Z SY (x) f (x, y)dy : SX → (0, ∞)

$$
SY (x) = {y|(x, y) ∈ S} for x ∈ SX fY (y) = Z SX (y) f (x, y)dx: SY → (0, ∞) SX (y) = {x|(x, y) ∈ S} for y ∈ SY
$$


[Covariance and Correlation Coefficient] Let g(X, Y ) be a function of X and Y , whose joint pdf f (x, y) : S → [0, ∞). Then E[g(X, Y )] = ZZ S g(x, y)f (x, y)dxdy

1. covariance Cov(X, Y )
2. correlation coefficient ρ(X, Y )
[Independent Variables] Two continuous RVs X and Y are independent if f (x, y) = fX (x)fY (y), x ∈ SX , y ∈ SY


[Conditional pdf and Conditional Expectation] The conditional pdf, mean, and variance of Y , given that

$$
X = x are h(y|x) = f (x, y) fX (x)
$$

for fX (x) > 0, y ∈ SY (x)

$$
P(Y ∈A|X = x) = Z y∈A h(y|x)dy, A ⊆ SY (x) E(Y |X = x) = Z SY (x) yh(y|x)dy Var(Y |X = x) = E{[Y − E(Y |X = x)]2 |X = x} = Z SY (x) [y − E(Y |X = x)]2 h(y|x)dy = E[Y 2 |X = x] − [E(Y |X = x)]2
$$


## Section 4.5 Bivariate Normal Distribution


### Description of Bivariate Normal Distribution

When observed your grade points from high school and from the first year in college, the relative frequency takes the bell-shaped surface in 3D space.


### Pdf of Bivariate Normal Distribution

Pdf of Bivariate Normal Distribution Let X and Y be 2 continuous RVs and have the joint pdf f (x, y) = 1 2πσX σY p 1 − ρ2 exp[− 1 2 q(x, y)], x ∈ R, y ∈ R, q(x, y) = 1 1 − ρ2 " x − µX σX !2 − 2ρ x − µX σX ! y − µY σY ! + y − µY σY !2# ≥ 0 where µX , µY ∈ R, σX , σY > 0 and |ρ| < 1. Then X and Y are said to be bivariate normally distributed. Key components: Scaled exponential function with a quadratic and negative function as its exponent.


### Properties of Bivariate Normal Distribution

1. Marginal pdf of X and Y are normal with
X ∼ N(µX , σ2 X ), Y ∼ N(µY , σ2 Y )

2. Conditional pdf of X given that Y = y is normal with mean
µX + σX σY ρ(y − µY ) and variance (1 − ρ2 )σ2 X i.e.,

$$
X|Y = y ∼ N µX + σX σY ρ(y − µY), (1 − ρ2)σ2 X
$$

Moreover,

$$
Y |X = x ∼ N µY + σY σX ρ(x − µX), (1 − ρ2)σ2 Y
$$


### Proof of the Two Properties

First, recall that fX (x) = Z ∞ −∞ f (x, y)dy. Clearly, it is equivalent to prove that fX (x) = 1 / \sqrt{2π}σX exp − 1 2 x − µX σX )2 ! . To this goal, we arrange f (x, y) as follows: f (x, y) = 1 2πσX σY p 1 − ρ2 × exp − 1 2(1 − ρ2) [( y − µY σY − ρ x − µX σX )]2 − 1 2 x − µX σX )2 ! = 1 / \sqrt{2π}σX exp − 1 2 x − µX σX )2 ! × h(y|x)


$$
h(y|x) = 1 / \sqrt{2π}σY p 1 − ρ2 exp − 1 2(1 − ρ2) [(y − µY σY − ρ x − µX σX)]2 ! = 1 / \sqrt{2π} p (1 − ρ2)σ2 Y exp (− 1 2 " y − [µY + ρσY σX (x − µX)] p (1 − ρ2)σ2 Y #2
$$

Clearly, to complete the proof, we only need to show that Z ∞ −∞

$$
h(y|x)dy = 1
$$

which is true because h(y|x) is the probability density function of N(µY + σY σX ρ(x − µX ), (1 − ρ2)σ2 Y ). Actually, h(y|x) is the conditional probability density function of Y given X = x because

$$
h(y|x) = f (x, y) fX (x).
$$


### Example 1, page 165

**Question:**

Observe a group of college students. Let X and Y denote their grades in high school and in the 1st year in college, respectively, have a bivariate normal distribution with

$$
µX = 2.9, µY = 2.4, σX = 0.4, σY = 0.5 and ρ = 0.8 Find P(2.1 < Y < 3.3) and P(2.1 < Y < 3.3|X = 3.2).
$$

Since Y ∼ N(µY , σ2

$$
Y) = N(2.4, 0.52), then P(2.1 < Y < 3.3) = P 2.1 − 2.4 0.5 < Y − 2.4 0.5 < 3.3 − 2.4 0.5 = Φ(1.8) − Φ(−0.6) = 0.69
$$


Note that

$$
Y |X = x ∼ N µY + σY σX ρ(x − µX), (1 − ρ2)σ2 Y
$$

Let X = 3.2. Then Y |X = 3.2 ∼ N(2.7, 0.32)

$$
P(2.1 < Y < 3.3|X = 3.2) = P (2.1 − 2.7 0.3 < Y − 2.7 0.3 < 3.3 − 2.7 0.3 X = 3.2 = Φ(2) − Φ(−2) = 0.95
$$


### Properties of Bivariate Normal Distribution

3. Independence ⇐⇒ Uncorrelation
- prove that ρ is indeed the correlation coefficient of X and Y , that is, Cov(X, Y ) = ρ p Var(X) p Var(Y ) = ρσX σY
- Uncorrelation means ρ = 0 =⇒ f (x, y) = fX (x)fY (y) means independence

### E(XY ) through Conditional pdf and Marginal pdf

Calculate E(XY ) through the conditional and marginal pdf. E(XY ) = ZZ S xyf (x, y)dxdy = Z SX x Z SY (x) yf (x, y)dydx = Z SX x Z SY (x) yh(y|x)dy

$$
| {z } conditonal expectation of Y |X = x fX (x)dx | {z }
$$

expectation of function of X = Z SX

$$
xE(Y |X = x)fX (x)dx = E(XE(Y |X))
$$

- With h(y|x), E(Y |X = x) can be computed.
- With E(Y |X = x) and fX (x), E(XY ) can be computed.
- E(Y |X) is a RV whose numerical outcome is E(Y |X = x)

### Covariance for bivariate Gaussian RV

Cov(X, Y ) = E(XY ) − E(X)E(Y ) We only need to consider how to calculate E(XY ) through the conditional pdf and the marginal pdf. E(XY ) = Z SX

$$
xE(Y |X = x)fx (x)dx = Z SX x(µY + σY σX ρ(x − µX))fx (x)dx = E(X)µY + σY σX ρE(X2) − σY σX ρµX E(X) = µX µY + σY σX ρ(σ2 X + µ2 X) − σY σX ρµ2 X = µX µY + ρσX σY This implies Cov(X, Y) = ρσX σY and ρ(X, Y) = ρ.
$$


### Geometrical interpretation, page 166

Let z = f (x, y) and draw it in x − y − z 3-dimensional space


Let z = f (x, y) and draw it in x − y − z 3-dimensional space -5 -4 -3 -2 -1 0 1 2 3 4 5 0 0.05 0.1 0.15 0.2 0.25 0.3 0.35 0.4

1. Consider z = f (x0, y) = fX (x0)h(y|x0)
- the intersection of the surface z = f (x, y) with the plane x = x0, which is parallel to the yz-plane
- a bell-shaped curve and has the shape of a normal pdf

Let z = f (x, y) and draw it in x − y − z 3-dimensional space -5 -4 -3 -2 -1 0 1 2 3 4 5 0 0.05 0.1 0.15 0.2 0.25 0.3 0.35 0.4

2. Consider z = f (x, y0) = fY (y0)g(x|y0)
- the intersection of the surface z = f (x, y) with the plane y = y0, which is parallel to the xz-plane
- a bell-shaped curve and has the shape of a normal pdf

### Geometrical interpretation , page 166

3. Consider z0 = f (x, y) with 0 < z0 < 1
2πσX σY \sqrt{1}−ρ2

- the intersection of the surface z = f (x, y) with the plane z = z0, which is parallel to the xy-plane
- an ellipse exp[− 1 2 q(x, y)] = z0 · 2πσX σY p 1 − ρ2 Taking logarithm yields x − µX σX )2 − 2ρ x − µX σX ) ( y − µY σY + Y − µY σY )2 = −2(1 − ρ2 ) ln(z02πσX σY p 1 − ρ2) which corresponds to an ellipse.

We can draw these ellipses for different z0 on the xy-plane, which are called level curves or contours. -3 -2 -1 0 1 2 3 x -3 -2 -1 0 1 2 3 y


### Example 1, revisited

Observe a group of college students. Let X and Y denote their grades in high school and in the 1st year in college, respectively, have a bivariate normal distribution with

$$
µX = 2.9, µY = 2.4, σX = 0.4, σY = 0.5 and
$$

- ρ = 0.9
- ρ = −0.9
- ρ = −0.999
- ρ = −0.999
- ρ = 0 We draw random numbers from the bivariate normal distribution, and show the relation between the patterns of the random numbers and the value of the correlation coefficient.

- ρ = 0.9

- ρ = −0.9

- ρ = 0.999

- ρ = −0.999

- ρ = 0

## Chapter 5. Distribution of Functions of Random

Variables Section 5.1 Function of one random variable


### Function of One Random Variable

**Question:**

Let X be a RV of either discrete or continuous type. Consider a function of X, say Y = u(X). Then Y is also a RV and has its pmf or pdf. How to compute the pmf or pdf of Y ? In what follows, we consider the case where Y = u(X) is a one-to-one mapping.


### Discrete case

**Question:**

Let X be a discrete RV with pmf f (x) : SX → (0, 1], and

$$
Y = u(X) be a one-to-one mapping with inverse X = v(Y).
$$

Our goal is to calculate the pmf of Y , say g(y). Then the pmf of Y , denoted by g(y) : SY → (0, 1] is

- SY = {y|y = u(x), x ∈ SX }
- for any y ∈ SY ,
$$
g(y) = P(Y = y) = P(u(X) = y) = P(X = v(y)),
$$

Since P(X = x) = f (x),

$$
g(y) = f [v(y)] for y ∈ SY
$$


### Example 1, page 177

**Question:**

Let X have a Poisson distribution with λ = 4 and its pmf takes the form of

$$
f (x) = 4x e−4 x!, x = 0, 1, 2, · · ·
$$

If Y = \sqrt{X}, what is the pmf g(y) of Y ?

$$
First, SY = {0, 1, \sqrt{2}, \sqrt{3}, · · · }, and then Y = u(X) = \sqrt{X} =⇒ X = v(Y) = Y 2 g(y) = P(Y = y) = P(\sqrt{X} = y) = P(X = y2 = f (y2) = 4y2 e−4 (y2)!, y = 0, 1, \sqrt{2}, \sqrt{3}, · · ·
$$


### Continuous Case: the idea

**Question:**

Let X be a continuous RV with pdf f (x) : [c1, c2] → [0, ∞) and Y = u(X) is a function of X. Our goal is to calculate the pdf of Y , say g(y). For a continuous RV X, recall the relation between a pdf f (x) and its corresponding cdf F(x):

$$
F(x) = Z x −∞ f (t)dt ⇒ F′ (x) = dF(x) dx = f (x)
$$

where F(x) is differentiable.


### Continuous Case: Case 1

- Case 1: Y = u(X) is continuous, strictly increasing, has inverse function X = v(Y ), whose derivative dv(y) dy exists.
1. Determine the cdf of Y , G(y), y ∈ SY .
We first find the sample space of Y , SY . Since

$$
Y = u(X) is continuous and increasing, SY = [d1, d2] with d1 = u(c1) and d2 = u(c2). G(y) = P(Y ≤ y) = P(u(X) ≤ y) = P(X ≤ v(y)) = F(v(y))
$$


2. Determine the pdf of Y , g(y), y ∈ SY .
$$
g(y) = G′ (y) = dG(y) dy = F′ (v(y))v′ (y) = f (v(y))v′ (y) = f (v(y)) dv(y) dy = f (v(y)) dv(y) dy, y ∈ SY
$$


### Continuous Case: Case 2

- Case 2: Y = u(X) is continuous, strictly decreasing and has inverse function X = v(Y ), whose derivative dv(y) dy exists.
1. Determine the cdf of Y , G(y), y ∈ SY .
We first find the sample space of Y , SY . Since Y = u(X) is continuous and strictly decreasing SY = [d2, d1] with

$$
d1 = u(c1) and d2 = u(c2). G(y) = P(Y ≤ y) = P(u(X) ≤ y) = P(X ≥ v(y)) = 1 − P(X ≤ v(y)) = 1 − F(v(y))
$$


2. Determine the pdf of Y , g(y), y ∈ SY .
$$
g(y) = G′ (y) = dG(y) dy = −F′ (v(y))v′ (y) = −f (v(y))v′ (y) = −f (v(y)) dv(y) dy = f (v(y)) dv(y) dy y ∈ SY
$$

Summary: for both strictly increasing and decreasing cases,

$$
g(y) = f (v(y)) dv(y) dy
$$


# Lecture 19


### Review of Last Lecture

Key concepts and/or techniques:

- bivariate normal distribution and its properties
1. marginal distributions are normal
2. conditional distributions are normal
3. independence ⇐⇒ Uncorrelation
- find the distribution of the function of RVs, i.e., determine the pmf or pdf of the functions of RVs

**Definition:**

Let X and Y be 2 continuous RVs and have the joint pdf f (x, y) = 1 2πσX σY p 1 − ρ2 exp[− 1 2 q(x, y)], x ∈ R, y ∈ R, q(x, y) = 1 1 − ρ2 " x − µX σX !2 − 2ρ x − µX σX ! y − µY σY ! + y − µY σY !2# ≥ 0 where µX , µY ∈ R, σX , σY > 0 and |ρ| < 1. Then X and Y are said to be bivariate normally distributed. Key components: Scaled exponential function with a quadratic and negative function as its exponent.


1. Marginal distributions are normal:
X ∼ N(µX , σ2 X ), Y ∼ N(µY , σ2 Y )

2. Conditional distributions are normal:
$$
X|Y = y ∼ N µX + σX σY ρ(y − µY), (1 − ρ2)σ2 X Y |X = x ∼ N µY + σY σX ρ(x − µX), (1 − ρ2)σ2 Y
$$

3. Independence ⇐⇒ Uncorrelation

[Function of One Random Variable] Let X be a RV of either discrete or continuous type with its pmf or pdf denoted by f (x). Consider a function of X, say

$$
Y = u(X). Then Y is also a RV and has its pmf or pdf.
$$

How to compute the pmf or pdf of Y ? In what follows, we consider the case where Y = u(X) is a one-to-one mapping.


1. For discrete RV, when Y = u(X) be a one-to-one mapping
with inverse X = v(Y ). Then the pmf of Y is

$$
g(y) = f [v(y)] for y ∈ SY
$$

2. For continuous RV, when Y = u(X) is continuous, strictly
decreasing or increasing and has inverse function X = v(Y ), whose derivative dv(y) dy exists, the pdf of Y , denoted by g(y),

$$
g(y) = f (v(y)) dv(y) dy
$$


### Example 2, page 174

Let X have the pdf

$$
f (x) = 3(1 − x)2, 0 < x < 1.
$$

Consider Y = (1 − X)3 and calculate the pdf of Y , g(y).


$$
Y = u(X) = (1 − X)3
$$

−→ continuous, strictly decreasing

$$
Inverse function −→ X = v(Y) = 1 − Y 1 3
$$

1. The sample space of Y is SY = (0, 1), since 0 < x < 1.
2.

$$
g(y) = f (v(y)) dv(y) dy where dv(y) dy = − 1 3 y−2 3 = 3(1 − (1 − y 1 3))2 − 1 3 y−2 3 = 1, 0 < y < 1 Y ∼ U(0, 1)
$$


### Theorem 5.1-1, page 175

Given a random distribution, it is possible to construct a RV such that this RV has the given random distribution.

**Theorem 5.1-1 [Random Number Generator]:**

Let Y ∼ U(0, 1) and F(x) : (a, b) → [0, 1], where a could be −∞ and b could be ∞, have the properties of the cdf of a

$$
continuous RV, such that F(a) = 0, F(b) = 1 and is strictly
$$

increasing. Then X = F−1(Y ) is continuous RV with cdf F(x).


Proof: Idea — we need to show P(X ≤ x) = F(x) P(X ≤ x) = P(F−1 (Y ) ≤ x) = P(Y ≤ F(x))

$$
since {y|F−1 (y) ≤ x} = {y|y ≤ F(x)}.
$$

Note that Y ∼ U(0, 1) =⇒ P(Y ≤ y)

$$
0<y<1 = = = = = = Z y 0 1dz = y
$$

Therefore,

$$
P(X ≤ x) = P(Y ≤ F(x)) = F(x)
$$


### Remarks

**Theorem 5.1-1 can be used to construct a random number:**

generator for distributions with strictly increasing cdf based on the random generator for a uniform distribution. Random number generator

1. Generate a random number y from U(0, 1)
2. Take x = F−1(y)
Then x is a random number generated from the distribution or RV with cdf F(x).


### Example 3

**Question:**

Assume that we know how to generate a random number from Y ∼ U(0, 1).

- Can we generate a random number from the exponential distribution with parameter θ, whose pdf is given by
$$
f (x) = 1 θ e− x θ, x ≥ 0
$$

- Can we run computer simulation to collect the waiting time until the first customer that arrives at a cinema or a hospital?

The cdf of X is

$$
F(x) = P(X ≤ x) = \int_0^x 1 θ e− t θ dt = 1 − e− x θ, x ≥ 0,
$$

which is strictly increasing.

1. If we know how to generate a random number from
Y ∼ U(0, 1), say the random number generated is y.

2. Then x = F−1(y) is the random number generated from the
exponential distribution with θ, where x = F−1 (y) = −θ ln(1 − y), y ∈ (0, 1)


### Histogram for continuous distribution

The simplest form of a histogram is constructed as follows

1. divide (or ”bin”) the sample space of the distribution into a
sequence of adjacent, non-overlapping and equally spaced subintervals.

2. treat each subinterval as an event, then count how many
observed numerical outcomes fall into each subinterval and calculate the relative frequency

3. draw a rectangle erected over the bin with height equal to the
relative frequency divided by the width of each subinterval. Remark:

- Note that the area of the histogram is equal to 1, thus histogram gives an approximation of the probability density function of the underlying random variable.

### Example 3

The histogram of 10000 random numbers y generated from U(0, 1)


The histogram of 10000 random numbers x for exponential distribution with θ = 4


Matlab script for the random number generator: figure(1); y=rand(10000,1); % generate 10000 random number y from U(0,1) histogram(y,’normalization’,’pdf’) % draw the histogram of 10000 y hold on; plot(0:0.01:1,ones(1,length(0:0.01:1)),’r’, ’linewidth’,2) % plot the true pdf of U(0,1) grid on; legend(’histogram’, ’true pdf’) figure(2); theta=4; x=-theta*log(1-y); % generate 10000 random number x histogram(x,’normalization’,’pdf’) % draw the histogram of 10000 x hold on; plot(0:0.01:25,exp(-(0:0.01:25)/theta)/theta,’r’, ’linewidth’,2) % plot the true pdf of exponential distribution with theta=4 grid on;


### Theorem 5.1-2, page 176

[Theorem 5.1-2] Suppose that X is a continuous RV with SX = (a, b), and moreover, its cdf F(x) is strictly increasing. Then the RV Y , defined by Y = F(X), has a uniform distribution, that is, Y ∼ U(0, 1).


Proof: Since F(a) = 0, F(b) = 1 and F(x) is strictly increasing,

$$
Y = F(X) with the range SY = [0, 1].
$$

Consider the cdf of Y : P(Y ≤ y) = P(F(X) ≤ y), y ∈ [0, 1]


Since F(x) is strictly increasing, {F(X) ≤ y} ⇐⇒ {X ≤ F−1(y)}.

$$
P(Y ≤ y) = P(F(X) ≤ y) = P(X ≤ F−1 (y)), 0 ≤ y ≤ 1.
$$

Since P(X ≤ x) = F(x), we have P(Y ≤ y) = F(F−1 (y)) = y, 0 ≤ y ≤ 1 −→ cdf of U(0, 1)


### Example 2, page 174, continued

Let X have the pdf

$$
f (x) = 3(1 − x)2, 0 < x < 1
$$

Consider Y = (1 − X)3 and then Y ∼ U(0, 1). The result can be obtained from Theorem 5.1-2. Since

$$
F(x) = 1 − (1 − x)3
$$

is strictly increasing, then

$$
F(X) = 1 − (1 − X)3 ∼ U(0, 1)
$$

which implies (1 − X)3 = [1 − F(X)] ∼ U(0, 1).


### The case: Y = u(X) not one-to-one

[Function of One Random Variable] Let X be a RV of either discrete or continuous type with its pmf or pdf denoted by f (x). Consider a function of X, say

$$
Y = u(X). Then Y is also a RV and has its pmf or pdf.
$$

How to compute the pmf or pdf of Y ? When Y = u(X) is not one-to-one, there is no general result.


### Example 4

**Question:**

Assume that X is a continuous RV with pdf

$$
f (x) = 1 π(1 + x2) x ∈ (−∞, ∞)
$$

Let Y = X2. Find the pdf of Y . Clearly, SY = [0, ∞) Let the cdf of Y be G(y). Then G(y) = P(Y ≤ y), y ∈ [0, ∞) = P(X2 ≤ y) = P(− \sqrt{y} ≤ X ≤ \sqrt{y}) = Z \sqrt{y} − \sqrt{y} f (x)dx


G(y) = P(Y ≤ y), y ∈ [0, ∞) = P(X2 ≤ y) = P(− \sqrt{y} ≤ X ≤ \sqrt{y}) = Z \sqrt{y} − \sqrt{y} f (x)dx = Z \sqrt{y} − \sqrt{y} 1 π(1 + x2) dx = 2 Z \sqrt{y} 0 1 π(1 + x2) dx

$$
⇒ g(y) = G′(y) = 2 π(1+y) × 1 2 × 1 \sqrt{y} = 1 π(1+y) \sqrt{y}
$$


# Lecture 20: (1)


### Review of Last Lecture

Key concepts and/or techniques: [Function of One Random Variable] Let X be a RV of either discrete or continuous type with its pmf or pdf denoted by f (x). Consider a function of X, say

$$
Y = u(X). Then Y is also a RV and has its pmf or pdf.
$$

How to compute the pmf or pdf of Y ?

1. Y = u(X) is one-to-one
2. Random number generator: let Y ∼ U(0, 1), F(x) is a strictly
increasing cdf of a continuous random distribution and then

$$
X = F−1(Y) is a continuous RV with F(x) as its cdf.
$$

3. If Y = u(X) is NOT one-to-one, then there are no general
results and we can only rely on the definition and properties of pmf or pdf.


[Theorem: Random Number Generator] Let Y ∼ U(0, 1) and F(x) : (a, b) → [0, 1], where a could be −∞ and b could be ∞, have the properties of the cdf of a

$$
continuous RV, such that F(a) = 0, F(b) = 1 and is strictly
$$

increasing. Then X = F−1(Y ) is a continuous RV with cdf F(x). [Algorithm: Random number generator from a random distribution with strictly increasing cdf F(x)]

1. Generate a random number y from U(0, 1)
2. Take x = F−1(y)
Then x is a random number generated from the continuous RV with cdf F(x).


Histogram for continuous distribution The simplest form of a histogram is constructed as follows

1. divide (or ”bin”) the sample space of the distribution into a
sequence of adjacent, non-overlapping and equally spaced subintervals.

2. treat each subinterval as an event, then count how many
observed numerical outcomes fall into each subinterval and calculate the relative frequency

3. draw a rectangle erected over the bin with height equal to the
relative frequency divided by the width of each subinterval. Remark:

- Note that the area of the histogram is equal to 1, thus histogram gives an approximation of the probability density function of the underlying random variable.

## Section 5.3 Several Random Variables

(Multivariate RVs)


### Motivation

Random Experiment: Any procedure that can be repeated infinitely times and has more than one possible outcomes. Performing a random experiment one time, the outcome may contain a scalar −→ univariate RV: X,f (x), pmf or pdf a pair of two scalars −→ bivariate RV:(X, Y ), f (x, y),pmf or pdf a tuple of several scalars −→ multivariate RV:(X1, X2, · · · , Xn) the corresponding joint pmf or pdf f (x1, x2, · · · , xn)


### Joint pmf or pdf for multivariate RV

- Discrete type: X1, X2, · · · , Xn are all discrete joint pmf f (x1, · · · , xn) : S → (0, 1]
1. f (x1, · · · , xn) > 0, (x1, · · · , xn) ∈ S
2. P x1,··· ,xn∈S f (x1, · · · , xn) = 1

3. P((X1, · · · , Xn) ∈ A) =
P (x1,··· ,xn)∈A f (x1, · · · , xn)

- Continuous type: X1, X2, · · · , Xn are all continuous joint pdf f (x1, · · · , xn) : S → (0, ∞)
1. f (x1, · · · , xn) > 0, (x1, · · · , xn) ∈ S
2. R S f (x1, · · · , xn)dx1 · · · dxn = 1.

3. P((X1, · · · , Xn) ∈ A) =
R A f (x1, · · · , xn)dx1 · · · dxn.


### Derivation of Joint pmf or pdf

A critical problem is how to derive the joint pmf or pdf of multivariate RVs. However, there is no general solution. Only in some special cases, it is easy to derive the joint pmf of pdf of multivariable RVs. Note that the multivariate RVs arise in many different ways. For example, we can perform a random experiment n times and let Xi , i = 1, · · · , n denote the RV for the ith repetition of the random experiment. Then (X1, · · · , Xn) is a multivariate RV. If the n repetitions of the random experiment are independent then the joint pmf or pdf is easy to derive.


### Example 1, page 188

Roll a fair die twice. Let X1 denote the point of the first roll and X2 the point of the second roll. For X1 = x1, its pmf

$$
fX1 (x1) = P(X1 = x1) = 1 6, x1 = 1, 2, 3, 4, 5, 6.
$$

For X2 = x2, its pmf

$$
fX2 (x2) = P(X2 = x2) = 1 6, x2 = 1, 2, 3, 4, 5, 6.
$$


Assume that the two rolls are independent, then X1 and X2 are

$$
independent, and thus for X1 = x1, X2 = x2, the joint pmf of X1 and X2, f (x1, x2) = P(X1 = x1, X2 = x2) = P(X1 = 1)P(X2 = 2) = fX1 (x1) · fX2 (x2)
$$


### n Independent RVs

**Definition:**

The n RVs X1, · · · , Xn are said to be (mutually) independent if f (x1, · · · , xn) = fX1 (x1) · · · · · fXn (xn), where f (x1, · · · , xn) is the joint pmf or pdf of X1, · · · , Xn, and fXi (xi ) is the marginal pmf or pdf of Xi , i = 1, · · · , n. A necessary condition for the independence of the n RVs X1, · · · , Xn is

$$
S = SX1 × · · · × SXn.
$$

Remark: If X1, · · · , Xn are independent, then any pair of them, any triple of them, · · · , any (n − 1) of them are also independent.


### Random Sample of Size n From a Common

Distribution

**Definition:**

Independently and identically distributed (i.i.d.) RVs X1, X2, · · · , Xn, are also called random sample of size n from a common distribution. In this case, f (x1, · · · , xn) = fX (x1) · · · · · fX (xn) where fX (x) is the pmf or pdf of the common random distribution.


### Example 2, page 190

**Question:**

Let X1, X2, X3 be a random sample of size 3 from a distribution with pdf

$$
f (x) = e−x, x ∈ (0, ∞)
$$

Q1: Derive the joint pdf of X1, X2 and X3? Q2: P(0 < X1 < 1, 2 < X2 < 4, 3 < X3 < 7)?


Q1: Derive the joint pdf of X1, X2 and X3?

$$
g(x1, x2, x3) = f (x1)f (x2)f (x3) = e−x1−x2−x3, xi ∈ (0, ∞), i = 1, 2, 3.
$$


Q2: P(0 < X1 < 1, 2 < X2 < 4, 3 < X3 < 7)?

$$
P(0 < X1 < 1, 2 < X2 < 4, 3 < X3 < 7) = P(0 < X1 < 1)P(2 < X2 < 4)P(3 < X3 < 7) = Z 1 0 e−x1 dx1 · Z 4 2 e−x2 dx2 Z 7 3 e−x3 dx3
$$

Calculation would be much more complicated if otherwise.


### Mathematical Expectation

Let X1, X2, · · · , Xn be multivariate RVs and have the joint pmf or pdf given by f (x1, x2, · · · , xn), (x1, · · · , xn) ∈ S. For a function u(X1, X2, · · · , Xn), its mathematical expectation is E[u(X1, X2, · · · , Xn)] = P (x1,··· ,xn)∈S u(x1, · · · , xn) · f (x1, · · · , xn) “discrete RVs” R S u(x1, · · · , xn)f (x1, · · · , xn)dx1, · · · , dxn “continuous RV” Note: Mathematical Expectation is a linear operator.


In the case where X1, · · · , Xn, are independent,

$$
f (x1, · · ·, xn) = fX1 (x1) · · · fXn (xn), and S = SX1 × · · · × SXn.
$$

E[u(X1, X2, · · · , Xn)] = P x1∈SX1 · · · P xn∈SXn u(x1, · · · , xn) · fX1 (x1) · · · fXn (xn) discrete R SX1 · · · R SXn u(x1, · · · , xn) · fX1 (x1) · · · fXn (xn)dx1, · · · , dxn continuous


### Theorem 5.3-1, page 191

[Theorem 5.3-1, page 191] Assume that X1, X2, · · · , Xn are independent RVs and

$$
Y = u1(X1)u2(X2) · · · un(Xn)
$$

If E[ui (Xi )], i = 1, · · · , n exist, then E[Y ] = E[u1(X1)u2(X2) · · · un(Xn)] = E[u1(X1)]E[u2(X2)] · · · E[un(Xn)] Remark: This is an extension of the result that when X and Y are independent, E(XY ) = E(X)E(Y ).


### Proof Theorem 5.3-1, page 191

X1, X2, · · · , Xn are independent =⇒ 1.f (x1, · · · , xn) = fX1 (x1) · · · fXn (xn) 2.S = SX1 × · · · × SXn where f (x1 · · · xn) is the joint pmf, fXi (xi ) is the marginal pmf or pdf of Xi , i = 1, · · · , n.


### Proof of Theorem 5.3-1, page 191

We only consider the discrete case. (The continuous case is left as an exercise) E[u1(X1) · · · un(Xn)] = X (x1,x2,··· ,xn)∈S u1(x1)u2(x2) · · · , un(xn)f (x1, x2, · · · , xn) = X x1∈SX1 X x2∈SX2 · · · X xn∈SXn u1(x1)u2(x2) · · · un(xn)fX1 (x1)fX2 (x2) · · · fXn (xn) = X x1∈SX1 u1(x1)fX1 (x1) X x2∈SX2 u2(x2)fX2 (x2) · · · X xn∈SXn un(xn)fXn (xn) = E[u1(X1)] · E[u2(X2)] · · · · · E[un(Xn)]


### Theorem 5.3-2, page 192

[Theorem 5.3-2, page 192] Assume that X1, X2, · · · , Xn are independent RVs with respective mean µ1, µ2, · · · , µn and variances σ2 1, σ2 2, · · · , σ2 n, respectively. Consider Y = Pn i=1 ai Xi , where a1,a2,· · · ,an are real constants. Then E(Y ) = n X i=1 ai µi and Var(Y ) = n X i=1 a2 i σ2 i .


### Proof of Theorem 5.3-2, page 192

E(Y ) = E n X i=1 ai Xi ! = n X i=1 ai E(Xi ) = n X i=1 ai µi , by that expectation is a linear operator. Var(Y ) = E[(Y − E(Y ))2 ] = E n X i=1 ai Xi − n X i=1 ai µi !2 = E n X i=1 ai (Xi − µi ) !2 ] = E n X i=1 n X j=1 ai aj (Xi − µi )(Xj − µj ) = n X i=1 n X j=1 ai aj E[(Xi − µi )(Xj − µj )] = n X i=1 a2 i σ2 i


When i ̸= j, since Xi and Xj are independent E[(Xi − µi )(Xj − µj )] = 0 When i = j, E[(Xi − µi )(Xi − µi )] = σ2 i


# Lecture 21


### Review of Last Lecture

Key concepts and/or techniques:

1. Multivariate RV, X1, · · · , Xn
2. Independence of X1, · · · , Xn
3. Random sample of size n, i.e., i.i.d.
4. If X1, · · · , Xn are independent, then
E[u1(X1)u2(X2) · · · un(Xn)] = E[u1(X1)]E[u2(X2)] · · · E[un(Xn)]

5. If X1, · · · , Xn are independent, then
E[ n X i=1 ai Xi ] = n X i=1 ai E[Xi ] Var[ n X i=1 ai Xi ] = n X i=1 a2 i Var[Xi ]


- Discrete type: X1, X2, · · · , Xn are all discrete Joint pmf f (x1, · · · , xn) : S → (0, 1]
1. f (x1, · · · , xn) > 0, (x1, · · · , xn) ∈ S
2. P x1,··· ,xn∈S f (x1, · · · , xn) = 1

3. P((X1, · · · , Xn) ∈ A) =
P (x1,··· ,xn)∈A f (x1, · · · , xn)

- Continuous type: X1, X2, · · · , Xn are all continuous Joint pdf f (x1, · · · , xn) : S → (0, ∞)
1. f (x1, · · · , xn) > 0, (x1, · · · , xn) ∈ S
2. R S f (x1, · · · , xn)dx1 · · · dxn = 1.

3. P((X1, · · · , Xn) ∈ A) =
R A f (x1, · · · , xn)dx1 · · · dxn.


[N independent RVs] The n RVs X1, · · · , Xn are said to be (mutually) independent if f (x1, · · · , xn) = fX1 (x1) · · · · · fXn (xn), where f (x1, · · · , xn) is the joint pmf or pdf of X1 · · · Xn, and fXi (xi ) is the marginal pmf or pdf of Xi , i = 1, · · · , n. A necessary condition for the independence of the n RVs X1, · · · , Xn is

$$
S = SX1 × · · · × SXn.
$$

Remark: If X1, · · · , Xn are independent, then any pair of them, any triple of them, · · · , any (n − 1) of them are also independent.


[Theorem 5.3-1, page 191] Assume that X1, X2, · · · , Xn are independent RVs and

$$
Y = u1(X1)u2(X2) · · · un(Xn)
$$

If E[ui (Xi )], i = 1, · · · , n exist. Then E[Y ] = E[u1(X1)u2(X2) · · · un(Xn)] = E[u1(X1)]E[u2(X2)] · · · E[un(Xn)] Remark: This is an extension of the result that when X and Y are independent, E(XY ) = E(X)E(Y ).


[Theorem 5.3-2, page 192] Assume that X1, X2, · · · , Xn are independent RVs with respective mean µ1, µ2, · · · , µn and variances σ2 1, σ2 2, · · · , σ2 n, respectively. Consider Y = Pn i=1 ai Xi , where a1,a2,· · · ,an are real constants. Then E(Y ) = n X i=1 ai µi and Var(Y ) = n X i=1 a2 i σ2 i .


### Example 2, page 193

When X1, X2, · · · , Xn are independent and identically distributed RV with mean µ and variance σ2. Consider

$$
X = \sum_{i=1}^{n} 1 n
$$

Xi .

- X is a function of X1, X2, · · · , Xn and thus a RV.
- X has the following mean and variance:
$$
E(X) = \sum_{i=1}^{n} 1 n µ = µ, Var(X) = \sum_{i=1}^{n} 1 n)2 σ2 = σ2 n
$$


### Statistic

**Definition:**

Any function of the random sample X1, X2, · · · , Xn that do not have any unknown parameters is called a statistic.

**Definition:**

Let X1, X2, · · · , Xn be independent and identically distributed with mean µ. Then the sample mean is defined as

$$
X = 1 n \sum_{i=1}^{n}
$$

Xi , and a statistic and also an estimator of mean µ. In what follows, we will study the properties of the sample mean X.


### Example: Understanding the Sample Mean

$$
Consider the uniform distribution over {1, 2, 3, 4, 5, 6}:
$$

1. In theory, µ = E(X) = 1+2+3+4+5+6
6 = 3.5

2. In practice, the sample mean X can be used to estimate the
mean µ = E(X) by performing the random experiment of drawing random sample of size n for very large n Table: Values of Random Samples and Sample Mean for n = 200 N X1 X2 · · · X199 X200 X 1 3 5 · · · 2 6 3.45 2 1 4 · · · 5 3 3.52 . . . . . . . . . ... . . . . . . . . . 99 6 2 · · · 4 1 3.48 100 4 3 · · · 6 2 3.51


$$
Consider the uniform distribution over {1, 2, 3, 4, 5, 6}:
$$

1. In theory, µ = E(X) = 1+2+3+4+5+6
6 = 3.5

2. In practice, the sample mean X can be used to estimate the
mean µ = E(X) by performing the random experiment of drawing random sample of size n for very large n Table: Values of Random Samples and Sample Mean for n = 2000 N X1 X2 · · · X1999 X2000 X 1 3 5 · · · 2 4 3.512 2 1 6 · · · 3 5 3.498 . . . . . . . . . ... . . . . . . . . . 99 4 2 · · · 6 1 3.505 100 5 3 · · · 4 2 3.501


$$
Consider the uniform distribution over {1, 2, 3, 4, 5, 6}:
$$

1. In theory, µ = E(X) = 1+2+3+4+5+6
6 = 3.5

2. In practice, the sample mean X can be used to estimate the
mean µ = E(X) by performing the random experiment of drawing random sample of size n for very large n


## Section 5.4 Moment generating function technique


### Motivation and Goal

Motivation Mgf, if exists, uniquely determines the distribution of the RV. Therefore, the distribution of a RV can be equivalently found via its mgf. Goal To derive the distribution of functions of multivariate RVs X1, · · · , Xn with mgf technique, where the function takes the form of

$$
Y = \sum_{i=1}^{n} ai Xi
$$


### Example 1, page 195

Example Let X1 and X2 be independent RVs with uniform distribution

$$
on {1, 2, 3, 4}. Let Y = X1 + X2. What is the distribution of Y, i.e., pmf of Y ?
$$


Example Let X1 and X2 be independent RVs with uniform distribution

$$
on {1, 2, 3, 4}. Let Y = X1 + X2. What is the distribution of Y, i.e., pmf of Y ? MY (t) = E(etY) = E[et(X1+X2) ] = E[etX1 etX2 = E(etX1) · E(etX2 = MX1 (t) · MX2 (t) f (x) = 1 4, x = 1, 2, 3, 4 ⇒ MX (t) = E(etX) = 4 X x=1 f (x)etx = 1 4 4 X x=1 etx
$$


MY (t) = MX1 (t) · MX2 (t) = 1 4 4 X x1=1 etx1 ! 1 4 4 X x2=1 etx2 ! = 1 16 e2t + 2 16 e3t + 3 16 e4t + 4 16 e5t + 3 16 e6t + 2 16 e7t + 1 16 e8t = X y∈SY ety g(y) Then the pmf of Y can be derived as follows

$$
SY = {2, 3, · · ·, 8} g(y) = P(Y = y) = the coefficient of eyt, y ∈ SY.
$$


### Theorem 5.4-1, page 196

[Theorem 5.4-1, page 196] If X1, X2, · · · , Xn are independent RVs with respective mgfs MXi

$$
(t), where |t| < hi for hi > 0, i = 1, 2, · · ·, n.
$$

Then the mgf of Y = Pn i=1 ai Xi is MY (t) = n Y i=1 MXi (ai t), where |ai t| < hi , i = 1, · · · , n.


### Proof of Theorem 5.4-1, page 196

MY (t) = E[etY ] = E[et Pn i=1 ai Xi = E[eta1X1 eta2X2 · · · etanXn by Thm5.3-1 page 191 = = = = = = = = = = = = = = = E[ea1tX1 ] · · · E[eantXn MX (t)=E[etX ] = = = = = = = = = = n Y i=1 MXi (ai t) MXi

$$
(t) is defined for |t| < hi, MXi (ai t) is defined for |ai t| < hi.
$$


### Corollary 5.4-1, page 197

[Corollary 5.4-1, page 197] If X1, X2, · · · , Xn is a random sample of size n from a distri-

$$
bution with mgf M(t), where |t| < h, then (a) The mgf of Y =
$$

Pn i=1 Xi , is MY (t) = n Y i=1

$$
M(t) = (M(t))n, |t| < h (b) The mgf of X =
$$

Pn i=1 1 n Xi is MX (t) = n Y i=1 M 1 n t = h M ( t n )in , t n < h


### Example 2, page 197

Let X1, X2, · · · , Xn denote the outcome of n Bernoulli trials each with probability of success p. Let Y = Pn i=1 Xi , then what is the distribution of Y ? Recall that the mgf of Xi , i = 1, 2, · · · , n is

$$
M(t) = 1 − p + pet, −∞ < t < ∞
$$

Then by Corollary 5.4-1, MY (t) = n Y i=1 (1 − p + pet ) = (1 − p + pet )n =⇒ Y ∼ b(n, p)


### Theorem 5.4-2, page 198

[Theorem 5.4-2, page 198] Let X1, X2, · · · , Xn be independent chi-square RVs with r1, r2, · · · , rn degrees of freedom, respectively, i.e., Xi ∼ χ2(ri ), i = 1, · · · , n. Then

$$
Y = X1 + X2 + · · · + Xn is χ2 (r1 + r2 + · · · + rn)
$$


### Proof of Theorem 5.4-2, page 198

Recall from Thm 5.4-1, if X1, · · · , Xn are independent RVs with respective mgfs MXi

$$
(t), |t| < hi, i = 1, · · ·, n. Then Y =
$$

Pn i=1 Xi has the mgf MY (t) = n Y i=1 MXi

$$
(t), |t| < hi, i = 1, · · ·, n.
$$

Then recall that the mgf for chi-square distribution with degree of freedom ri is MXi (t) = (1 − 2t)− ri 2


Then we have MY (t) = n Y i=1 MXi (t) = (1 − 2t)− r1 2 (1 − 2t)− r2 2 · · · (1 − 2t)−rn 2 = (1 − 2t)−1 2 (r1+···+rn) ⇒ Y ∼ χ2 (r1 + · · · + rn)


### Corollary 5.4-2, page 198

[Corollary 5.4-2, page 198] Let Z1, Z2, · · · , Zn have standard normal distributions, N(0, 1). If these random variables are independent, then W = Z2 1 + Z2 2 + · · · + Z2 n ∼ χ2 (n)


### Proof of Corollary 5.4-2, page 198

Recall from Theorem 3.3-1, X ∼ N(µ, σ2 ) with σ2 > 0, ⇒ X − µ σ ∼ N(0, 1) then from Theorem 3.3-2,

$$
Z = X − µ σ ∼ N(0, 1) ⇒ Z2 = (X − µ)2 σ2 ∼ χ2 (1)
$$

For the current case, Z2 i ∼ χ2(1), i = 1, · · · , n. Then by Theorems 5.4-1, 5.4-2, and the independence of Z1, · · · , Zn, W = n X i=1 Z2 i ∼ χ2 (n).


### Corollary 5.4-3, page 198

[Corollary 5.4-3, page 198] If X1, X2, · · · , Xn are independent and have normal distributions N(µi , σ2 i ), i = 1, 2, ..., n, respectively, then W = n X i=1 Xi − µi σi )2 ∼ χ2 (n) Proof: Let Zi = Xi −µi σi , obviously, Zi ∼ N(0, 1) and Z2 i ∼ χ2(1), i = 1, · · · , n. Then by Theorems 5.4.1, 5.4.2, and the independence of X1, · · · , Xn, we complete the proof.


# Lecture 22


### Review of Last Lecture

Key concepts and/or techniques:

1. Sample mean: Let X1, X2, · · · , Xn be independent and
identically distributed with mean µ. Then the sample mean is defined as

$$
X = 1 n \sum_{i=1}^{n}
$$

Xi , and a statistic and also an estimator of mean µ.

2. Mgf technique: Mgf, if exists, uniquely determines the
distribution of the RV. Therefore, the distribution of a RV can be equivalently found via its mgf. Use the mgf technique to derive the distribution of

$$
Y = \sum_{i=1}^{n} ai Xi
$$


[Theorem 5.4-1] If X1, X2, · · · , Xn are independent RVs with respective mgfs MXi

$$
(t) where |t| < hi for positive number hi, i = 1, 2, · · ·, n.
$$

Then the mgf of Y = Pn i=1 ai Xi is MY (t) = n Y i=1 MXi (ai t), where |ai t| < hi , i = 1, · · · , n.


[Theorem 5.4-2] Let X1, X2, · · · , Xn be independent chi-square RVs with r1, r2, · · · , rn degrees of freedom, respectively, i.e., Xi ∼ χ2(ri ), i = 1, · · · , n Then

$$
Y = X1 + X2 + · · · + Xn is χ2 (r1 + r2 + · · · + rn) [Corollary 5.4-3]
$$

If X1, X2, · · · , Xn are independent and have normal distributions N(µi , σ2 i ), i = 1, 2, ..., n, respectively, then the distribution of n X i=1 Xi − µi σi )2 ∼ χ2 (n)


## Section 5.5 Random function associated with normal

distribution


### Theorem 5.5-1, page 200

[Theorem 5.5-1] If X1, X2, · · · , Xn are n independent normal variables with means µ1, µ2, · · · , µn and variances σ2 1, σ2 2, · · · , σ2 n, respectively, then Y = Pn i=1 ai Xi has the normal distribution Y ∼ N n X i=1 ai µi , n X i=1 a2 i σ2 i !


### Proof of Theorem 5.5-1, page 200

By Theorem 5.4-1, we have MY (t) = n Y i=1 MXi (ai t) = n Y i=1 exp(µi ai t + 1 2 σ2 i a2 i t2 = exp ( n X i=1 µi ai ! t + 1 2 n X i=1 a2 i σ2 i ! t2


### Example 1, page 201

Let X1 and X2 be the pounds of butter fat produced by 2 cows, respectively. Assume that X1 ∼ N(693.2, 22820), X2 ∼ N(631.7, 19205) and moreover, X1 and X2 are independent. What’s the probability

$$
P(X1 > X2)?
$$


Let Y = X1 − X2. Then Y ∼ N(693.2 − 631.7, 22820 + 19205) = N(61.5, 42025)

$$
P(X1 > X2) = P(Y > 0) = P Y − 61.5 \sqrt{42025} > 0 − 61.5 \sqrt{42025} = 1 − Φ(−0.3) = 0.6179.
$$


### Corollary 5.5-1, Page 201

[Corollary 5.5-1] If X1, X2, · · · , Xn is a random sample of size n from the normal distribution N(µ, σ2), then the sample mean X has the following distribution X ∼ N(µ, σ2 n ) ⇔ X − µ σ/\sqrt{n} ∼ N(0, 1) Proof: Let ai = 1 n , µi = µ, σ2

$$
i = σ2, i = 1, · · ·, n. Then by
$$

**Theorem 5.5-1, we obtain the result.:**


### Example 2, page 201

Let X1, X2, · · · , Xn be a random sample of size n from N(50, 16),

$$
X = 1 n \sum_{i=1}^{n}
$$

Xi ∼ N(50, 16 n

- To illustrate the effect of n: The larger n, the smaller the variance 16 n .
- pdf of X: The sharper the peak, the more concentrated in a small interval centered at 50.

### Sample Variance

**Definition:**

Let X1, X2, · · · , Xn be independent and identically distributed with mean µ and variance σ2. Then the sample variance is defined as S2 = 1 n − 1 n X i=1 Xi − X )2 , and an estimator of the variance σ2, because E(S2 ) = σ2 .


Note that n X i=1 (Xi − µ)2 = n X i=1 Xi − X + X − µ )2 = n X i=1 Xi − X )2 + 2 n X i=1 (Xi − X)(X − µ) + n X i=1 X − µ )2 where n X i=1 (Xi − X)(X − µ) = (X − µ) n X i=1 (Xi − X) = (X − µ)( n X i=1

$$
Xi − nX) = (X − µ)(nX − nX) = 0
$$

Therefore, S2 = 1 n − 1 " n X i=1 (Xi − µ)2 − n X i=1 X − µ )2 #


Then note that E n X i=1 (Xi − µ)2 ! = n X i=1 E h (Xi − µ)2 i = n · σ2 E n X i=1 X − µ )2 ! = n X i=1 E h X − µ )2 i = n · σ2 n = σ2 Therefore, E(S2 ) = 1 n − 1 nσ2 − σ2 = σ2


### Example: Understanding the Sample Variance

$$
Consider the uniform distribution over {1, 2, 3, 4, 5, 6}:
$$

1. In theory,
$$
σ2 = Var(X) = (1−3.5)2+(2−3.5)2+···+(6−3.5)2 6 = 2.9167
$$

2. In practice, the sample variance S2 can be used to estimate
the variance σ2 = Var(X) by performing the random experiment of drawing random sample of size n for large n Table: Values of Random Samples, Sample Mean and Sample Variance for n = 200 N X1 X2 · · · X199 X200 X S2 1 3 5 · · · 2 6 3.45 2.89 2 1 4 · · · 5 3 3.52 2.76 . . . . . . . . . ... . . . . . . . . . . . . 99 6 2 · · · 4 1 3.48 2.91 100 4 3 · · · 6 2 3.51 2.85


$$
Consider the uniform distribution over {1, 2, 3, 4, 5, 6}:
$$

1. In theory,
$$
σ2 = Var(X) = (1−3.5)2+(2−3.5)2+···+(6−3.5)2 6 = 2.9167
$$

2. In practice, the sample variance S2 can be used to estimate
the variance σ2 = Var(X) by performing the random experiment of drawing random sample of size n for large n Table: Values of Random Samples, Sample Mean and Sample Variance for n = 2000 N X1 X2 · · · X1999 X2000 X S2 1 3 5 · · · 2 4 3.512 2.876 2 1 6 · · · 3 5 3.498 2.891 . . . . . . . . . ... . . . . . . . . . . . . 99 4 2 · · · 6 1 3.505 2.884 100 5 3 · · · 4 2 3.501 2.879


$$
Consider the uniform distribution over {1, 2, 3, 4, 5, 6}:
$$

1. In theory,
$$
σ2 = Var(X) = (1−3.5)2+(2−3.5)2+···+(6−3.5)2 6 = 2.9167
$$

2. In practice, the sample variance S2 can be used to estimate
the variance σ2 = Var(X) by performing the random experiment of drawing random sample of size n for large n


### Theorem 5.5-2, page 202

[Theorem 5.5-2] Let X1, X2, · · · , Xn be random sample of size n from the normal distribution N(µ, σ2) with σ2 > 0. Then the sample mean X = 1 n Pn

$$
i=1 Xi and the sample variance S2 = 1 n−1
$$

Pn i=1(Xi − X)2 are independent, and (n − 1)S2 σ2 = n X i=1 Xi − X σ )2 ∼ χ2 (n − 1) The independence of X and S2 is not proved here but deferred to Section 6.7 on page 294, and we only prove the second part.


### Proof of Theorem 5.5-2, page 202

Following the proof of E(S2) = σ2, we have n − 1 σ2 S2 = n X i=1 Xi − µ σ )2 − n X i=1 X − µ σ )2 Now let W = n X i=1 Xi − µ σ )2 , Z = X − µ σ/\sqrt{n} Then W = (n − 1)S2 σ2 + Z2 Further note that W ∼ χ2(n), Z2 ∼ χ2(1), and moreover, S2 and X are independent by assumption.


Note that W ∼ χ2(n), Z2 ∼ χ2(1), S2 and X are independent E[etw ] = E[et( (n−1)S2 σ2 +Z2) ] = E[et (n−1)S2 σ2 ]E[etZ2 (1 − 2t)−n 2 = E[et (n−1)S2 σ2 ] · (1 − 2t)−1 2 , t < 1 2 ⇒ E[et (n−1)S2 σ2 ] = (1 − 2t)−n−1 2 , t < 1 2 ⇒ (n−1)S2 σ2 ∼ χ2(n − 1)


### A remark

Combining Corollary 5.4-3 and Thm 5.5-2 leads to the observation: If X1, X2, · · · , Xn is a random sample of size n from N(µ, σ2), then n X i=1 Xi − µ σ )2 ∼ χ2 (n), n X i=1 Xi − X σ )2 ∼ χ2 (n − 1) When the mean µ is replaced by the sample mean X, one degree of freedom is lost. This is because there is an additional constraint

$$
X = 1 n \sum_{i=1}^{n}
$$

Xi


### Example 5.5-3, page 204

Let X1, X2, X3, X4 be a random sample of size 4 from the normal distribution N(76.4, 383). 4 X i=1 (Xi − 76.4)2 383 ∼ χ2 (4), 4 X i=1 (Xi − X)2 383 ∼ χ2 (3)


### Student’s t Distribution

[Theorem 5.5-3] Let

$$
T = Z p U/r,
$$

where Z ∼ N(0, 1), U ∼ χ2(r), and Z and U are independent. Then T has a student’s t distribution

$$
f (t) = Γ(r+1 2) √ πrΓ(r 2) 1 (1 + t2 r) r+1 2, t ∈ (−∞, ∞),
$$

where r is called the degrees of freedom, and we simply write T ∼ t(r).


### Sketch of Proof of Theorem 5.5-3, page 204

Since Z and U are independent, their joint pdf g(z, u) is g(z, u) = 1 / \sqrt{2π} e−z2 2 · 1 Γ(r 2)2 r 2 u r 2 −1 e−u 2 , z ∈ R, u ∈ [0, ∞)

1. The cdf of T, F(t) is
$$
F(t) = P(T ≤ t) = P (Z q U r ≤ t) = P Z ≤ r U r t !
$$

2. The pdf of T,
$$
f (t) = F′ (t)
$$


### Student’s t Distribution: Heavy-tailed Distribution

Student’s t distribution is a heavy tailed distribution Standard normal distribution :

$$
f (x) = 1 / \sqrt{2π} 1 e 1 2 x2, x ∈ (−∞, ∞)
$$

Students’ t distribution with r = 1 :

$$
f (x) = 1 π(1 + x2), x ∈ (−∞, ∞)
$$

Therefore, Student’s t distribution is a better choice than the normal distribution when the data contains outliers.


### A Student’s t RV based on Random Samples from

Normal Distribution By using the result of Corollary 5.5-1 and Theorems 5.5-2 and 5.5-3, we can construct an important student’s t random variable. Assume that X1, X2, · · · , Xn is a random sample of size n from a normal distribution N(µ, σ2).


Normal Distribution Let

$$
Z = X − µ σ/ \sqrt{n}, U = (n − 1)S2 σ2
$$

Then Z ∼ N(0, 1) and U ∼ χ2(n − 1). Since Z and U are independent, then

$$
T = Z p U/(n − 1) = X − µ S/\sqrt{n} ∼ t(n − 1)
$$


### A remark

If X1, · · · , Xn is a random sample of size n from a normal distribution N(µ, σ2), then X − µ σ/\sqrt{n} ∼ N(0, 1), X − µ S/\sqrt{n} ∼ t(n − 1)


# Lecture 23


### Review of Last Lecture

Key concepts and/or techniques:

1. Distribution of functions of X1, · · · , Xn, which are
independent and normally distributed

- mgf technique
- first cdf and then pdf

[Theorem 5.5-1] If X1, X2, · · · , Xn are n independent normal variables with means µ1, µ2, · · · , µn and variances σ2 1, σ2 2, · · · , σ2 n , respectively, then Y = Pn i=1 ai Xi has the normal distribution Y ∼ N n X i=1 ai µi , n X i=1 a2 i σ2 i !


[Corollary 5.5-1] If X1, X2, · · · , Xn is a random sample of size n from the normal distribution N(µ, σ2), then the sample mean X has the following distribution X ∼ N(µ, σ2 n ) ⇔ X − µ σ/\sqrt{n} ∼ N(0, 1)

**Definition:**

Let X1, X2, · · · , Xn be independent and identically distributed with mean µ and σ2. Then the sample variance is defined as S2 = 1 n − 1 n X i=1 Xi − X )2 , E(S2 ) = σ2 .


[Theorem 5.5-2] Let X1, X2, · · · , Xn be random sample of size n from the normal distribution N(µ, σ2). Then the sample mean X = 1 n Pn

$$
i=1 Xi and the sample variance S2 = 1 n−1
$$

Pn i=1(Xi −X)2 are independent, and (n − 1)S2 σ2 = n X i=1 Xi − X σ )2 ∼ χ2 (n − 1)


[Student’s t distribution] Let

$$
T = Z p U/r
$$

where Z ∼ N(0, 1), U ∼ χ2(r), and Z and U are independent. Then T has a student’s t distribution, i.e., T ∼ t(r), where r is called the degrees of freedom. Let

$$
Z = X − µ σ/ \sqrt{n}, U = 1 σ2 \sum_{i=1}^{n} (Xi − X)2 = (n − 1)S2 σ2 T = Z p U/(n − 1) = X − µ S/\sqrt{n} ∼ t(n − 1)
$$


Let X1, · · · , Xn be a random sample of size n from a normal distribution N(µ, σ2). Then we have

- n X i=1 Xi − µ σ )2 ∼ χ2 (n), n X i=1 Xi − X σ )2 ∼ χ2 (n − 1) I X − µ σ/\sqrt{n} ∼ N(0, 1), X − µ S/\sqrt{n} ∼ t(n − 1)


## Section 5.6 The Central Limit Theorem


### Motivation

Let X be the sample mean of a random sample X1, X2, · · · , Xn of size n from N(µ, σ2). Then for any n, X − µ σ/\sqrt{n} ∼ N(0, 1) ⇐⇒ X ∼ N(µ, σ2 n ) ⇐⇒ n X i=1 Xi ∼ N(nµ, nσ2 The result can be extended to more general random distributions: as n → ∞, the sequence X−µ σ/\sqrt{n} converges to N(0, 1) in some sense, which concerns the topic of convergence of sequence of random variables!


### Convergence of Sequence of Numbers

**Definition:**

$$
A sequence of numbers {an} is said to converge to a limit a,
$$

if for any ε > 0, there exists N ∈ N such that

$$
|an − a| < ε, for all n > N.
$$

For simplicity, we write lim n→∞ an = a. How to define convergence of sequence of random variables?


### Convergence of Sequence of Random Variables

Key: How to measure the closeness between two random variables?

- probability
- mathematical expectation

### Convergence in Distribution

**Definition:**

$$
A sequence of random variables {Zn} is said to converge
$$

in distribution, or converge weakly, or converge in law to a random variable Z, denoted by Zn d − → Z, if lim n→∞

$$
Fn(z) = F(z),
$$

for every number z ∈ R at which F(z) is continuous, where Fn(z) and F(z) are the cdfs of random variables Zn and Z, respectively.


### Remark

For a given z at which F(z) is continuous, let

$$
an = Fn(z) = P(Zn ≤ z) a = F(z) = P(Z ≤ z)
$$

The convergence in distribution of sequence of random variables lim n→∞

$$
Fn(z) = F(z),
$$

can be interpreted as the convergence of sequence of numbers lim n→∞ an = a, that is, for any ε > 0, there exists N ∈ N such that

$$
|P(Zn ≤ z) − P(Z ≤ z)| < ε, for all n > N.
$$


### Example 1

Let {Zn} be a sequence of random variables such that

$$
Fn(z) = 1 − 1 − 1 n)nz, z > 0 0, z ≤ 0
$$

Then prove that Zn converges in distribution to exponential

$$
distribution with θ = 1, whose cdf F(z) = 0 for z ≤ 0 and F(z) = 1 − e−z for z > 0.
$$


For z ≤ 0, Fn(z) = F(z), for n = 2, · · · . For z > 0, we have lim n→∞

$$
Fn(z) = 1 − lim n→∞ 1 − 1 n)nz = 1 − e−z = F(z)
$$


### Central Limit Theorem (CLT), page 208

**CLT:**

Let X be the sample mean of the random sample of size n, X1,X2 ,· · · ,Xn from a distribution with a finite mean µ and a finite nonzero variance σ2, then as n → ∞, the sequence of random variables X−µ σ/\sqrt{n} d − → N(0, 1). Practical use of CLT: for large n,

- X−µ σ/\sqrt{n} can be approximated by N(0, 1).
- X can be approximated by N(µ, σ2 n ).
- Pn i=1 Xi can be approximated by N(nµ, nσ2).

### Practical use of CLT

Table: Approximate Probabilities for Large n Probability Approximation Approximate Distribution P(a ≤ X−µ σ/\sqrt{n} ≤ b) ≈ p(a ≤ Y ≤ b) Y ∼ N(0, 1) P(a ≤ X ≤ b) ≈ p(a ≤ Y ≤ b) Y ∼ N µ, σ2 n P(a ≤ Pn i=1 Xi ≤ b) ≈ p(a ≤ Y ≤ b) Y ∼ N(nµ, nσ2) Then recall that if Y ∼ N(µ, σ2) P(a ≤ Y ≤ b) = P( a − µ σ ≤ Y − µ σ ≤ b − µ σ = Φ( b − µ σ ) − Φ( a − µ σ where Φ(·) is the cdf of N(0, 1)


### Example 2, page 209

**Question:**

Let X1, · · · , X25 be a random sample of size n = 25 from a distribution with mean 15 and variance 4. Q1: Compute P(14.4 < X < 15.6) approximately?


Q1: By CLT, X approximately have N(µ, σ2 n ) = N(15, 4 25 = 0.42)

$$
P(14.4 < X < 15.6) = P(14.4 − 15 0.4 < X − 15 0.4 < 15.6 − 15 0.4 = Φ(1.5) − Φ(−1.5) = 0.9332 − (1 − 0.9332) = 0.8664
$$


### Example 3, page 210

Let X1, · · · , Xn be a random sample of size n from the uniform distribution U(0, 1). Recall its pdf, mean and variance are as follows:

$$
f (x) = 1, x ∈ [0, 1]. E(X) = µ = 1 2, Var(X) = σ2 = 1 12.
$$


Consider Y = Pn i=1 Xi . Our goal is to check the difference between the pdf of Y and the pdf of its approximation N(nµ, nσ2) from CLT.

- check n = 2, pdf of Y ,
$$
g(y) = y, y ∈ [0, 1] 2 − y, y ∈ [1, 2] pdf of N(2 · 1 2, 2 · 1 12) = N(1, 1 6)
$$

- check n = 4.

We sketch the derivation of the pdf of Y for n = 2. Clearly, the joint pdf of (X1, X2) is

$$
f (x1, x2) = 1, 0 < x1 < 1, 0 < x2 < 1.
$$

1. cdf of Y , G(y) = P(Y ≤ y) = P(X1 + X2 ≤ y)
2. pdf of Y , g(y) = G′(y) at which G(y) is differentiable

1. cdf of Y , G(y) = P(Y ≤ y) = P(X1 + X2 ≤ y)
- y ∈ (0, 1), G(y) = R y 0 R y−x1 0 1dx2dx1 = 1 2 y2
- y ∈ (1, 2), G(y) = R y−1 0 R 1 0 1dx2dx1 + R 1 y−1 R y−x1 0 1dx2dx1 = −1+2y − 1 2 y2
2. pdf of Y , g(y) = G′(y) at which G(y) is differentiable
- y ∈ (0, 1), g(y) = y
- y ∈ (1, 2), g(y) = 2 − y

## Section 5.7 Approximations for Discrete Distributions


### Motivation

By CLT, we will use normal distributions to approximate the discrete distribution of X or Pn i=1 Xi , where X1, · · · , Xn is a random sample of size n from discrete distributions, in the sense that the pdf of the normal distribution is close to the histogram of the discrete distribution of X or Pn i=1 Xi .


### Histogram for Discrete Distribution

Consider a discrete RV Y with pmf f (y) : S → (0, 1] with

$$
S = {0, 1, · · ·, n}.Then the histogram for Y is h(y) = f (k), y ∈ (k − 1 2, k + 1 2), k = 0, 1, · · ·, n
$$

For k = 0, 1, · · · , n, P(Y = k) = f (k) corresponds to the area of the rectangle with a height of P(Y = k) and a base of length 1 centered at k.


### Approximate Discrete Distribution by Continuous

Distribution Key idea: The area below the histogram corresponds to probability, which make the histogram has similar property as the pdf of continuous distribution. Key usage: If it is possible to find a continuous distribution with pdf ”close” to the histogram of the discrete distribution, then we can compute the probability of discrete distribution approximately by using the continuous distribution. However, there is a catch, which is called the half-unit correction!


# Lecture 24


### Review of Last Lecture

Key concepts and/or techniques:

1. Convergence of sequence of RVs
- convergence in distribution
2. CLT: from random samples drawn from a distribution with
finite mean and finite variance σ2 > 0 X − µ σ/\sqrt{n} d − → N(0, 1)

3. Application of CLT:
- X−µ σ/\sqrt{n} can be approximated by N(0, 1).
- X can be approximated by N(µ, σ2 n ).
-  Pn i=1 Xi can be approximated by N(nµ, nσ2 ).
4. Histogram of and Approximation for discrete distribution

Convergence in distribution

$$
A sequence of random variables {Zn} is said to converge
$$

in distribution, or converge weakly, or converge in law to a random variable Z, denoted by Zn d − → Z, if lim n→∞

$$
Fn(z) = F(z),
$$

for every number z ∈ R at which F(z) is continuous, where Fn(z) and F(z) are the cdfs of random variables Zn and Z, respectively. Note: convergence of sequence of numbers.


**CLT:**

Let X be the sample mean of the random sample of size n, X1,X2 ,· · · ,Xn from a distribution with a finite mean µ and a finite nonzero variance σ2, then as n → ∞, the random variable X−µ σ/\sqrt{n} converge in distribution to N(0, 1). Practical use of CLT: for large n,

- X−µ σ/\sqrt{n} can be approximated by N(0, 1).
- X can be approximated by N(µ, σ2 n ).
-  Pn i=1 Xi can be approximated by N(nµ, nσ2).

Table: Approximate Probabilities for Large n Probability Approximation Approximate Distribution P(a ≤ X−µ σ/\sqrt{n} ≤ b) ≈ p(a ≤ Z ≤ b) Z ∼ N(0, 1) P(a ≤ X ≤ b) ≈ p(a ≤ Z ≤ b) Z ∼ N µ, σ2 n P(a ≤ Pn i=1 Xi ≤ b) ≈ p(a ≤ Z ≤ b) Z ∼ N(nµ, nσ2) Then recall that if Z ∼ N(µ, σ2) P(a ≤ Z ≤ b) = P( a − µ σ ≤ Z − µ σ ≤ b − µ σ = Φ( b − µ σ ) − Φ( a − µ σ where Φ(·) is the cdf of N(0, 1)


Histogram of and Approximation for discrete distribution Consider a discrete RV Y with pmf f (y) : S → (0, 1] with

$$
S = {0, 1, · · ·, n}.Then the histogram for Y is h(y) = f (k), y ∈ (k − 1 2, k + 1 2), k = 0, 1, · · ·, n
$$

The area below the histogram corresponds to probability, which make the histogram has similar property as the pdf of continuous distribution. If it is possible to find a continuous distribution with pdf ”close” to the histogram of the discrete distribution, then we can compute the probability of discrete distribution approximately by using the continuous distribution.


### Half-unit correction for continuity

Now, let Y = Pn i=1 Xi , where X1, · · · , Xn are i.i.d. random sample drawn from discrete distribution with mean µ and variance σ2, then

$$
P(Y = k) ≈ P(k − 1 2 ≤ Z ≤ k + 1 2)
$$

discrete RV approximated by continuous RV pmf f (y) by CLT for large n, Y = Pn i=1 Xi can be approximated by Z ∼ N(nµ, nσ2) in the sense that the pdf of Z is close to the histogram of Y hard to calculate easy to calculate


### Binomial distribution

Let X1, · · · , Xn be a random sample of size n from Bernoulli distribution b(1, p), whose mean is p and variance p(1 − p). Then

$$
Y = \sum_{i=1}^{n}
$$

Xi ∼ b(n, p) with mean np and variance np(1 − p). To calculate P(Y = k) by definition, i.e.,

$$
P(Y = k) = n k
$$

pk(1 − p)n−k is complicated.


Now we try to calculate P(Y = k) by CLT, Y /n − p p p(1 − p)/n d − → N(0, 1) For sufficiently large n , Y ∼ b(n, p) can be approximated by Z ∼ N(np, np(1 − p)) and thus probability for b(n, p) can be approximated by that for N(np, np(1 − p)).


$$
P(Y = k) ≈ P(k − 1 2 ≤ Z ≤ k + 1 2) ↑ ↑ f (k) = n!
$$

k!(n−k)! pk(1 − p)n−k Z ∼ N(np, np(1 − p)) for large n P(k − 1 2 ≤ Z ≤ k + 1 2 ) = P k − 1 2 − np p np(1 − p) ≤ Z − np p np(1 − p) ≤ k + 1 2 − np p np(1 − p) ! = Φ k + 1 2 − np p np(1 − p) ! − Φ k − 1 2 − np p np(1 − p) ! , Φ(·) is the cdf for N(0, 1)


### Example 1, page 216

**Question:**

$$
Assume Y ∼ b(10, 0.5). Q: P(3 ≤ Y < 6)?
$$

1. By definition,
$$
P(3 ≤ Y < 6) = 5 X k=3 P(Y = k) = 5 X k=3 f (k) = 0.5683
$$

2. By CLT, Y =
P10 i=1 Xi , X1, · · · , X10 are i.i.d. from b(1, 0.5) Y ∼ b(10, 0.5) can be approximated by Z ∼ N(np, np(1 − p)) = N(5, 2.5)


$$
P(3 ≤ Y < 6) = 5 X k=3 P(Y = k) ≈ 5 X k=3 P(k − 1 2 ≤ Z ≤ k + 1 2 = P(2.5 ≤ Z ≤ 5.5) = P(2.5 − 5 \sqrt{2}.5 ≤ Z − 5 \sqrt{2}.5 ≤ 5.5 − 5 \sqrt{2}.5 = Φ(0.316) − Φ(−1.581)
$$

≈ 0.6240 − 0.0570 = 0.5670.


### Example 2, page 217

Let X1, X2, · · · , X20 be a random sample of size 20 drawn from Poisson distribution with mean and variance λ = 1. Then Q1. what is the distribution of Y = P20

$$
i=1 Xi ?
$$

Q2. find P(16 < Y ≤ 21) approximately? Q1: Recall that the mgf of Poisson distribution with mean λ > 0 is

$$
M(t) = eλ(et −1), t ∈ R
$$

Then by Theorem 5.4-1, the mgf of Y , MY (t) takes the form of MY (t) = 20 Y i=1 e(et −1) = e20(et −1) , implying that Y has a Poisson distribution with mean equal to 20. Therefore, P(16 < Y ≤ 21) = P21 x=17 20x e−20 x! = 0.4226.


Q2: Let X1, X2, · · · , Xn be a random sample of size n from the Poisson distribution with mean and variance λ = 1. Then by CLT, Y /n − 1 1/ \sqrt{n} d − → N(0, 1). Therefore, for large n, Y can be approximated by Z ∼ N(n, n). When n = 20,

$$
P(16 < Y ≤ 21) = 21 X k=17 P(Y = k) ≈ 21 X k=17 P(k − 1 2 ≤ Z ≤ k + 1 2 ≈ P(16.5 ≤ Z ≤ 21.5) = P 16.5 − 20 \sqrt{20} ≤ Z − 20 \sqrt{20} ≤ 21.5 − 20 \sqrt{20}
$$

≈ Φ(0.335) − Φ(−0.783) = 0.4142


## Section 5.8 Chebyshev’s Inequality and Convergence in

Probability


### Motivation

CLT: given a random sample of size n, say X1, · · · , Xn, from a random distribution (the distribution may be unknown) with its mean and variance known, it is possible to compute approximately the probability of events for X or Pn i=1 Xi . Chebyshev’s inequality: given a RV X (whose distribution may be unknown) with its mean and variance known, it is possible to compute approximately the probability of events for X.


### Theorem 5.8-1 [Chebyshev’s inequality]

**Theorem 5.8-1(Chebyshev’s inequality):**

If a RV X has a finite mean µ and finite nonzero variance σ2, then for every k ≥ 1,

$$
P(|X − µ| ≥ kσ) ≤ 1 k2
$$


### Proof of Theorem 5.8-1

Consider the discrete RV case. Let f (x) : S → (0, 1] be the pmf. σ2 = E[(X − µ)2 ] = X x∈S (x − µ)2 f (x) = X x∈A (x − µ)2 f (x) + X x∈A′ (x − µ)2 f (x) where

$$
A = {x||x − µ| ≥ kσ}
$$


Since X x∈A′ (x − µ)2 f (x) ≥ 0 σ2 ≥ X x∈A (x − µ)2 f (x) ≥ k2 σ2 X x∈A

$$
f (x) = k2 σ2 P(X ∈ A)
$$


### Corollary 5.8-1, Page 222

Corollary 5.8-1(Chebyshev’s inequality) If a RV X has a finite mean µ and finite nonzero variance σ2, then for any ε > 0,

$$
P(|X − µ| ≥ ε) ≤ σ2 ε2
$$


### Graphical Interpretation of Cheybshev’s Inequality

This links to the interpretation of σ2: a measure of dispersion of the values that X can take with respect to its mean µ.


### Example 1, page 222

Let X be a RV with mean µ = 25 and variance σ2 = 16. Question: Find a lower bound for P(17 < X < 33) and an upper

$$
bound for P(|X − 25| ≥ 12).
$$

Lower bound for:

$$
P(17 < X < 33) = 1 − P(|X − µ| ≥ 2σ) ≥ 1 − 1 4
$$

Upper bound for:

$$
P(|X − 25| ≥ 12) = P(|X − µ| ≥ 3σ) ≤ 1 9
$$

Note: X is arbitrary!


### Convergence in Probability

**Definition:**

$$
A sequence of RVs {Zn} is said to converge in probability to
$$

a RV Z, often denoted by, Zn p − → Z, if for any ε > 0, lim n→∞

$$
P(|Zn − Z| ≥ ε) = 0.
$$


### Example 1

Assume that Zn has an exponential distribution with θ = 1/n, n = 1, 2, · · · . Then show that Zn p − → 0, i.e., the sequence of RVs

$$
{Zn} converges in probability to Z = 0.
$$

First, recall that the pdf of an exponential distribution with θ is

$$
f (x) = 1 θ e− x θ, x ≥ 0.
$$

Then for any ϵ > 0, lim n→∞

$$
P |Zn − 0| ≥ ϵ = lim n→∞ P Zn ≥ ϵ = lim n→∞ e−nϵ = 0,
$$

where the first equation is true because Zn ≥ 0, and the second equation is obtained by using the fact that Zn has an exponential distribution with θ = 1/n.


# Lecture 25


### Review of Last Lecture

Key concepts and/or techniques:

1. Half-unit correction for continuity
$$
P(Y = k) ≈ P(k − 1 2 < Y < k + 1 2
$$

2. Chebyshev’s inequality: If the RV X has a finite mean µ and
finite nonzero variance σ2, then for every k ≥ 1,

$$
P(|X − µ| ≥ kσ) ≤ 1 k2
$$

3. Convergence of sequence of random variables is defined
through convergence of sequence of numbers, i.e., limn→∞ an = a

- convergence in distribution (Zn d − → Z): an = P(Zn ≤ z) and a = P(Z ≤ z), where P(Z ≤ z) is continuous
- convergence in probability (Zn p −
$$
→ Z): an = P(|Zn − Z| ≥ ε) and a = 0, for any ε > 0
$$


Half-unit correction for continuity Now, if Y = Pn i=1 Xi , where X1, · · · , Xn are i.i.d. random sample drawn from discrete distributions with mean µ and variance σ2.

$$
P(Y = k) ≈ P(k − 1 2 < Y < k + 1 2)
$$

discrete RV approximate by continuous RV pmf f (y) by CLT for large n, Y can be approximated by N(nµ, nσ2) in the sense that the pdf of the normal distribution is close to the histogram of Y hard to calculate easy to calculate


[Chebyshev’s inequality] If the RV X has a finite mean µ and finite nonzero variance σ2, then for every k ≥ 1,

$$
P(|X − µ| ≥ kσ) ≤ 1 k2
$$

If ε = kσ, then

$$
P(|X − µ| ≥ ε) ≤ σ2 ε2
$$


**Definition:**

$$
A sequence of RVs {Zn} is said to converge in probability to
$$

a RV Z, often denoted by, Zn p − → Z, if for any ε > 0, lim n→∞

$$
P(|Zn − Z| ≥ ε) = 0.
$$


### Theorem [Law of Large Number]

Theorem (Law of Large Numbers) Let X1, X2, · · · , Xn be a random sample of size n drawn from a distribution with finite mean µ and finite nonzero variance, and let X be the sample mean. Then X p − → µ, i.e., for any ε > 0, lim n→∞ P X − µ ≥ ε = 0


### Proof of Law of Large Number

Note that

$$
E(X) = µ, Var(X) = 1 n σ2
$$

By the Chebyshev’s inequality, i.e., Corollary 5.8-1, for every ε > 0.

$$
P(|X − µ| ≥ ε) ≤ 1 ε2 σ2 n
$$


Taking limits on both sides yield 0 ≤ lim n→∞

$$
P(|X − µ| ≥ ε) ≤ lim n→∞ σ2 ε2n = 0 ⇒ lim n→∞ P(|X − µ| ≥ ε) = 0 or equivalently lim n→∞ P(|X − µ| < ε) = 1
$$


## Section 5.9 Limiting Moment Generating Functions


### Motivation

Binomial distribution b(n, p) can be approximated by the Poisson distribution with λ = np when n is large and p is fairly small:

- the approximation is good if n ≥ 20 and p ≤ 0.05
- the approximation is very good if n ≥ 100 and p ≤ 0.01
- the approximation becomes better with larger n and smaller p Recall the pmf of b(n, p) is
$$
f (x) = n x px (1 − p)n−x, x = 0, 1, · · ·, n
$$

and the pmf of Possion(λ) is

$$
f (x) = λx e−λ x!, x = 0, 1, · · ·
$$


### Example 1, page 227

**Question:**

Let Y ∼ b(50, 1/25). Q: P(Y ≤ 1)?

1. By definition,
$$
P(Y ≤ 1) = P(Y = 0) + P(Y = 1) = 24 25)50 + 50 1 25) (24 25)49 = 0.4
$$

2. By approximation with Poisson distribution λ = np = 2
P(Y ≤ 1) ≈ 20e−2 0! + 21e−2 1! = 3e−2 = 0.406


### Why? and an Interesting Observation

First, recall the mgf of b(n, p) is M(t) = (1 − p + pet)n. Then, we will consider the limit of M(t) = (1 − p + pet)n as n → ∞ such that np = λ is a constant.

$$
M(t) = (1 − λ n + λ n et)n = [1 + λ(et − 1) n ]n
$$

Since limn→∞(1 + b n )n = eb lim n→∞

$$
M(t) = eλ(et −1)
$$

→ mgf for Poisson distribution


### Theorem 5.9-1, page 226

Limiting mgf technique Let {Mn(t)}∞ n=1 be a sequence of mgfs for t in an open in-

$$
terval around t = 0. If limn→∞ Mn(t) = M(t), for t in the
$$

open interval around t = 0. Then the sequence of RVs Zn d − → Z, where Mn(t) and M(t) are mgfs of Zn and Z, respectively. lim n→∞

$$
Mn(t) = M(t) l l
$$

Zn d − → Z


### Convergence of b(n, p)

b(n, p) converges in distribution to

- a Poisson distribution according to the limiting mgf technique
- a standard normal distribution in some sense according to CLT How to understand? Convergence of b(n, p)
1. as n → ∞ with λ = np being a constant, and let
Zn ∼ b(n, p) and Z ∼ Poisson(λ), then Zn d − → Z.

2. as n → ∞ with p being a constant, and let
Zn ∼ b(n, p) and Z ∼ N(0, 1), then Zn/n − p p p(1 − p)/n d − → Z


### Proof of CLT

**CLT:**

Let X be the sample mean of the random sample of size n, X1,X2 ,· · · ,Xn from a distribution with a finite mean µ and a finite nonzero variance σ2, then X − µ σ/\sqrt{n} d − → N(0, 1). The idea of the proof:

1. Let
Wn = X − µ σ/\sqrt{n} , and then show the mgf of Wn, say Mn(t), converges to the mgf of N(0, 1) for t in an open interval around t = 0

2. By Theorem 5.9-1, Wn
d − → N(0, 1)


### Proof of CLT, page 208

E[etWn ] = E exp " t 1 n Pn i=1 (Xi − µ) σ/\sqrt{n} #) = E exp t \sqrt{n} Pn i=1 (Xi − µ) σ ]) = E exp t \sqrt{n} X1 − µ σ · · · exp t \sqrt{n} Xn − µ σ )) = E exp t \sqrt{n} X1 − µ σ )) · · · E exp t \sqrt{n} Xn − µ σ )) [independence]


Let

$$
Zi =
$$

Xi − µ σ , i = 1, · · · , n Then Z1, · · · , Zn are i.i.d.. Let

$$
M(t) = E {exp (tZi)}, |t| < h
$$

be the common mgf for Zi , i = 1, · · · , n. Then E[etWn ] = M t \sqrt{n} )]n , t \sqrt{n} < h.


Now consider M(t). Actually, Z1, . . . , Zn are i.i.d. with mean 0 and variance 1. Then

$$
M(0) = 1, M′ (0) = 0, M00 (0) = 1.
$$

By using Taylor’s expansion, there exists |t1| ≤ |t| such that

$$
M(t) = M(0) + M′ (0)t + 1 2 M00 (t1)t2 = 1 + 1 2 M00 (t1)t2 = 1 + 1 2 t2 + 1 2 t2 [M00 (t1) − 1].
$$


Then E(etWn ) = M( t \sqrt{n} ]n = 1 + 1 2 t2 n + 1 2 t2 n [M00 (t1) − 1] ]n , t \sqrt{n}

$$
< h, |t1| ≤ |t| \sqrt{n}.
$$

Since M00(t) is continuous at t = 0 and as n → ∞, t1 → 0, lim n→∞ M00

$$
(t1) − 1 = 1 − 1 = 0.
$$

Note that lim n→∞ 1 + b n )n = eb


we have lim n→∞ E(etWn ) = lim n→∞ 1 + 1 2 t2 n + 1 2 t2 n [M00 (t1) − 1] ]n = e t2 2 → mgf of N(0, 1) By Theorem 5.9-7, Wn = X − µ σ/\sqrt{n} d − → N(0, 1)


# Lecture 26: Full-Time Review


### Key Questions

1. Why to study the bivariate RV?
2. What are used to describe the bivariate RV?
- full description: pmf or pdf
- partial description: mathematical expectations
3. How to derive the pmf or pdf?
- joint ones
- marginal ones
- conditional ones
4. How to calculate the mathematical expectations?
- by definition
- by using the marginal and conditional distributions and their mathematical expectations
5. What typical bivariate random distributions have we learned?
- discrete: trinomial distribution
- continuous: normal distribution

### Why to Study Bivariate RV?

- the outcome of a random experiment is a pair of two scalars.
- to study two random phenomena jointly whose outcome is a scalar, or equivalently, to study two univariate RVs jointly

### Full Description: Joint pmf and pdf

Given a pair of discrete or continuous RVs (X,Y) taking values in S, we define accordingly a pmf or pdf:

1. pmf for discrete RV: f (x, y) : S → (0, 1]
(1) f (x, y) > 0, (x, y) ∈ S (2) P (x,y)∈S f (x) = 1 (3) P((X, Y ) ∈ A) = P (x,y)∈A f (x, y), A ⊆ S

2. pdf for continuous RV: f (x, y) : S → (0, ∞)
(1) f (x, y) > 0, (x, y) ∈ S (2) RR S f (x, y)dxdy = 1 (3) P((X, Y ) ∈ A) = RR A f (x, y)dxdy, A ⊆ S


### Partial Description: Mathematical Expectation

E[u(X, Y )] = (P (x,y)∈S u(x, y)f (x, y), discrete RV RR S u(x, y)f (x, y)dxdy, continuous RV

- Covariance and Correlation Coefficient Cov(X, Y ) = E[(X − E[X])(Y − E[Y ])] ρ(X, Y ) = Cov(X, Y ) p Var(x) p Var(Y )
$$
, |ρ| ≤ 1
$$


### Covariance and Correlation Coefficient

1. Cov(X, Y ) > 0, (X − E[X]) and (Y − E[Y ]) tend to have the
$$
same sign; ρ = 1 ⇒ X − E[X] = c(Y − E[Y ]) with c > 0
$$

2. Cov(X, Y ) < 0, (X − E[X]) and (Y − E[Y ]) tend to have the
$$
opposite sign; ρ = −1 ⇒ X − E[X] = c(Y − E[Y ]) with c < 0
$$


### How to Derive Joint Distributions

1. by definition: go back to the original sample space, calculate
the probability, and then derive the joint pmf or pdf

2. independent RV: the joint pmf or pdf is the product of the
marginal ones


### Independent RVs

X and Y are said to be independent if f (x, y) = fX (x)fY (y) The implication of independent RVs: for any A ⊂ SX and B ⊂ SY , the two events X ∈ A and Y ∈ B are independent. A necessary condition for X and Y to be independent

$$
S = SX × SY
$$

Independence ⇒ Uncorrelation

1. The converse is not true in general.
2. The converse is however true for multivariate normal
(Gaussian) distribution.


### How to Derive Marginal Distributions

Given two discrete or continuous RVs (X,Y) taking values in S and their joint pmf or joint pdf f (x, y), define accordingly the marginal pmf or marginal pdf to assign the probability for RV X:

$$
SX = {all possible values of X}, SY (x) = y|(x, y) ∈ S, for x ∈ SX SY = {all possible values of Y }, SX (y) = x|(x, y) ∈ S, for y ∈ SY
$$

1. marginal pmf for discrete RV: fX (x) : SX → (0, 1]
fX (x) = X y∈SY (x) f (x, y)

2. marginal pdf for continuous RV: fX (x) : SX → (0, ∞)
fX (x) = Z SY (x) f (x, y)dy


### How to Derive Conditional Distributions

Conditional pmf and pdf Given two discrete or continuous RVs (X,Y) taking values in S and their joint pmf or joint pdf f (x, y), and marginal pmf or marginal pdf fX (x), define accordingly the conditional pmf or conditional pdf to assign the probability of events for RV Y given that X = x:

$$
h(y|x) = f (x, y) fX (x), fX (x) > 0, y ∈ SY (x)
$$

In particular, for A ⊆ SY (x),

$$
P(Y ∈A|X = x) = X y∈A h(y|x), or Z y∈A h(y|x)dy
$$

Conditional mathematical expectation

$$
E[u(Y)|X = x] = (P
$$

y∈SY (x) u(y)h(y|x), discrete RV R SY (x) u(y)h(y|x)dy, continuous RV


### How to Calculate Mathematical Expectations?

- by definition
- by using the marginal and conditional distributions and their mathematical expectations Recall that Cov(X, Y ) = E(XY ) − E(X)E(Y ) Suppose that E(X) and E(Y ) can be computed. Then, we can calculate E(XY ) through the conditional the marginal distribution. E(XY ) = (P x∈SX
$$
xE(Y |X = x)fX (x), discrete RV R SX xE(Y |X = x)fX (x)dx, continuous RV = E(XE(Y |X)) = E(YE(X|Y))
$$


### Typical Bivariate Distribution: Trinomial Distribution

Description: The random experiment has three mutually exclusive and exhaustive outcomes:

- “perfect”,
- “second”
- “defective” We repeat the experiment n independent times, and moreover, the probabilities
- pX : the probability of “perfect”,
- pY : the probability of “second”
- pZ : the probability of “defective” remain the same for each repetition. Such n repetitions can be called a trinomial experiment. For the trinomial experiment, we are interested in the number of perfects, the number of seconds and the number of defectives.

If (X, Y ) ∼ Trinomial(n, pX , pY ), then

1. Joint pmf:
f (x, y) = n! x!y!(n − x − y)! px X py Y (1 − pX − pY )n−x−y , (x, y) ∈ S,

$$
S = {(x, y)|x + y ≤ n, x = 0, 1, · · ·, n, y = 0, 1, · · ·, n}
$$

2. Marginal distribution is binomial: X ∼ b(n, pX ) and
Y ∼ b(n, pY )

3. Conditional distribution is binomial:
$$
Y |X = x ∼ b(n − x, pY 1 − pX), X|Y = y ∼ b(n − y, pX 1 − pY
$$

4. Covariance and correlation coefficient:
Cov(X, Y ) = −npX pY


### Typical Bivariate Distribution: Normal Distribution

**Definition:**

Let X and Y be 2 continuous RVs and have the joint pdf f (x, y) = 1 2πσX σY p 1 − ρ2 exp[− 1 2 q(x, y)], x ∈ R, y ∈ R where |ρ| < 1 and q(x, y) = 1 1 − ρ2 " x − µX σX !2 − 2ρ x − µX σX ! y − µY σY ! + y − µY σY !2# ≥ 0 Then X and Y are said to be bivariate normally distributed. Key components: Scaled exponential function with a quadratic and negative function as its exponent.


1. Marginal distribution is normal
X ∼ N(µX , σ2 X ) and Y ∼ N(µY , σ2 Y )

2. Conditional distribution is normal
given X = x, Y is normally distribution with

$$
E[Y |X = x] = µY + ρσY x − µX σX, Var(Y |X = x) = (1 − ρ2)σ2 Y.
$$

3. Uncorrelation is equivalent to independence

### Key Questions

1. Why to study the multivariate RV?
2. What are used to describe the multivariate RV?
- full description: pmf or pdf
- partial description: mathematical expectations
3. How to derive the pmf or pdf?
- joint ones
- marginal ones
- conditional ones
4. How to calculate the mathematical expectations?
- by definition
- by using the marginal and conditional distributions and their mathematical expectations
5. How to derive the distribution of the functions of n
independent RVs?

- by definition or by mgf technique
- for finite n ∈ N and for n → ∞

### Why to Study Multivariate RV?

- the outcome of a random experiment is a tuple of several scalars.
- to study several random phenomena jointly whose outcome is a scalar, or equivalently, to study several univariate RVs jointly

### Full and Partial Description

Full Description: Joint pmf and pdf

1. pmf for discrete RV: f (x1, · · · , xn) : S → (0, 1]
(1) f (x1, · · · , xn) > 0, (x1, · · · , xn) ∈ S (2) P (x1,··· ,xn)∈S f (x1, · · · , xn) = 1 (3) P((X1, · · · , Xn) ∈ A) = P (x1,··· ,xn)∈A f (x1, · · · , xn), A ⊂ S

2. pdf for continuous RV: f (x1, · · · , xn) : S → (0, ∞)
(1) f (x1, · · · , xn) > 0, (x1, · · · , xn) ∈ S (2) R S f (x1, · · · , xn)dx1, · · · , dxn = 1 (3) P((X1, · · · , Xn) ∈ A) = R A f (x1, · · · , xn)dx1, · · · , dxn, A ⊂ S Partial Description: Mathematical expectation of a function u(X1, X2, · · · , Xn) E[u(X1, X2, · · · , Xn)] = P (x1,··· ,xn)∈S u(x1, · · · , xn) · f (x1, · · · , xn) “discrete RVs” R S u(x1, · · · , xn)f (x1, · · · , xn)dx1, · · · , dxn “continuous RV” Note: Mathematical Expectation is a linear operator.


### How to Derive Joint Distributions

1. by definition: go back to the original sample space, calculate
the probability, and then derive the joint pmf or pdf, which is in general very complicated

2. independent RV: the joint pmf or pdf is the product of the
marginal ones and it is thus in general assumed that the multivariate RVs X1, · · · , Xn are independent As a result of the independence of X1, · · · , Xn, it is easier to derive

- marginal and conditional distributions, which are same
- mathematical expectation, which involves single summation or integral

### Independent RVs

RVs X1, X2, · · · , Xn are said to be independent if f (x1, x2, · · · , xn) = fX1 (x1)fX2 (x2) · · · fXn (xn) A necessary condition for X1, X2, · · · , Xn to be independent

$$
S = SX1 × · · · SXn
$$

Random sample of size n from a common distribution: n independent and identically distributed, i.i.d., RVs X1, X2, · · · , Xn.


### Functions of One RV

- by definition
$$
Assume Y = u(X) have an inverse function X = v(Y) and for
$$

continuous case, further assume Y = u(X) is strictly increasing or decreasing and v′(y) exists. Then the pmf or pdf of Y is

$$
g(y) =
$$

f (v(y)), y ∈ u(S) discrete RV

$$
f (v(y))|v′(y)|, y ∈ u(S) continuous RV
$$

For continuous RV:

1. cdf of Y : G(y) = P(Y ≤ y), y ∈ u(S)
2. pdf of Y : g(y) = G′(y), y ∈ u(S)
Note: You need to check whether the assumptions hold before you apply the above formulas!


### Functions of n ∈ N Independent RVs

- by definition
- by mgf technique
**Theorem 5.3-1:**

Assume X1, X2, · · · , Xn are independent and Y = u1(X1) u2(X2) · · · un(Xn). If E[ui (Xi )], i = 1, 2, · · · , n, exist, then

$$
E(Y) = E[u1(X1) · · · un(Xn)] = E[u1(X1)] · · · E[un(Xn)]
$$


**Theorem 5.3-2:**

If X1, X2, · · · , Xn are independent RVs with respective means µ1, µ2, · · · µn and variances σ2 1, σ2 2, · · · , σ2 n, then the mean and the variance of

$$
Y = \sum_{i=1}^{n} ai Xi,
$$

where a1, a2, · · · , an are constants, are, respectively, E(Y ) = n X i=1 ai µi and Var(Y ) = n X i=1 a2 i σ2 i .


### Sample Mean and Sample Variance

Let X1, X2, · · · , Xn be independent and identically distributed with mean µ and variance σ2. Then

- the sample mean is defined as
$$
X = 1 n \sum_{i=1}^{n}
$$

Xi , and an estimator of mean µ, because E(X) = µ.

- the sample variance is defined as S2 = 1 n − 1 n X i=1 Xi − X )2 , and an estimator of the variance σ2, because E(S2) = σ2.

### Functions of n ∈ N Independent RVs: Moment Generating

Function Technique Mgf, if exists, uniquely determines the distribution of the RV. So distribution of a RV can be found through its mgf, e.g., normal or Gaussian N(µ, σ2): M(t) = exp(µt + 1 2σ2t2)

**Theorem 5.4-1:**

If X1, X2, · · · , Xn are independent RVs with respective moment generating functions MXi (t), i = 1, 2, 3, · · · , n, where

$$
−hi < t < hi, i = 1, 2, · · ·, n, for positive numbers
$$

hi , i = 1, 2, · · · , n, then the moment-generating function of

$$
Y =
$$

Pn i=1 ai Xi is MY (t) = n Y i=1 MXi

$$
(ai t), where−hi < ai t < hi, i = 1, 2, · · ·, n.
$$


### Functions of n ∈ N Independent χ2

RVs

**Theorem 5.4-2:**

Let X1, X2, · · · , Xn be independent chi-square RVs with r1, r2, · · · , rn degrees of freedom, respectively. Then Y = X1 + X2 + · · · + Xn is χ2(r1 + r2 + · · · + rn). Corollary 5.4-2 Let Z1, Z2, · · · , Zn have standard normal distributions, N(0, 1). If these RVs are independent, then W = Z2 1 + Z2 2 + · · · + Z2 n has a distribution that is χ2(n).


### Functions of n ∈ N Independent Normal RVs(1/2)

**Theorem 5.5-1:**

If X1, X2, · · · , Xn are n independent normal variables with means µ1, µ2, · · · , µn and variances σ2 1, σ2 2, · · · , σ2 n , respectively, then

$$
Y = \sum_{i=1}^{n} ai Xi
$$

has the normal distribution Y ∼ N n X i=1 ai µi , n X i=1 a2 i σ2 i !


**Theorem 5.5-2:**

Let X1, X2, · · · , Xn be a random sample of size n from the normal distribution N(µ, σ2). Then the sample mean X = 1 n Pn

$$
i=1 Xi and the sample variance S2 = 1 n−1
$$

Pn i=1(Xi −X)2 are independent, and (n − 1)S2 σ2 = n X i=1 Xi − X σ )2 ∼ χ2 (n − 1) n X i=1 Xi − X σ )2 ∼ χ2 (n − 1) n X i=1 Xi − µ σ )2 ∼ χ2 (n)


### Functions of n ∈ N Independent Normal RVs(2/2)

**Theorem 5.5-3 (Student’s t distribution):**

Let

$$
T = Z p U/r
$$

where Z ∼ N(0, 1), U ∼ χ2(r), and Z and U are independent. Then T has a student’s t distribution

$$
f (t) = Γ(r+1 2) √ πrΓ(r 2) 1 (1 + t2 r) r+1 2, −∞ < t < ∞
$$

Student’s t distribution is a heavy tailed distribution in contrast with the normal distribution.


$$
T = X−µ σ/ \sqrt{n} q (n−1)S2 σ2 /(n − 1) = X − µ S/\sqrt{n} ∼ t(n − 1) X − µ σ/ \sqrt{n} ∼ N(0, 1)
$$


### Functions of n → ∞ Independent RVs

How to measure the closeness between two RVs? Probability or mathematical expectation

$$
Convergence of sequence of RVs {Zn} is defined through
$$

convergence of sequence of numbers, i.e., lim n→∞ an = a

- convergence in distribution (Zn d − → Z): an = P(Zn ≤ z) and a = P(Z ≤ z), for z ∈ R at which P(Z ≤ z) is continuous
- convergence in probability (Zn p −
$$
→ Z): an = P(|Zn − Z| ≥ ε) and a = 0, for any ε > 0
$$


### Central Limit Theorem (CLT)

**CLT:**

Let X be the sample mean of the random sample of size n, X1,X2 ,· · · ,Xn from a distribution with a finite mean µ and a finite nonzero variance σ2, then as n → ∞, the sequence of RVs X−µ σ/\sqrt{n} d − → N(0, 1). Practical use of CLT: for large n,

- X−µ σ/\sqrt{n} can be approximated by N(0, 1).
- X can be approximated by N(µ, σ2 n ).
-  Pn i=1 Xi can be approximated by N(nµ, nσ2).

### Practical use of CLT

Table: Approximate Probabilities for Large n Probability Approximation Approximate Distribution P(a ≤ X−µ σ/\sqrt{n} ≤ b) ≈ p(a ≤ Z ≤ b) Z ∼ N(0, 1) P(a ≤ X ≤ b) ≈ p(a ≤ Z ≤ b) Z ∼ N µ, σ2 n P(a ≤ Pn i=1 Xi ≤ b) ≈ p(a ≤ Z ≤ b) Z ∼ N(nµ, nσ2) Then recall that if Z ∼ N(µ, σ2) P(a ≤ Z ≤ b) = P( a − µ σ ≤ Z − µ σ ≤ b − µ σ = Φ( b − µ σ ) − Φ( a − µ σ where Φ(·) is the cdf of N(0, 1)


### Approximation for discrete distribution

To find a continuous distribution whose pdf is “close” to the histogram of the discrete distribution. Let Y = Pn i=1 Xi , where X1, · · · , Xn are i.i.d. random sample drawn from discrete distribution with mean µ and variance σ2, then

$$
P(Y = k) ≈ P(k − 1 2 ≤ Z ≤ k + 1 2)
$$

discrete RV approximated by continuous RV pmf f (y) by CLT for large n, Y = Pn i=1 Xi can be approximated by Z ∼ N(nµ, nσ2) in the sense that the pdf of Z is close to the histogram of Y hard to calculate easy to calculate


### Chebyshev’s inequality

Chebyshev’s Inequality If the RV X has a finite mean µ and finite nonzero variance σ2, then for every k ≥ 1,

$$
P(|X − µ| ≥ kσ) ≤ 1 k2
$$

Or equivalently, if ϵ = kσ, then

$$
P(|X − µ| ≥ ϵ) ≤ σ2 ϵ2
$$


Graphical interpretation: This links to the interpretation of σ2: a measure of dispersion of the values that X can take with respect to its mean µ.


### Law of Large Numbers (LLN)

Law of Large Numbers Let X1, X2, · · · , Xn be a random sample of size n drawn from a distribution with finite mean µ and finite nonzero variance, and let X be the sample mean. Then X p − → µ, i.e., for any ε > 0, lim n→∞ P X − µ ≥ ε = 0


### Limiting mgf technique

Limiting mgf technique Let {Mn(t)}∞ n=1 be a sequence of mgfs for t in an open in-

$$
terval around t = 0. If limn→∞ Mn(t) = M(t), for t in the
$$

open interval around t = 0. Then the sequence of RVs Zn d − → Z, where Mn(t) and M(t) are mgfs of Zn and Z, respectively. Convergence of b(n, p)

1. as n → ∞ with λ = np being a constant, and let
Zn ∼ b(n, p) and Z ∼ Poisson(λ), then Zn d − → Z.

2. as n → ∞ with p being a constant, and let
Zn ∼ b(n, p) and Z ∼ N(0, 1), then Zn/n − p p p(1 − p)/n d − → Z


### Backbone of Probability Theory

1. Set theory
2. Probability Axioms
3. Conditional Probability and Independent Events
4. RV
4.1 Univariate RV: pmf or pdf, cdf, mathematical expectations (mean, variance, mgf), typical distributions including the normal distribution 4.2 Bivariate RV: joint pmf or pdf, marginals, and conditionals, mathematical expectations (covariance, correlation coefficient), typical distributions including the normal distribution 4.3 Multivariate RV (n independent RVs): Theorem 5.3-1, functions of n ∈ N independent RVs, convergence of sequence of RVs, functions of n → ∞ independent RVs, CLT, LLN


### Final Exam

- The exam will cover Chapters 1-5, excluding Sections 3.4, 5.2
- The final exam contains 10 regular questions, which are in the similar format of the ones in the assignments. Among the 10 questions, 5 of them are taken from the assignments.
- You are allowed to bring ONE sheet of A4 paper, on which you can write/draw anything you want, but all notes on the paper must be hand-written by yourself (you can print out on a blank A4 paper your own notes hand-written on ipad or the similar, but it is NOT allowed to print out other‘s notes).
- The questions are designed to test your understanding and critical thinking of the key concepts/techniques/results in the probability theory, but NOT your capabilities to calculate complicate derivatives, integrals, and etc.
- Tables of probabilities for distributions will be provided, and calculators are allowed in the exam.
- You can bring a non-electronic dictionary, but no mathematical formula, notations, etc should be found in your dictionary.
