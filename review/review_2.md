# Lecture 14


## Chapter 4. Bivariate Distribution


## Section 4.1 Bivariate Distribution of Discrete Type


### Motivation

Very often, we are interested to study two random experiments jointly, each of whose outcome is a scalar, or a random experiment whose outcome is a pair of two scalars.

1. observe college students to obtain information such as height
x and weight y.

2. observe high school students to obtain information such as
rank x and score of college entrance examination y.

- a random experiment whose outcome is a scalar, $\to$ univariate RV
- two random experiments jointly each of whose outcome is a scalar, or a random experiment whose outcome is a pair of two scalars, $\to$ bivariate RV

### Bivariate RV

**Definition:**

Let $(X,Y)$ be a pair of RVs with their range denoted by $S\subseteq R^2$. Then $(X,Y)$ or X and Y is said to be a bivariate RV. If S is finite or countably infinite, then $(X,Y)$ or X and Y is said to be a discrete bivariate RV. Moreover, let $S_X\subseteq R$ and $S_Y\subseteq R$ denote the range of X and Y, respectively.

$$
S=\{\text{all possible values of }(X,Y)\}
$$

$$
S_X=\{\text{all possible values of }X\}=\{x\mid (x,y)\in S\}
$$

$$
S_Y=\{\text{all possible values of }Y\}=\{y\mid (x,y)\in S\}
$$

Then, it holds that

$$
S\subseteq S_X\times S_Y=\{(x,y)\mid x\in S_X,\ y\in S_Y\}
$$


### Example 1, Page 134

Roll a pair of 4-sided fair dice. Then the original sample space

$$
S=\{
(1,1),(1,2),(1,3),(1,4),
(2,1),(2,2),(2,3),(2,4),
(3,1),(3,2),(3,3),(3,4),
(4,1),(4,2),(4,3),(4,4)
\}
$$

where the two numbers in each pair $(\cdot,\cdot)$ represent the outcome of the first die and the second die, respectively. Now let X denote the smaller and Y the larger outcome of the pair of dice, e.g., if the outcome is (3,2) or (2,3), then $X=2,\ Y=3$.


Sample space $S\subseteq SX\times SY$ :

$$
S_X=\{1,2,3,4\},\quad S_Y=\{1,2,3,4\}
$$

$$
S=\{(1,1)^*,(1,2)^*,(1,3)^*,(1,4)^*,(2,2)^*,(2,3)^*,(2,4)^*,(3,3)^*,(3,4)^*,(4,4)^*\}
$$

where the two numbers in each pair $(\cdot,\cdot)^*$ represent the possible values of X and Y, respectively.


### Joint pmf

**Definition:**

The function f (x, y) : $S\to (0, 1]$ is called the joint probability mass function (joint pmf) of X and Y or (X, Y ), if

1. $f(x,y)>0$ for $(x,y)\in S$,
2. $\sum_{(x,y)\in S}f(x,y)=1$,

3. For $A\subseteq S$,

$$
P[(X,Y)\in A]\triangleq P(\{(X,Y)\in A\})=\sum_{(x,y)\in A}f(x,y)
$$

which defines the probability function for a set A. In particular, taking $A=\{(x,y)\}$ yields the probability of $X=x$ and $Y=y$, i.e., $P(X=x,Y=y)=f(x,y)$.


### Example 1 [Continued]

Roll a pair of 4-sided fair dice. Now let X denote the smaller and Y the larger outcome of the pair of dice, e.g., if the outcome is (3,2) or (2,3), then $X=2,\ Y=3$.

$$
S=\{(1,1)^*,(1,2)^*,(1,3)^*,(1,4)^*,(2,2)^*,(2,3)^*,(2,4)^*,(3,3)^*,(3,4)^*,(4,4)^*\}
$$

Question: What is the joint pmf $f(x,y)$?

$$
f(x,y)=
\begin{cases}
\frac{2}{16}, & 1\le x<y\le 4\\
\frac{1}{16}, & 1\le x=y\le 4.
\end{cases}
$$


### A Remark on Computation of The Probability

$$
f(x,y)=
\begin{cases}
\frac{2}{16}, & 1\le x<y\le 4\\
\frac{1}{16}, & 1\le x=y\le 4.
\end{cases}
$$

$$
P[(X,Y)\in A]=\sum_{(x,y)\in A}f(x,y)=?
$$


$$
P[(X,Y)\in A]=\sum_{(x,y)\in A}f(x,y)=\frac{10}{16}
$$


Let

$$
A_X=\{x\mid (x,y)\in A\},\quad A_Y(x)=\{y\mid (x,y)\in A\},\quad \text{for }x\in A_X
$$

Then

$$
P((X,Y)\in A)=\sum_{x\in A_X}\sum_{y\in A_Y(x)}f(x,y)
$$

$$
A_X=\{1,2,3\},\quad A_Y(1)=\{3\},\quad A_Y(2)=\{2,3,4\},\quad A_Y(3)=\{3,4\},
$$


Let

$$
A_Y=\{y\mid (x,y)\in A\},\quad A_X(y)=\{x\mid (x,y)\in A\},\quad \text{for }y\in A_Y
$$

Then

$$
P((X,Y)\in A)=\sum_{y\in A_Y}\sum_{x\in A_X(y)}f(x,y)
$$

$$
A_Y=\{2,3,4\},\quad A_X(2)=\{2\},\quad A_X(3)=\{1,2,3\},\quad A_X(4)=\{2,3\},
$$


### Marginal pmf

**Definition:**

Let (X, Y ) or X and Y be a bivariate RV and have the joint pmf f (x, y) : $S\to (0, 1]$. Sometimes, we are interested in the pmf of X or Y alone, which is called the marginal pmf of X or Y and described by: for $x\in S_X$,

$$
f_X(x)=P_X(X=x)\triangleq P(X=x,Y\in S_Y(x))=\sum_{y\in S_Y(x)}f(x,y)
$$

where $S_Y(x)=\{y\mid (x,y)\in S\text{ for the given }x\in S_X\}$.


### Example 1 [Continued]

$$
f(x,y)=
\begin{cases}
\frac{2}{16}, & 1\le x<y\le 4\\
\frac{1}{16}, & 1\le x=y\le 4.
\end{cases}
$$

What is $f_X(x), f_Y(y)$?

$$
\text{First, }S_X=S_Y=\{1,2,3,4\}.
$$

$$
f_X(x)=\sum_{y\in S_Y(x)}f(x,y),\quad x\in S_X=\{1,2,3,4\}
$$

$$
\Rightarrow f_X(1)=\frac{7}{16},\quad f_X(2)=\frac{5}{16},\quad f_X(3)=\frac{3}{16},\quad f_X(4)=\frac{1}{16}
$$

### Marginal pmf

**Definition:**

Let (X, Y ) or X and Y be a bivariate RV and have the joint pmf f (x, y) : $S\to (0, 1]$. Sometimes, we are interested in the pmf of X or Y alone, which is called the marginal pmf of X or Y and described by: for $y\in S_Y$,

$$
f_Y(y)=P_Y(Y=y)\triangleq P(X\in S_X(y),Y=y)=\sum_{x\in S_X(y)}f(x,y)
$$

where $S_X(y)=\{x\mid (x,y)\in S\text{ for the given }y\in S_Y\}$.


### Example 1 [Continued]

$$
f(x,y)=
\begin{cases}
\frac{2}{16}, & 1\le x<y\le 4\\
\frac{1}{16}, & 1\le x=y\le 4.
\end{cases}
$$

What is $f_X(x), f_Y(y)$?

$$
\text{First, }S_X=S_Y=\{1,2,3,4\}.
$$

$$
f_X(x)=\sum_{y\in S_Y(x)}f(x,y),\quad x\in S_X=\{1,2,3,4\}
$$

$$
\Rightarrow f_X(1)=\frac{7}{16},\quad f_X(2)=\frac{5}{16},\quad f_X(3)=\frac{3}{16},\quad f_X(4)=\frac{1}{16}
$$

$$
f_Y(y)=\sum_{x\in S_X(y)}f(x,y),\quad y\in S_Y=\{1,2,3,4\}
$$

$$
\Rightarrow f_Y(1)=\frac{1}{16},\quad f_Y(2)=\frac{3}{16},\quad f_Y(3)=\frac{5}{16},\quad f_Y(4)=\frac{7}{16}
$$


### Remarks on Marginal pmf

It is crucial to understand the following definitions $S,S_X,S_Y,S_X(y),S_Y(x)$

$$
S=\{\text{all possible values of }(X,Y)\}
$$

$$
S_X=\{\text{all possible values of }X\}=\{x\mid (x,y)\in S\}
$$

$$
S_Y=\{\text{all possible values of }Y\}=\{y\mid (x,y)\in S\}
$$

$$
S_X(y)=\{x\mid (x,y)\in S\}\quad \text{for a given }y\in S_Y
$$

$$
S_Y(x)=\{y\mid (x,y)\in S\}\quad \text{for a given }x\in S_X
$$


### Trinomial Distribution: Description

Description: The random experiment has three mutually exclusive and exhaustive outcomes:

- “perfect”,
- “second”
- “defective” We repeat the experiment n independent times, and moreover, the probabilities
- $p_X$: the probability of “perfect”,
- $p_Y$: the probability of “second”
- $1-p_X-p_Y$: the probability of “defective”

remain the same for each repetition. Such n repetitions can be called a trinomial experiment. For the trinomial experiment, we are interested in the number of perfects, the number of seconds and the number of defectives.

### Trinomial Distribution: Define Bivariate RV

For the trinomial experiment with n repetitions, we let

- X be number of perfects,
- Y be number of seconds,
- $n-X-Y$ be the number of defectives

We are interested in the joint pmf of $(X,Y)$, $f(x,y):S\to R^2$

- $S=\{(x,y)\mid x+y\le n,\ x=0,1,\cdots,n,\ y=0,1,\cdots,n\}$
- $f(x,y)=P(X=x,Y=y)$ which is the probability of having x perfects, y seconds, and $n-x-y$ defectives

### Trinomial Distribution: Derive Joint Pmf

$$
\text{Joint pmf: to calculate }f(x,y)=P(X=x,Y=y),
$$

- the probability for each way of having x perfects, y seconds, and $n-x-y$ defectives is

$$
p_X^x p_Y^y(1-p_X-p_Y)^{n-x-y}
$$

- the total number of ways of having x perfects, y seconds, and $n-x-y$ defectives is

$$
\binom{n}{x,y,n-x-y}=\frac{n!}{x!y!(n-x-y)!}
$$

Therefore, the joint pmf for trinomial distribution is

$$
f(x,y)=\frac{n!}{x!y!(n-x-y)!}p_X^x p_Y^y(1-p_X-p_Y)^{n-x-y},\quad (x,y)\in S
$$

It’s called trinomial distribution because of the trinomial expansion.

### Trinomial Distribution: Derive Marginal Pmf

$$
(a+b+c)^n=\sum_{x=0}^{n}\binom{n}{x}a^x(b+c)^{n-x}
$$

$$
=\sum_{x=0}^{n}\binom{n}{x}a^x\sum_{y=0}^{n-x}\binom{n-x}{y}b^yc^{n-x-y}
$$

$$
=\sum_{x=0}^{n}\sum_{y=0}^{n-x}\frac{n!}{x!y!(n-x-y)!}a^xb^yc^{n-x-y}
$$

Marginal pmf: to calculate $f_X(x)$ or $f_Y(y)$

$$
f_X(x)=\sum_{y\in S_Y(x)}f(x,y)
=\sum_{y=0}^{n-x}\binom{n}{x}\binom{n-x}{y}p_X^xp_Y^y(1-p_X-p_Y)^{n-x-y}
$$

$$
=\binom{n}{x}p_X^x(1-p_X)^{n-x}\Rightarrow X\sim b(n,p_X)
$$

Similarly, we can also obtain $Y\sim b(n,p_Y)$.


### Independent Random Variables

**Definition:**

The random variables X and Y are said to be independent if for every $x\in S_X$ and $y\in S_Y$

$$
f(x,y)=f_X(x)f_Y(y)
$$

or equivalently,

$$
P(X=x,Y=y)=P_X(X=x)P_Y(Y=y).
$$

X and Y are said to be dependent if otherwise. When X and Y are independent,

$$
S=S_X\times S_Y,\quad S\text{ is said to be rectangular}
$$

which is a necessary condition for independence of X and Y .


**Definition:**

The random variables X and Y are said to be independent if for every $x\in S_X$ and $y\in S_Y$

$$
f(x,y)=f_X(x)f_Y(y)
$$

or equivalently,

$$
P(X=x,Y=y)=P_X(X=x)P_Y(Y=y).
$$

The definition of independent RVs has root in the definition of independent events.

$$
A=\{X=x,Y\in S_Y(x)\},\quad B=\{X\in S_X(y),Y=y\}
$$

X and Y are independent if and only if A and B are independent.


### Example 2, Page 135

Let the joint pmf of X and Y be defined by

$$
f(x,y)=\frac{x+y}{21},\quad x=1,2,3,\quad y=1,2.
$$

$$
S=\{(x,y)\mid x=1,2,3,\ y=1,2.\}
$$

$$
f:S\to (0,1]\quad \text{with }S_X=\{1,2,3\},\quad S_Y=\{1,2\}.
$$

**Question:**

Are X and Y independent or dependent?


$$
f_X(x)=\sum_{y\in S_Y(x)}f(x,y)=\sum_{y=1}^{2}\frac{x+y}{21}=\frac{2x+3}{21},\quad x=1,2,3.
$$

$$
f_Y(y)=\sum_{x\in S_X(y)}f(x,y)=\sum_{x=1}^{3}\frac{x+y}{21}=\frac{3y+6}{21},\quad y=1,2
$$

$$
f(x,y)=\frac{x+y}{21}\ne \frac{2x+3}{21}\cdot \frac{3y+6}{21}=f_X(x)f_Y(y)\Rightarrow X\text{ and }Y\text{ are dependent}
$$

What is the implication of independent RVs?


### Implication of Independent RVs

Implication of independent RVs

For any $A\subseteq S_X$ and $B\subseteq S_Y$, the two events $X\in A$ and $Y\in B$ are independent.

$$
P(X\in A\cap Y\in B)\triangleq P(X\in A,Y\in B)=\sum_{x\in A,y\in B}f(x,y)
$$

$$
=\sum_{x\in A}\sum_{y\in B}f_X(x)f_Y(y)
=\sum_{x\in A}f_X(x)\sum_{y\in B}f_Y(y)
=P(X\in A)P(Y\in B)
$$

which further implies that

$$
P(X\in A|Y\in B)=P(X\in A),\quad \text{and}\quad P(Y\in B|X\in A)=P(Y\in B)
$$


# Lecture 15


### Review of the last lecture

Key concepts and/or techniques:

- Bivariate RV: $(X,Y)$ or X and Y with range $S\subseteq S_X\times S_Y\subseteq R^2$
- Joint pmf $f(x,y):S\to (0,1]$
- How to derive marginal pmf from the joint pmf
$$
f_X(x)=P_X(X=x)\triangleq P(X=x,Y\in S_Y(x))=\sum_{y\in S_Y(x)}f(x,y)
$$

- Trinomial distribution: $(X,Y)\sim Trinomial(n,p_X,p_Y)$

$$
f(x,y)=\frac{n!}{x!y!(n-x-y)!}p_X^xp_Y^y(1-p_X-p_Y)^{n-x-y},\quad (x,y)\in S,
$$

$$
S=\{(x,y)\mid x+y\le n,\ x=0,1,\cdots,n,\ y=0,1,\cdots,n\}
$$

- X and Y are independent if $f(x,y)=f_X(x)f_Y(y)$

**Definition [Joint pmf]:**

The function f (x, y) : $S\to (0, 1]$ is called the joint probability mass function (joint pmf) of X and Y or (X, Y ), if

1. $f(x,y)>0$ for $(x,y)\in S$,
2. $\sum_{(x,y)\in S}f(x,y)=1$,

3. For $A\subseteq S$,

$$
P[(X,Y)\in A]\triangleq P(\{(X,Y)\in A\})=\sum_{(x,y)\in A}f(x,y)
$$

which defines the probability function for a set A. In particular, taking $A=\{(x,y)\}$ yields the probability of $X=x$ and $Y=y$, i.e., $P(X=x,Y=y)=f(x,y)$.


**Definition [Marginal pmf]:**

Let (X, Y ) or X and Y be a bivariate RV and have the joint pmf f (x, y) : $S\to (0, 1]$. Sometimes, we are interested in the pmf of X or Y alone, which is called the marginal pmf of X or Y and described by: for $x\in S_X$,

$$
f_X(x)=P_X(X=x)\triangleq P(X=x,Y\in S_Y(x))=\sum_{y\in S_Y(x)}f(x,y)
$$

where $S_Y(x)=\{y\mid (x,y)\in S\text{ for the given }x\in S_X\}$.


It is crucial to understand the following definitions $S,S_X,S_Y,S_X(y),S_Y(x)$

$$
S=\{\text{all possible values of }(X,Y)\}
$$

$$
S_X=\{\text{all possible values of }X\}=\{x\mid (x,y)\in S\}
$$

$$
S_Y=\{\text{all possible values of }Y\}=\{y\mid (x,y)\in S\}
$$

$$
S_X(y)=\{x\mid (x,y)\in S\text{ for a given }y\in S_Y\}
$$

$$
S_Y(x)=\{y\mid (x,y)\in S\text{ for a given }x\in S_X\}
$$


**Definition:**

The random variables X and Y are said to be independent if for every $x\in S_X$ and $y\in S_Y$

$$
f(x,y)=f_X(x)f_Y(y)
$$

or equivalently,

$$
P(X=x,Y=y)=P_X(X=x)P_Y(Y=y).
$$

X and Y are said to be dependent if otherwise. When X and Y are independent,

$$
S=S_X\times S_Y,\quad S\text{ is said to be rectangular}
$$

which is a necessary condition for independence of X and Y .


### Mathematical Expectation

Let X and Y be discrete RVs with their joint pmf $f(x,y):S\to(0,1]$.

Consider a function $g(X,Y)$ of X and Y. Then the expectation of $g(X,Y)$ is

$$
E[g(X,Y)]=\sum_{(x,y)\in S}g(x,y)f(x,y)
$$

Note: the mathematical expectation is linear operator:

$$
E[c_1g_1(X,Y)+c_2g_2(X,Y)]=c_1E[g_1(X,Y)]+c_2E[g_2(X,Y)]
$$

When $g(X,Y)=X$, $E[X]$ is the mean of X.

When $g(X,Y)=(X-E[X])^2$, $E[(X-E[X])^2]$ is the variance of X.

There are seemingly two ways to calculate $E[X]$:

$$
\begin{cases}
E[X]=\underbrace{\sum_{x\in S_X}x f_X(x)}_{\text{Marginal pmf}}\\
E[X]=\underbrace{\sum_{(x,y)\in S}x f(x,y)}_{\text{Joint pmf}}
\end{cases}
$$

There seems two ways to calculate $E[X]$:

$$
\begin{aligned}
E(X)
&=\underbrace{\sum_{x\in S_X}x f_X(x)}_{\text{Marginal pmf}}\\
&=\underbrace{\sum_{(x,y)\in S}x f(x,y)}_{\text{Joint pmf}}\\
&=\sum_{x\in S_X}x\underbrace{\sum_{y\in S_Y(x)}f(x,y)}_{=f_X(x)}
\end{aligned}
$$


### Example 1, [Page 134] —– Revisited

**Question:**

Recall that X and Y are discrete RVs with joint pmf

$$
f(x,y):S\to(0,1]\quad \text{with }S_X=S_Y=\{1,2,3,4\}
$$

$$
f(x,y)=
\begin{cases}
\frac{2}{16}, & 1\le x<y\le 4\\
\frac{1}{16}, & 1\le x=y\le 4
\end{cases}
$$

What is $E[X+Y]$?


$$
E(X+Y)=\sum_{(x,y)\in S}(x+y)f(x,y)
$$

$$
=\sum_{1\le x=y\le 4}(x+y)\frac{1}{16}+\sum_{1\le x<y\le 4}(x+y)\frac{2}{16}
$$

$$
=\sum_{x=1}^{4}(2x)\frac{1}{16}+\sum_{x=1}^{4}\sum_{y\in S_Y(x),x<y}(x+y)\frac{2}{16}
$$

Note: the expectation is w.r.t all random variable, i.e. X and Y.


## Section 4.2 The correlation coefficient


### Motivation

Study the relation between two RVs (random phenomena)


### Covariance of X and Y

**Definition:**

Let X and Y be RVs with joint pmf $f(x,y):S\to(0,1]$. Take

$$
g(X,Y)=(X-E(X))(Y-E(Y))
$$

$$
Cov(X,Y)\triangleq E[(X-E(X))(Y-E(Y))]
$$

$$
=\sum_{(x,y)\in S}(x-E(X))(y-E(Y))f(x,y)
$$

Moreover, by the linear operator property of the mathematical expectation, we have

$$
Cov(X,Y)=E(XY)-E(X)E(Y)
$$


- $Cov(X,Y)=E(XY)-E(X)E(Y)$

When $Cov(X,Y)=0$, X and Y are uncorrelated. When $Cov(X,Y)>0$, X and Y are positively correlated. When $Cov(X,Y)<0$, X and Y are negatively correlated.

- Interpretation: Roughly speaking, a positive or negative covariance indicate that the values of $X-E(X)$ and $Y-E(Y)$ obtained in a single experiment “tend” to have the same or the opposite sign respectively.

$$
Cov(X,Y)=\sum_{(x,y)\in S}(x-E(X))(y-E(Y))f(x,y)
$$

### Example 1 [Positively Correlated and Negatively

Correlated RVs] Assume that X and Y are uniformly distributed over the ellipses. Question: which figure shows that X and Y are positively correlated?


Correlated RVs] Assume that X and Y are uniformly distributed over the ellipses.


### Independence $\Rightarrow$ Uncorrelation

- If X and Y are independent, we have
$$
f(x,y)=f_X(x)f_Y(y)\Rightarrow S=S_X\times S_Y
$$

$$
E(XY)=\sum_{(x,y)\in S}xyf(x,y)=\sum_{x\in S_X}\sum_{y\in S_Y}xyf_X(x)f_Y(y)
$$

$$
=\sum_{x\in S_X}xf_X(x)\left[\sum_{y\in S_Y}yf_Y(y)\right]=E(X)E(Y)
$$


Therefore

$$
Cov(X, Y)=E(XY) - E(X)E(Y)=0
$$

Independence of two $RVs\Rightarrow$ uncorrelation of two RVs. However, the converse is not true , i.e, there exist X and Y which are uncorrelated but not independent.


### Example 2 [Uncorrelation $\nRightarrow$ Independence]

**Question:**

Let $(X,Y)$ be a bivariate RV that takes values $(1,0)$, $(0,1)$, $(-1,0)$, $(0,-1)$, each with probability $1/4$, as shown in the figure below

- Question 1

What are the marginal pmf of X and Y?

- Question 2

What is $Cov(X,Y)$?

- Question 3

Are X and Y independent?


$$
S_X=S_Y=\{-1,0,1\}
$$

$$
f_X(x)=
\begin{cases}
\frac{1}{4}, & x=1,\\
\frac{1}{2}, & x=0,\\
\frac{1}{4}, & x=-1,
\end{cases}
\qquad
f_Y(y)=
\begin{cases}
\frac{1}{4}, & y=1,\\
\frac{1}{2}, & y=0,\\
\frac{1}{4}, & y=-1.
\end{cases}
$$

$$
Cov(X,Y)=E(XY)-E(X)E(Y)=0-0\times 0=0
$$

which shows that X and Y are uncorrelated.

$$
f_X(0)f_Y(1)=\frac{1}{2}\times\frac{1}{4}=\frac{1}{8}\ne f(0,1)=\frac{1}{4}
$$


which shows that X and Y are NOT independent.


### Correlation Coefficient

**Definition:**

The correlation coefficient of X and Y that have nonzero variance is defined as

$$
\rho(X,Y)=\frac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}}
$$

- Interpretation : $\rho > 0 (or \rho < 0)$ indicate the values of $X - E[X]$ and $Y - E[Y ]$ “tend” to have the same (or negative, respectively) sign.

### Properties of the Correlation Coefficient

- It is a normalized version of $Cov(X,Y)$ and in fact $-1\le \rho(X,Y)\le 1$.

- $\rho=1$ (resp. $\rho=-1$) if and only if there exists a positive (resp. negative) constant c such that

$$
Y-E(Y)=c(X-E(X)),
$$

and the size of $|\rho|$ provides a normalized measure of the extent to which this is true.


### Proof for Properties of Correlation Coefficient (1/3)

To prove $|\rho(X,Y)|\le 1$ is equivalent to prove that

$$
Cov(X,Y)^2\le Var(X)Var(Y)
$$

To this goal, we consider

$$
E((V+tW)^2)\ge 0,
$$

where $t\in R$, $V=X-E(X)$, $W=Y-E(Y)$. Then we have

$$
\begin{aligned}
E((V+tW)^2)
&=E(V^2+2tVW+W^2)\\
&=E(V^2)+2tE(VW)+t^2E(W^2)\ge 0.
\end{aligned}
$$


### Proof for Properties of Correlation Coefficient (2/3)

Noting that

$$
E(V^2)=Var(X),\quad E(W^2)=Var(Y),\quad E(VW)=Cov(X,Y)
$$

yields that for $t\in R$,

$$
E((V+tW)^2)=Var(X)+2Cov(X,Y)t+Var(Y)t^2\ge 0.
$$

Since the above equation is true for any $t\in R$, it must hold that

$$
4Cov(X,Y)^2-4Var(X)Var(Y)\le 0,
$$

i.e., $Cov(X,Y)^2\le Var(X)Var(Y)$ which implies that $|\rho(X,Y)|\le 1$.


### Proof for Properties of Correlation Coefficient (3/3)

When $\rho(X,Y)=\pm 1$, $Cov(X,Y)=\pm\sqrt{Var(X)Var(Y)}$, and thus

$$
\begin{aligned}
E((V+tW)^2)
&=Var(X)+2Cov(X,Y)t+Var(Y)t^2=0\\
&=Var(X)\pm 2\sqrt{Var(X)}\sqrt{Var(Y)}t+Var(Y)t^2=0\\
&=(\sqrt{Var(X)}\pm\sqrt{Var(Y)}t)^2=0.
\end{aligned}
$$

Let

$$
t^*=\mp\frac{\sqrt{Var(X)}}{\sqrt{Var(Y)}},
$$

and insert $t^*$ back in $E((V+tW)^2)$ yields

$$
E((V+t^*W)^2)=0\Rightarrow V=-t^*W
$$

$$
X-E(X)=\pm\frac{\sqrt{Var(X)}}{\sqrt{Var(Y)}}(Y-E(Y)),
$$

where $\rho=1$ (resp. $\rho=-1$) corresponds to $+$ (resp. $-$).


### Example

**Question:**

Consider n independent tosses of a coin with probability of a head equal to p. Let X and Y be the number of heads and of tails in the n tosses, respectively. Calculate the correlation coefficient of X and Y .

$$
X+Y=n\Rightarrow E[X]+E[Y]=n\Rightarrow X-E(X)=-[Y-E(Y)]
$$

$$
Cov(X,Y)=E[(X-E(X))(Y-E(Y))]=-E[(Y-E(Y))^2]=-Var(Y)
$$

$$
Var(X)=E[(X-E(X))^2]=E[(Y-E(Y))^2]=Var(Y)
$$

$$
\rho(X,Y)=\frac{-Var(Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}}=\frac{-Var(Y)}{\sqrt{Var(Y)}\sqrt{Var(Y)}}=-1
$$


# Lecture 16


### Review of the last lecture

Key concepts and/or techniques:

- Mathematical Expectation:

$$
E(g(X,Y))=\sum_{(x,y)\in S}g(x,y)f(x,y)
$$

- Covariance and correlation coefficient: To study the relation between 2 RVs

$$
Cov(X,Y)=E[(X-E[X])(Y-E[Y])]=E[XY]-E[X]E[Y]
$$

$$
\rho(X,Y)=\frac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}},\quad Var(X)>0,\quad Var(Y)>0.
$$

- Interpretation and properties of covariance and correlation coefficient

$$
Cov(X,Y)=E(XY)-E(X)E(Y)
$$

When $Cov(X,Y)=0$, X and Y are uncorrelated.
When $Cov(X,Y)>0$, X and Y are positively correlated.
When $Cov(X,Y)<0$, X and Y are negatively correlated.

- Interpretation: Roughly speaking, a positive or negative covariance indicate that the values of $X-E(X)$ and $Y-E(Y)$ obtained in a single experiment “tend” to have the same or the opposite sign respectively.
- Independence of X and $Y\Rightarrow$ uncorrelation of X and Y, but the converse is in general not true.

Correlation coefficient

$$
\rho(X,Y)=\frac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}}
$$

- It is a normalized version of Cov(X, Y ) and in fact

$$
-1\le \rho(X,Y)\le 1
$$

and the size of $|\rho|$ provides a normalized measure of the extent to which this is true.

- $\rho=1$ or $(\rho=-1)$ if and only if there exists a positive. (or negative,respectively) constant c such that

$$
Y-E(Y)=c(X-E(X))
$$

## Section 4.3 Conditional distribution


### Conditional Distribution

Motivation: the conditional probability distribution is a probability distribution that describes the distribution of a RV given the occurrence of a particular event of the other RV.

Assume that X and Y have a joint pmf $f(x,y):S\to(0,1]$. The marginal pmf of X and Y are

$$
f_X(x):S_X\to(0,1]\qquad f_Y(y):S_Y\to(0,1]
$$

$$
S_X=\{\text{all possible values of }X\text{ in }S\}
$$

$$
S_X(y)=\{x\mid (x,y)\in S\}\text{ for }y\in S_Y
$$

$$
S_Y=\{\text{all possible values of }Y\text{ in }S\}
$$

$$
S_Y(x)=\{y\mid (x,y)\in S\}\text{ for }x\in S_X
$$


By definition,

$$
f(x,y)=P(X=x,Y=y)\triangleq P(\{X=x,Y=y\}),\quad (x,y)\in S
$$

$$
f_X(x)=P_X(X=x)\triangleq P(\{X=x,Y\in S_Y(x)\})=\sum_{y\in S_Y(x)}f(x,y)
$$

$$
f_Y(y)=P_Y(Y=y)\triangleq P(\{X\in S_X(y),Y=y\})=\sum_{x\in S_X(y)}f(x,y)
$$


Let

$$
A=\{X=x,Y\in S_Y(x)\},\qquad B=\{X\in S_X(y),Y=y\}
$$

Then for $(x,y)\in S$,

$$
A\cap B=\{X=x, Y=y\}
$$

and recall the conditional probability of event A given event B is

$$
P(A|B)=\frac{P(A\cap B)}{P(B)}=\frac{f(x,y)}{f_Y(y)}
$$

under the assumption $P(B)>0$, i.e., $f_Y(y)>0$.


### Conditional pmf

**Definition:**

Conditional pmf of X given Y = y is defined by

$$
g(x|y)=\frac{f(x,y)}{f_Y(y)},\quad x\in S_X(y)
$$

provided that $f_Y(y)>0$.

Similarly, the conditional pmf of Y given that X = x is defined by

$$
h(y|x)=\frac{f(x,y)}{f_X(x)},\quad y\in S_Y(x)
$$

provided that $f_X(x)>0$.

- What is the interpretation of the conditional pmf g(x|y)?
- What if X and Y are independent?

### Some Remarks

Conditional pmf is a well-defined pmf:

1. $h(y|x)>0$

2.

$$
\sum_{y\in S_Y(x)}h(y|x)
=\sum_{y\in S_Y(x)}\frac{f(x,y)}{f_X(x)}
=\frac{\sum_{y\in S_Y(x)}f(x,y)}{f_X(x)}
=\frac{f_X(x)}{f_X(x)}=1
$$

3. for $A\subseteq S_Y(x)$

$$
P(Y\in A|X=x)
=\frac{P(X=x,Y\in A)}{P(X=x)}
=\frac{\sum_{y\in A}f(x,y)}{f_X(x)}
=\sum_{y\in A}h(y|x)
$$

Therefore, $h(y|x)$ (resp. $g(x|y)$) determines the distribution of probability of events of Y (resp. X) given $X=x$ (resp. $Y=y$).


If X and Y are independent, then $f(x,y)=f_X(x)f_Y(y)$ and thus

$$ {a}
g(x|y)=f_X(x),\quad h(y|x)=f_Y(y),
$$

which implies

- the occurrence of the event Y = y does not change the probability of the occurrence of events of X
- the occurrence of the event X = x does not change the probability of the occurrence of events of Y

### Example 1

**Question:**

$$
f(x,y)=\frac{x+y}{21},\quad x=1,2,3;\quad y=1,2.
$$

We have showed

$$
f_X(x)=\frac{2x+3}{21},\quad x=1,2,3
$$

$$
f_Y(y)=\frac{y+2}{7},\quad y=1,2.
$$

Q1: What is the conditional pmf of X given Y = y?

Q2: What is the conditional pmf of Y given X = x?

Q3: What is $P(1\le X\le 2|Y=1)$?


Q1: The conditional pmf of X given Y = y is

$$
g(x|y)=\frac{f(x,y)}{f_Y(y)}
=\frac{x+y}{21}\bigg/\frac{y+2}{7}
=\frac{x+y}{3(y+2)},\quad x=1,2,3;\quad y=1,2.
$$

Q2: The conditional pmf of Y given X = x is

$$
h(y|x)=\frac{f(x,y)}{f_X(x)}
=\frac{x+y}{21}\bigg/\frac{2x+3}{21}
=\frac{x+y}{2x+3},\quad x=1,2,3;\quad y=1,2.
$$

Q3:

$$
P(1\le X\le 2|Y=1)
=\sum_{x=1}^{2}g(x|1)
=\sum_{x=1}^{2}\frac{x+1}{3(1+2)}
=\frac{5}{9}
$$


### Example 2: Conditionals of Trinomial Distribution

Assume that $(X,Y)\sim Trinomial(n,p_X,p_Y)$. Then what is the conditional pmf of Y given X = x, i.e., $h(y|x)$?

First, we recall that $X\sim b(n,p_X)$, $Y\sim b(n,p_Y)$, and moreover,

$$
f(x,y)=\frac{n!}{x!y!(n-x-y)!}p_X^xp_Y^y(1-p_X-p_Y)^{n-x-y},\quad (x,y)\in S,
$$

$$
S=\{(x,y)\mid x+y\le n,\ x=0,1,\cdots,n,\ y=0,1,\cdots,n\}
$$

and

$$
f_X(x)=\frac{n!}{x!(n-x)!}p_X^x(1-p_X)^{n-x},\quad x\in S_X=\{0,1,\cdots,n\}.
$$

Then we have $S_Y(x)=\{0,\cdots,n-x\}$, and for any $y\in S_Y(x)$,

$$
\begin{aligned}
h(y|x)
&=\frac{f(x,y)}{f_X(x)}\\
&=\frac{\frac{n!}{x!y!(n-x-y)!}p_X^xp_Y^y(1-p_X-p_Y)^{n-x-y}}
{\frac{n!}{x!(n-x)!}p_X^x(1-p_X)^{n-x}}\\
&=\frac{(n-x)!}{y!(n-x-y)!}
\frac{p_Y^y(1-p_X-p_Y)^{n-x-y}}{(1-p_X)^y(1-p_X)^{n-x-y}}.
\end{aligned}
$$

Then we have $S_Y(x)=\{0,\cdots,n-x\}$, and for any $y\in S_Y(x)$,

$$
h(y|x)=\frac{(n-x)!}{y!(n-x-y)!}
\left(\frac{p_Y}{1-p_X}\right)^y
\left(1-\frac{p_Y}{1-p_X}\right)^{n-x-y}
$$

which implies that the conditional distribution of Y given X = x is

$$
Y|X=x\sim b\left(n-x,\frac{p_Y}{1-p_X}\right).
$$

Similarly, the conditional distribution of X given Y = y is

$$
X|Y=y\sim b\left(n-y,\frac{p_X}{1-p_Y}\right).
$$


### Conditional Mathematical Expectation

[Conditional Mathematical Expectation] Let g(Y ) be a function of Y . Then the conditional expectation of g(Y ) given X = x
$$
E(g(Y)|X=x)=\sum_{y\in S_Y(x)}g(y)h(y|x)
$$

Note: Conditional mathematical expectation is a function.


- When g(Y ) = Y ,

$$
E(Y|X=x)=\sum_{y\in S_Y(x)}yh(y|x)\to\text{conditional mean}
$$

- When $g(Y )=[Y - E(Y |X=x)]^{2}$

$$
\begin{aligned}
Var(Y|X=x)&\triangleq E\{[Y-E(Y|X=x)]^2|X = x\} \\
&= \sum_{y\in S_Y(x)}[y-E(Y|X=x)]^2h(y|x) \\
&= E(Y^2|X=x)-[E(Y|X=x)]^2
\to\text{conditional variance} \\
\end{aligned}
$$


### Example 1, continued

**Question:**
$$
f(x,y)=\frac{x+y}{21},\quad x=1,2,3;\quad y=1,2.
$$

We have showed

$$
f_X(x)=\frac{2x+3}{21},\quad x=1,2,3
$$

$$
f_Y(y)=\frac{y+2}{7},\quad y=1,2.
$$

Q1: What is the expectation of Y given X = 3?

Q2: What is the variance of Y given X = 3?


Q1:

$$
E(Y|X=3)=\sum_{y\in S_Y(3)}yh(y|3)=\sum_{y=1}^{2}y\left(\frac{3+y}{9}\right)=\frac{14}{9}
$$

Q2:

$$
\begin{aligned}
Var(Y|X=3)
&=\sum_{y\in S_Y(3)}[y-E(Y|X=3)]^2h(y|3)\\
&=\sum_{y=1}^{2}\left(y-\frac{14}{9}\right)^2\frac{3+y}{9}
=\frac{20}{81}.
\end{aligned}
$$


### E(XY ) through Conditional pmf and Marginal pmf

Calculate E(XY ) through the conditional and marginal pmf.

$$
\begin{aligned}
E(XY)
&=\sum_{(x,y)\in S}xyf(x,y)\\
&=\sum_{x\in S_X}x\sum_{y\in S_Y(x)}yf(x,y)\\
&=\sum_{x\in S_X}x\underbrace{\sum_{y\in S_Y(x)}yh(y|x)}_{\text{conditional expectation of }Y|X=x}f_X(x)\\
&=\sum_{x\in S_X}xE(Y|X=x)f_X(x)\\
&=E(XE(Y|X))
\end{aligned}
$$

- With h(y|x), E(Y |X = x) can be computed.
- With E(Y |X = x) and $f_X(x)$, E(XY ) can be computed.
- E(Y |X) is a RV whose numerical outcome is E(Y |X = x)

### Example 3: Covariance of Trinomial Distribution

Assume that $(X,Y)\sim Trinomial(n,p_X,p_Y)$. Then what is $Cov(X,Y)$?

First, recall that

$$
Cov(X,Y)=E(XY)-E(X)E(Y)
$$

- $(X,Y)\sim Trinomial(n,p_X,p_Y)$
- $X\sim b(n,p_X)$, $Y\sim b(n,p_Y)$
- $Y|X=x\sim b\left(n-x,\frac{p_Y}{1-p_X}\right)$, $X|Y=y\sim b\left(n-y,\frac{p_X}{1-p_Y}\right)$

we have

- $E(X)=np_X$, $E(Y)=np_Y$
- $Var(X)=np_X(1-p_X)$, $Var(Y)=np_Y(1-p_Y)$
- $E(Y|X=x)=(n-x)\frac{p_Y}{1-p_X}$, $E(X|Y=y)=(n-y)\frac{p_X}{1-p_Y}$


Then recall that $E(XY)=E(XE(Y|X))$.

$$
\begin{aligned}
E(XY)
&=\sum_{x\in S_X}xE(Y|X=x)f_X(x)\\
&=\sum_{x\in S_X}x(n-x)\frac{p_Y}{1-p_X}f_X(x)\\
&=\frac{p_Y}{1-p_X}\sum_{x\in S_X}(nx-x^2)f_X(x)\\
&=\frac{p_Y}{1-p_X}\left[nE(X)-E(X^2)\right]\\
&=\frac{p_Y}{1-p_X}\left[nE(X)-Var(X)-(E(X))^2\right]\\
&=\frac{p_Y}{1-p_X}\left[n^2p_X-np_X(1-p_X)-n^2p_X^2\right]\\
&=\frac{p_Y}{1-p_X}(n^2-n)p_X(1-p_X)\\
&=(n^2-n)p_Xp_Y.
\end{aligned}
$$

which implies

$$
Cov(X,Y)=E(XY)-E(X)E(Y)=(n^2-n)p_Xp_Y-np_Xnp_Y=-np_Xp_Y
$$


## Section 4.4 Bivariate Distribution of Continuous Type


### Bivariate Continuous RV

**Definition:**

Let X and Y be two continuous random variables and $(X,Y)$ be a pair of RVs with their range denoted by $S\subseteq R^2$. Then $(X,Y)$ or X and Y is said to be a bivariate continuous RV. Moreover, let $S_X\subseteq R$ and $S_Y\subseteq R$ denote the range of X and Y, respectively.

$$
S=\{\text{all possible values of }(X,Y)\}
$$

$$
S_X=\{\text{all possible values of }X\}=\{x\mid (x,y)\in S\}
$$

$$
S_Y=\{\text{all possible values of }Y\}=\{y\mid (x,y)\in S\}
$$

Then, it holds that

$$
S\subseteq S_X\times S_Y=\{(x,y)\mid x\in S_X,\ y\in S_Y\}
$$


### Roadmap for bivariate continuous random distributions

To study the bivariate continuous random variable

| discrete RV | $\to$ | continuous RV | Mathematical expectations |
|---|---|---|---|
| pmf | $\to$ | pdf | mean |
| joint pmf | $\to$ | joint pdf | variance |
| marginal pmf | $\to$ | marginal pdf | covariance |
| conditional pmf | $\to$ | conditional pdf | correlation coefficient |


# Lecture 17


### Review of the last lecture

Key concepts and/or techniques:

- Conditional distribution

Motivation: it is a probability distribution that describes the distribution of a RV given the occurrence of a particular event of the other RV.

For example, the conditional pmf of X given Y = y is

$$
g(x|y)=\frac{f(x,y)}{f_Y(y)},\quad x\in S_X(y)
$$

provided that $f_Y(y)>0$.

- Conditional mathematical expectations

The conditional expectation of $g(Y)$ given X = x

$$
E(g(Y)|X=x)=\sum_{y\in S_Y(x)}g(y)h(y|x)
$$


[Conditional pmf] Conditional pmf of X given Y = y is defined by

$$
g(x|y)=\frac{f(x,y)}{f_Y(y)},\quad x\in S_X(y)
$$

provided that $f_Y(y)>0$.

Similarly, conditional pmf of Y given that X = x is defined by

$$
h(y|x)=\frac{f(x,y)}{f_X(x)},\quad y\in S_Y(x)
$$

provided that $f_X(x)>0$.


Conditional pmf is a well-defined pmf

1. $h(y|x)>0$

2.

$$
\sum_{y\in S_Y(x)}h(y|x)=1
$$

3. for $A\subseteq S_Y(x)$

$$
P(Y\in A|X=x)=\sum_{y\in A}h(y|x)
$$


[Conditional Mathematical Expectation] Let g(Y ) be a function of Y . Then the conditional expectation of g(Y ) given X = x

$$
E(g(Y)|X=x)=\sum_{y\in S_Y(x)}g(y)h(y|x)
$$

- When g(Y ) = Y , conditional mean

$$
E(Y|X=x)=\sum_{y\in S_Y(x)}yh(y|x)
$$

- When $g(Y )=[Y - E(Y |X=x)]^{2},$ conditional variance
$$
Var(Y|X=x)\triangleq E\{[Y-E(Y|X=x)]^2|X=x\}
$$


## Section 4.4 Bivariate Distribution of Continuous Type


### Bivariate Continuous RV

**Definition:**

Let X and Y be two continuous random variables and $(X,Y)$ be a pair of RVs with their range denoted by $S\subseteq R^2$. Then $(X,Y)$ or X and Y is said to be a bivariate continuous RV. Moreover, let $S_X\subseteq R$ and $S_Y\subseteq R$ denote the range of X and Y, respectively.

$$
S=\{\text{all possible values of }(X,Y)\}
$$

$$
S_X=\{\text{all possible values of }X\}=\{x\mid (x,y)\in S\}
$$

$$
S_Y=\{\text{all possible values of }Y\}=\{y\mid (x,y)\in S\}
$$

Then, it holds that

$$
S\subseteq S_X\times S_Y=\{(x,y)\mid x\in S_X,\ y\in S_Y\}
$$


### Roadmap for bivariate continuous random distributions

To study the bivariate continuous random variable

| discrete RV | $\to$ | continuous RV | Mathematical expectations |
|---|---|---|---|
| pmf | $\to$ | pdf | mean |
| joint pmf | $\to$ | joint pdf | variance |
| marginal pmf | $\to$ | marginal pdf | covariance |
| conditional pmf | $\to$ | conditional pdf | correlation coefficient |


### Joint pdf

**Definition:**

The joint pdf of two continuous RVs X and Y is a function $f(x,y):S\to(0,\infty)$ with the following properties:

1. $f(x,y)>0$, $(x,y)\in S$

2. $\iint_S f(x,y)dxdy=1$

3.

$$
P((X,Y)\in A)\triangleq P(\{(X,Y)\in A\})=\iint_A f(x,y)dxdy,\quad A\subseteq S
$$


### Remarks

Recall the geometric interpretation of double integral:

$$
P((X,Y)\in A)=\iint_A f(x,y)dxdy
$$

calculates the volume of the solid under the surface $z=f(x,y)$ over the region A in the the xy-plane.


- Very often, we extend the definition domain of $f(x,y)$ from S to $R\times R$ by letting $f(x,y)=0$, for $(x,y)\notin S$ and

$$
\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}f(x,y)dxdy=1
$$

- Bottom line: If the set A is rectangular with its line segments parallel to the coordinate axes, i.e.,

$$
A=\{(x,y)\mid a\le x\le b,\ c\le y\le d\},
$$

then the double integral becomes

$$
P((X,Y)\in A)=\int_a^b\int_c^d f(x,y)dydx=\int_c^d\int_a^b f(x,y)dxdy
$$


- General case:

$$
P((X,Y)\in A)=\iint_A f(x,y)dxdy
$$

- General case: Let
$$
A_X=\{x\mid (x,y)\in A\},\quad A_Y(x)=\{y\mid (x,y)\in A\}\text{ for }x\in A_X
$$

Then

$$
P((X,Y)\in A)=\int_{A_X}\int_{A_Y(x)}f(x,y)dydx
$$


- General case: Let
$$
A_Y=\{y\mid (x,y)\in A\},\quad A_X(y)=\{x\mid (x,y)\in A\}\text{ for }y\in A_Y
$$

Then

$$
P((X,Y)\in A)=\int_{A_Y}\int_{A_X(y)}f(x,y)dxdy
$$


### Marginal pdf

**Definition:**

The marginal pdf of X, $f_X(x):S_X\to(0,\infty)$

$$
f_X(x)=\int_{S_Y(x)}f(x,y)dy
$$

$$
S_Y(x)=\{y\mid (x,y)\in S\}\text{ for }x\in S_X
$$

The marginal pdf of Y, $f_Y(y):S_Y\to(0,\infty)$

$$
f_Y(y)=\int_{S_X(y)}f(x,y)dx
$$

$$
S_X(y)=\{x\mid (x,y)\in S\}\text{ for }y\in S_Y
$$


### Example 1, page 156

**Question:**

$$
f(x,y)=\frac{3}{2}x^2(1-|y|),\quad -1<x<1,\quad -1<y<1
$$

$$
\Rightarrow
\begin{cases}
S_X=\{x\mid -1<x<1\}\\
S_Y=\{y\mid -1<y<1\}\\
S=\{(x,y)\mid -1<x<1,\ -1<y<1\}
\end{cases}
$$

Q1: Let $A=\{(x,y)\mid 0<x<1,\ 0<y<x\}$. What is the probability of A?

Q2: What is the marginal pdf of X and Y?

Q3: What is the expectation of X?


Q1:

$$
\begin{aligned}
P(A)
&=\int_0^1\int_0^x\frac{3}{2}x^2(1-|y|)dydx\\
&=\int_0^1\frac{3}{2}x^2\left(x-\frac{1}{2}x^2\right)dx
=\left.\frac{3}{2}\cdot\frac{1}{4}x^4\right|_0^1-\left.\frac{3}{4}\cdot\frac{1}{5}x^5\right|_0^1\\
&=\int_0^1\int_y^1\frac{3}{2}x^2(1-|y|)dxdy\\
&=\int_0^1\frac{3}{2}\cdot\left.\frac{1}{3}x^3\right|_y^1(1-|y|)dy\\
&=\frac{9}{40}.
\end{aligned}
$$


Q2:

$$
\begin{aligned}
\text{For }x\in S_X,\quad f_X(x)
&=\int_{S_Y(x)}f(x,y)dy\\
&=\int_{-1}^{1}\frac{3}{2}x^2(1-|y|)dy\\
&=\frac{3}{2}x^2(2+(-1))=\frac{3}{2}x^2.
\end{aligned}
$$

$$
\begin{aligned}
\text{For }y\in S_Y,\quad f_Y(y)
&=\int_{S_X(y)}f(x,y)dx\\
&=\int_{-1}^{1}\frac{3}{2}x^2(1-|y|)dx\\
&=\frac{3}{2}(1-|y|)\left.\frac{1}{3}x^3\right|_{-1}^{1}=1-|y|.
\end{aligned}
$$


Q3:

$$
\begin{aligned}
E(X)&=\int_{S_X}xf_X(x)dx=\int_{-1}^{1}x\frac{3}{2}x^2dx=0\\
E(X)&=\iint_S xf(x,y)dxdy\\
&=\int_{-1}^{1}\int_{-1}^{1}\frac{3}{2}x^3(1-|y|)dxdy\\
&=\int_{-1}^{1}\frac{3}{2}x^3dx\int_{-1}^{1}(1-|y|)dy=0.
\end{aligned}
$$


### Mathematical Expectation

**Definition:**

Let $g(X,Y)$ be a function of X and Y, whose joint pdf $f(x,y):S\to(0,\infty)$. Then

$$
E[g(X,Y)]=\iint_S g(x,y)f(x,y)dxdy
$$

Note: Mathematical expectation is a linear operator:

$$
E[c_1g_1(X,Y)+c_2g_2(X,Y)]=c_1E[g_1(X,Y)]+c_2E[g_2(X,Y)]
$$


- $g(X,Y)=X\to$ mean of X

$$
E[X]=\iint_S xf(x,y)dxdy
=\int_{S_X}x\int_{S_Y(x)}f(x,y)dydx
=\int_{S_X}xf_X(x)dx
$$

- $g(X,Y)=(X-E[X])^2\to$ variance of X

$$
Var[X]=\iint_S (x-E[X])^2f(x,y)dxdy
=\int_{S_X}(x-E[X])^2\int_{S_Y(x)}f(x,y)dydx
=\int_{S_X}(x-E[X])^2f_X(x)dx
$$

### Example 2, page 155

**Question:**

Let X and Y have the joint pdf

$$
f(x,y)=\frac{4}{3}(1-xy)\quad \text{with}\quad 0\le x\le 1,\quad 0\le y\le 1
$$

Q1 Find the marginal pdfs of X and Y?

Q2 Find the expectation of X?

Q3 Find the variance of X

Q1:

$$
\begin{aligned}
f_X(x)&=\int_{S_Y(x)}f(x,y)dy=\int_0^1\frac{4}{3}(1-xy)dy\\
&=\frac{4}{3}-\left.\frac{4}{3}x\frac{1}{2}y^2\right|_0^1
=\frac{4}{3}\left(1-\frac{1}{2}x\right)
\end{aligned}
$$

$$
\begin{aligned}
f_Y(y)&=\int_{S_X(y)}f(x,y)dx=\int_0^1\frac{4}{3}(1-xy)dx\\
&=\frac{4}{3}\left(1-\frac{1}{2}y\right)
\end{aligned}
$$

Q2:

$$
\begin{aligned}
E[X]&=\int_{S_X}xf_X(x)dx
=\int_0^1 x\frac{4}{3}\left(1-\frac{1}{2}x\right)dx\\
&=\left.\frac{4}{3}\cdot\frac{1}{2}x^2\right|_0^1-\left.\frac{4}{6}\cdot\frac{1}{3}x^3\right|_0^1
=\frac{4}{9}
\end{aligned}
$$

Q3:

$$
Var[X]=\int_{S_X}(x-E[X])^2f_X(x)dx
=\int_0^1\left(x-\frac{4}{9}\right)^2\frac{4}{3}\left(1-\frac{1}{2}x\right)dx
$$


### Independent Continuous RVs

**Definition:**

Two continuous RVs X and Y are independent if

$$
f(x,y)=f_X(x)f_Y(y),\quad x\in S_X,\quad y\in S_Y
$$

If X and Y are not independent, then we say X and Y are dependent.

When X and Y are independent,

$$
S=S_X\times S_Y.
$$

S is said to be rectangular

which is a necessary condition for independence of X and Y .


### Example 2 — revisited

Note that

$$
f(x,y)=\frac{4}{3}(1-xy)\quad \text{with}\quad 0\le x\le 1,\quad 0\le y\le 1
$$

$$
f_X(x)=\frac{4}{3}\left(1-\frac{1}{2}x\right)
$$

$$
f_Y(y)=\frac{4}{3}\left(1-\frac{1}{2}y\right)
$$

Since $f(x,y)\ne f_X(x)f_Y(y)$, X and Y are NOT independent.


### Covariance and Correlation Coefficient

**Definition:**

$$
Cov(X,Y)=E[(X-E[X])(Y-E[Y])]
$$

$$
\rho(X,Y)=\frac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}},\quad Var(X)>0,\quad Var(Y)>0.
$$

Moreover, by the linear operator property of the mathematical expectation, we have

$$
Cov(X,Y)=E(XY)-E(X)E(Y)
$$


### Conditional pdf

**Definition:**

Let X and Y have a joint pdf $f(x,y):S\to(0,\infty)$ and marginal pdf $f_X(x):S_X\to(0,\infty)$ and $f_Y(y):S_Y\to(0,\infty)$.

- The conditional pdf of Y , given that X = x are

$$
h(y|x)=\frac{f(x,y)}{f_X(x)}
$$

for $f_X(x)>0$, $y\in S_Y(x)$.

For $A\subseteq S_Y(x)$,

$$
P(Y\in A|X=x)=\int_{y\in A}h(y|x)dy.
$$

- The conditional pdf of X, given that Y = y are

$$
g(x|y)=\frac{f(x,y)}{f_Y(y)}
$$

for $f_Y(y)>0$, $x\in S_X(y)$.

For $A\subseteq S_X(y)$,

$$
P(X\in A|Y=y)=\int_{x\in A}g(x|y)dx.
$$


### Conditional mathematical expectation

**Definition:**

The conditional mathematical expectation of a function of Y , g(Y ), given that X = x is

$$
E(g(Y)|X=x)=\int_{S_Y(x)}g(y)h(y|x)dy
$$

The conditional mean and variance of Y , given that X = x are

$$
E(Y|X=x)=\int_{S_Y(x)}yh(y|x)dy
$$

$$
Var(Y|X=x)=E\{[Y-E(Y|X=x)]^2|X=x\}
=\int_{S_Y(x)}[y-E(Y|X=x)]^2h(y|x)dy
=E[Y^2|X=x]-[E(Y|X=x)]^2
$$

Note: conditional mathematical expectation is a function.


### E(XY ) through Conditional pdf and Marginal pdf

Calculate E(XY ) through the conditional and marginal pdf.

$$
\begin{aligned}
E(XY)
&=\iint_S xyf(x,y)\,dxdy\\
&=\int_{S_X}x\int_{S_Y(x)}yf(x,y)\,dydx\\
&=\int_{S_X}x\underbrace{\int_{S_Y(x)}yh(y|x)\,dy}_{\text{conditional expectation of }Y|X=x}f_X(x)\,dx\\
&=\int_{S_X}xE(Y|X=x)f_X(x)\,dx\\
&=E(XE(Y|X))
\end{aligned}
$$

- With h(y|x), E(Y |X = x) can be computed.
- With E(Y |X = x) and $f_X(x)$, E(XY ) can be computed.
- E(Y |X) is a RV whose numerical outcome is E(Y |X = x)

### Example 3, page 157

**Question:**

Let X and Y be two continuous RVs with

$$
f(x,y)=2,\quad 0\le x\le y\le 1
$$

$$
S=\{(x,y)\mid 0\le x\le y\le 1\},\quad S_X=S_Y=[0,1]
$$

Q1: $f_X(x)$, $f_Y(y)$, $E(X)$, $E(Y)$?

Q2: $h(y|x)$, $E(Y|X=x)$, $Var(Y|X=x)$?

Q3: $P\left(\frac{3}{4}\le Y\le \frac{7}{8}\mid X=\frac{1}{4}\right)$?


Q1:

$$
\begin{aligned}
f_X(x)&=\int_{S_Y(x)}f(x,y)dy=\int_x^1 2dy=2(1-x),\quad 0\le x\le 1\\
f_Y(y)&=\int_{S_X(y)}f(x,y)dx=\int_0^y 2dy=2y,\quad 0\le y\le 1\\
E(X)&=\int_{S_X}xf_X(x)dx=\int_0^1 x\,2(1-x)dx=\frac{1}{3}\\
E(Y)&=\int_{S_Y}yf_Y(y)dy=\int_0^1 2y^2dy=\frac{2}{3}.
\end{aligned}
$$


Q2:

$$
\begin{aligned}
h(y|x)&=\frac{f(x,y)}{f_X(x)}=\frac{1}{1-x},\quad 0\le x\le y\le 1.\\
E(Y|X=x)&=\int_{S_Y(x)}yh(y|x)dy=\int_x^1 y\frac{1}{1-x}dy\\
&=\frac{1}{2(1-x)}(1-x^2)=\frac{1}{2}(1+x).\\
Var(Y|X=x)&=\int_{S_Y(x)}\left[y-\frac{1}{2}(1+x)\right]^2h(y|x)dy\\
&=\int_x^1\frac{1}{1-x}\left[y-\frac{1}{2}(1+x)\right]^2dy\\
&=\left.\frac{1}{3}\frac{1}{1-x}\left[y-\frac{1}{2}(1+x)\right]^3\right|_x^1
=\frac{1}{12}(1-x)^2.
\end{aligned}
$$


Q3:

$$
P\left(\frac{3}{4}\le Y\le \frac{7}{8}\mid X=\frac{1}{4}\right)
=\int_{3/4}^{7/8}h\left(y\mid \frac{1}{4}\right)dy
=\int_{3/4}^{7/8}\frac{1}{1-\frac{1}{4}}dy
=\frac{4}{3}\left(\frac{7}{8}-\frac{3}{4}\right)=\frac{1}{6}
$$


# Lecture 18


### Review of Last Lecture

Key concepts and/or techniques:

Let X and Y be two continuous random variables and $(X,Y)$ be a pair of RVs with their range denoted by $S\subseteq R^2$. Then $(X,Y)$ or X and Y is said to be a bivariate continuous RV.

[Road map]

To study the bivariate continuous random variable

| discrete RV | $\to$ | continuous RV | Mathematical expectations |
|---|---|---|---|
| pmf | $\to$ | pdf | mean |
| joint pmf | $\to$ | joint pdf | variance |
| marginal pmf | $\to$ | marginal pdf | covariance |
| conditional pmf | $\to$ | conditional pdf | correlation coefficient |


[Marginal pdf]

The marginal pdf of X and Y are:

$$
f_X(x)=\int_{S_Y(x)}f(x,y)dy:S_X\to(0,\infty)
$$

$$
S_Y(x)=\{y\mid (x,y)\in S\}\text{ for }x\in S_X
$$

$$
f_Y(y)=\int_{S_X(y)}f(x,y)dx:S_Y\to(0,\infty)
$$

$$
S_X(y)=\{x\mid (x,y)\in S\}\text{ for }y\in S_Y
$$

[Covariance and Correlation Coefficient]

Let $g(X,Y)$ be a function of X and Y, whose joint pdf $f(x,y):S\to[0,\infty)$. Then

$$
E[g(X,Y)]=\iint_S g(x,y)f(x,y)dxdy
$$

1. covariance Cov(X, Y )
2. correlation coefficient $\rho(X, Y )$

[Independent Variables]

Two continuous RVs X and Y are independent if

$$
f(x,y)=f_X(x)f_Y(y),\quad x\in S_X,\quad y\in S_Y
$$


[Conditional pdf and Conditional Expectation]

The conditional pdf, mean, and variance of Y, given that X = x are

$$
h(y|x)=\frac{f(x,y)}{f_X(x)}
$$

for $f_X(x)>0$, $y\in S_Y(x)$

$$
P(Y\in A|X=x)=\int_{y\in A}h(y|x)dy,\quad A\subseteq S_Y(x)
$$

$$
E(Y|X=x)=\int_{S_Y(x)}yh(y|x)dy
$$

$$
\begin{aligned}
Var(Y|X=x)
&= E\{[Y-E(Y|X=x)]^2|X = x\} \\
&= \int_{S_Y(x)}[y-E(Y|X=x)]^2h(y|x)dy \\
&= E[Y^2|X=x]-[E(Y|X=x)]^2 \\
\end{aligned}
$$


## Section 4.5 Bivariate Normal Distribution


### Description of Bivariate Normal Distribution

When observed your grade points from high school and from the first year in college, the relative frequency takes the bell-shaped surface in 3D space.


### Pdf of Bivariate Normal Distribution

Pdf of Bivariate Normal Distribution

Let X and Y be 2 continuous RVs and have the joint pdf

$$
f(x,y)=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[-\frac{1}{2}q(x,y)\right],\quad x\in R,\quad y\in R,
$$

$$
q(x,y)=\frac{1}{1-\rho^2}\left[
\left(\frac{x-\mu_X}{\sigma_X}\right)^2
-2\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\left(\frac{y-\mu_Y}{\sigma_Y}\right)
+\left(\frac{y-\mu_Y}{\sigma_Y}\right)^2
\right]\ge 0
$$

where $\mu_X,\mu_Y\in R$, $\sigma_X,\sigma_Y>0$ and $|\rho|<1$. Then X and Y are said to be bivariate normally distributed.

Key components: Scaled exponential function with a quadratic and negative function as its exponent.


### Properties of Bivariate Normal Distribution

1. Marginal pdf of X and Y are normal with

$$
X\sim N(\mu_X,\sigma_X^2),\quad Y\sim N(\mu_Y,\sigma_Y^2)
$$

2. Conditional pdf of X given that Y = y is normal with mean

$$
\mu_X+\frac{\sigma_X}{\sigma_Y}\rho(y-\mu_Y)
$$

and variance $(1-\rho^2)\sigma_X^2$ i.e.,

$$
X|Y=y\sim N\left(\mu_X+\frac{\sigma_X}{\sigma_Y}\rho(y-\mu_Y),(1-\rho^2)\sigma_X^2\right)
$$

Moreover,

$$
Y|X=x\sim N\left(\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho(x-\mu_X),(1-\rho^2)\sigma_Y^2\right)
$$


### Proof of the Two Properties

First, recall that

$$
f_X(x)=\int_{-\infty}^{\infty}f(x,y)dy.
$$

Clearly, it is equivalent to prove that

$$
f_X(x)=\frac{1}{\sqrt{2\pi}\sigma_X}\exp\left[-\frac{1}{2}\left(\frac{x-\mu_X}{\sigma_X}\right)^2\right].
$$

To this goal, we arrange $f(x,y)$ as follows:

$$
\begin{aligned}
f(x,y)
&=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\times\\
&\quad \exp\left\{-\frac{1}{2(1-\rho^2)}
\left[\left(\frac{y-\mu_Y}{\sigma_Y}\right)-\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\right]^2
-\frac{1}{2}\left(\frac{x-\mu_X}{\sigma_X}\right)^2\right\}\\
&=\frac{1}{\sqrt{2\pi}\sigma_X}\exp\left[-\frac{1}{2}\left(\frac{x-\mu_X}{\sigma_X}\right)^2\right]\times h(y|x)
\end{aligned}
$$


$$
\begin{aligned}
h(y|x)
&=\frac{1}{\sqrt{2\pi}\sigma_Y\sqrt{1-\rho^2}}
\exp\left\{-\frac{1}{2(1-\rho^2)}
\left[\left(\frac{y-\mu_Y}{\sigma_Y}\right)-\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\right]^2\right\}\\
&=\frac{1}{\sqrt{2\pi}\sqrt{(1-\rho^2)\sigma_Y^2}}
\exp\left\{-\frac{1}{2}
\left[\frac{y-\left[\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X)\right]}{\sqrt{(1-\rho^2)\sigma_Y^2}}\right]^2\right\}
\end{aligned}
$$

Clearly, to complete the proof, we only need to show that

$$
\int_{-\infty}^{\infty}h(y|x)dy=1
$$

which is true because $h(y|x)$ is the probability density function of $N\left(\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho(x-\mu_X),(1-\rho^2)\sigma_Y^2\right)$. Actually, $h(y|x)$ is the conditional probability density function of Y given X = x because

$$
h(y|x)=\frac{f(x,y)}{f_X(x)}.
$$


### Example 1, page 165

**Question:**

Observe a group of college students. Let X and Y denote their grades in high school and in the 1st year in college, respectively, have a bivariate normal distribution with

$$
\mu_X=2.9,\quad \mu_Y=2.4,\quad \sigma_X=0.4,\quad \sigma_Y=0.5\quad \text{and}\quad \rho=0.8
$$

Find $P(2.1<Y<3.3)$ and $P(2.1<Y<3.3|X=3.2)$.

Since $Y\sim N(\mu_Y,\sigma_Y^2)=N(2.4,0.5^2)$, then

$$
P(2.1<Y<3.3)
=P\left(\frac{2.1-2.4}{0.5}<\frac{Y-2.4}{0.5}<\frac{3.3-2.4}{0.5}\right)
=\Phi(1.8)-\Phi(-0.6)=0.69
$$


Note that

$$
Y|X=x\sim N\left(\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho(x-\mu_X),(1-\rho^2)\sigma_Y^2\right)
$$

Let X = 3.2. Then $Y|X=3.2\sim N(2.7,0.3^2)$

$$
P(2.1<Y<3.3|X=3.2)
=P\left(\frac{2.1-2.7}{0.3}<\frac{Y-2.7}{0.3}<\frac{3.3-2.7}{0.3}\mid X=3.2\right)
=\Phi(2)-\Phi(-2)=0.95
$$


### Properties of Bivariate Normal Distribution

3. Independence $\Leftrightarrow$ Uncorrelation

- prove that $\rho$ is indeed the correlation coefficient of X and Y, that is,

$$
Cov(X,Y)=\rho\sqrt{Var(X)}\sqrt{Var(Y)}=\rho\sigma_X\sigma_Y
$$

- Uncorrelation means $\rho=0\Rightarrow f(x,y)=f_X(x)f_Y(y)$ means independence

### E(XY ) through Conditional pdf and Marginal pdf

Calculate E(XY ) through the conditional and marginal pdf.

$$
\begin{aligned}
E(XY)
&=\iint_S xyf(x,y)\,dxdy\\
&=\int_{S_X}x\int_{S_Y(x)}yf(x,y)\,dydx\\
&=\int_{S_X}x\underbrace{\int_{S_Y(x)}yh(y|x)\,dy}_{\text{conditional expectation of }Y|X=x}f_X(x)\,dx\\
&=\int_{S_X}xE(Y|X=x)f_X(x)\,dx\\
&=E(XE(Y|X))
\end{aligned}
$$

- With h(y|x), E(Y |X = x) can be computed.
- With E(Y |X = x) and $f_X(x)$, E(XY ) can be computed.
- E(Y |X) is a RV whose numerical outcome is E(Y |X = x)

### Covariance for bivariate Gaussian RV

$$
Cov(X,Y)=E(XY)-E(X)E(Y)
$$

We only need to consider how to calculate E(XY) through the conditional pdf and the marginal pdf.

$$
\begin{aligned}
E(XY)
&=\int_{S_X}xE(Y|X=x)f_X(x)dx\\
&=\int_{S_X}x\left(\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho(x-\mu_X)\right)f_X(x)dx\\
&=E(X)\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho E(X^2)-\frac{\sigma_Y}{\sigma_X}\rho\mu_XE(X)\\
&=\mu_X\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho(\sigma_X^2+\mu_X^2)-\frac{\sigma_Y}{\sigma_X}\rho\mu_X^2\\
&=\mu_X\mu_Y+\rho\sigma_X\sigma_Y.
\end{aligned}
$$

This implies $Cov(X,Y)=\rho\sigma_X\sigma_Y$ and $\rho(X,Y)=\rho$.


### Geometrical interpretation, page 166

Let $z=f(x,y)$ and draw it in $x-y-z$ 3-dimensional space


Let $z=f(x,y)$ and draw it in $x-y-z$ 3-dimensional space

1. Consider $z=f(x_0,y)=f_X(x_0)h(y|x_0)$
- the intersection of the surface $z=f(x,y)$ with the plane $x=x_0$, which is parallel to the yz-plane
- a bell-shaped curve and has the shape of a normal pdf

Let $z=f(x,y)$ and draw it in $x-y-z$ 3-dimensional space

2. Consider $z=f(x,y_0)=f_Y(y_0)g(x|y_0)$
- the intersection of the surface $z=f(x,y)$ with the plane $y=y_0$, which is parallel to the xz-plane
- a bell-shaped curve and has the shape of a normal pdf

### Geometrical interpretation , page 166

3. Consider $z_0=f(x,y)$ with

$$
0<z_0<\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}
$$

- the intersection of the surface $z=f(x,y)$ with the plane $z=z_0$, which is parallel to the xy-plane
- an ellipse

$$
\exp\left[-\frac{1}{2}q(x,y)\right]=z_0\cdot 2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}
$$

Taking logarithm yields

$$
\begin{aligned}
&\left(\frac{x-\mu_X}{\sigma_X}\right)^2
-2\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\left(\frac{y-\mu_Y}{\sigma_Y}\right)
+\left(\frac{y-\mu_Y}{\sigma_Y}\right)^2\\
&=-2(1-\rho^2)\ln\left(z_0 2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}\right) \\
\end{aligned}
$$

which corresponds to an ellipse.

We can draw these ellipses for different $z_0$ on the xy-plane, which are called level curves or contours.


### Example 1, revisited

Observe a group of college students. Let X and Y denote their grades in high school and in the 1st year in college, respectively, have a bivariate normal distribution with

$$
\mu_X=2.9,\quad \mu_Y=2.4,\quad \sigma_X=0.4,\quad \sigma_Y=0.5
$$

and

- $\rho=0.9$
- $\rho=-0.9$
- $\rho=-0.999$
- $\rho=-0.999$
- $\rho=0$

We draw random numbers from the bivariate normal distribution, and show the relation between the patterns of the random numbers and the value of the correlation coefficient.

- $\rho=0.9$

- $\rho=-0.9$

- $\rho=0.999$

- $\rho=-0.999$

- $\rho=0$

## Chapter 5. Distribution of Functions of Random Variables

Section 5.1 Function of one random variable


### Function of One Random Variable

**Question:**

Let X be a RV of either discrete or continuous type. Consider a function of X, say $Y=u(X)$. Then Y is also a RV and has its pmf or pdf.

How to compute the pmf or pdf of Y?

In what follows, we consider the case where $Y=u(X)$ is a one-to-one mapping.


### Discrete case

**Question:**

Let X be a discrete RV with pmf $f(x):S_X\to(0,1]$, and $Y=u(X)$ be a one-to-one mapping with inverse $X=v(Y)$.

Our goal is to calculate the pmf of Y, say $g(y)$. Then the pmf of Y, denoted by $g(y):S_Y\to(0,1]$ is

- $S_Y=\{y\mid y=u(x),\ x\in S_X\}$
- for any $y\in S_Y$,

$$
g(y)=P(Y=y)=P(u(X)=y)=P(X=v(y)),
$$

Since $P(X=x)=f(x)$,

$$
g(y)=f[v(y)]\quad \text{for }y\in S_Y
$$


### Example 1, page 177

**Question:**

Let X have a Poisson distribution with $\lambda=4$ and its pmf takes the form of

$$
f(x)=\frac{4^xe^{-4}}{x!},\quad x=0,1,2,\cdots
$$

If $Y=\sqrt{X}$, what is the pmf $g(y)$ of Y?

$$
S_Y=\{0,1,\sqrt{2},\sqrt{3},\cdots\}
$$

and then

$$
Y=u(X)=\sqrt{X}\Rightarrow X=v(Y)=Y^2
$$

$$
g(y)=P(Y=y)=P(\sqrt{X}=y)=P(X=y^2)=f(y^2)=\frac{4^{y^2}e^{-4}}{(y^2)!},\quad y=0,1,\sqrt{2},\sqrt{3},\cdots
$$


### Continuous Case: the idea

**Question:**

Let X be a continuous RV with pdf $f(x):[c_1,c_2]\to[0,\infty)$ and $Y=u(X)$ is a function of X.

Our goal is to calculate the pdf of Y, say $g(y)$.

For a continuous RV X, recall the relation between a pdf $f(x)$ and its corresponding cdf $F(x)$:

$$
F(x)=\int_{-\infty}^{x}f(t)dt\Rightarrow F'(x)=\frac{dF(x)}{dx}=f(x)
$$

where F(x) is differentiable.


### Continuous Case: Case 1

- Case 1: $Y=u(X)$ is continuous, strictly increasing, has inverse function $X=v(Y)$, whose derivative $\frac{dv(y)}{dy}$ exists.

1. Determine the cdf of Y, $G(y)$, $y\in S_Y$.

We first find the sample space of Y, $S_Y$. Since $Y=u(X)$ is continuous and increasing, $S_Y=[d_1,d_2]$ with $d_1=u(c_1)$ and $d_2=u(c_2)$.

$$
G(y)=P(Y\le y)=P(u(X)\le y)=P(X\le v(y))=F(v(y))
$$


2. Determine the pdf of Y, $g(y)$, $y\in S_Y$.

$$
g(y)=G'(y)=\frac{dG(y)}{dy}=F'(v(y))v'(y)=f(v(y))v'(y)=f(v(y))\frac{dv(y)}{dy},\quad y\in S_Y
$$


### Continuous Case: Case 2

- Case 2: $Y=u(X)$ is continuous, strictly decreasing and has inverse function $X=v(Y)$, whose derivative $\frac{dv(y)}{dy}$ exists.

1. Determine the cdf of Y, $G(y)$, $y\in S_Y$.

We first find the sample space of Y, $S_Y$. Since $Y=u(X)$ is continuous and strictly decreasing $S_Y=[d_2,d_1]$ with $d_1=u(c_1)$ and $d_2=u(c_2)$.

$$
G(y)=P(Y\le y)=P(u(X)\le y)=P(X\ge v(y))=1-P(X\le v(y))=1-F(v(y))
$$


2. Determine the pdf of Y, $g(y)$, $y\in S_Y$.

$$
g(y)=G'(y)=\frac{dG(y)}{dy}=-F'(v(y))v'(y)=-f(v(y))v'(y)=-f(v(y))\frac{dv(y)}{dy}=f(v(y))\left|\frac{dv(y)}{dy}\right|,\quad y\in S_Y
$$

Summary: for both strictly increasing and decreasing cases,

$$
g(y)=f(v(y))\left|\frac{dv(y)}{dy}\right|
$$


# Lecture 19


### Review of Last Lecture

Key concepts and/or techniques:

- bivariate normal distribution and its properties
1. marginal distributions are normal
2. conditional distributions are normal
3. independence $\Leftrightarrow$ Uncorrelation
- find the distribution of the function of RVs, i.e., determine the pmf or pdf of the functions of RVs

**Definition:**

Let X and Y be 2 continuous RVs and have the joint pdf

$$
f(x,y)=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[-\frac{1}{2}q(x,y)\right],\quad x\in R,\quad y\in R,
$$

$$
q(x,y)=\frac{1}{1-\rho^2}\left[
\left(\frac{x-\mu_X}{\sigma_X}\right)^2
-2\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\left(\frac{y-\mu_Y}{\sigma_Y}\right)
+\left(\frac{y-\mu_Y}{\sigma_Y}\right)^2
\right]\ge 0
$$

where $\mu_X,\mu_Y\in R$, $\sigma_X,\sigma_Y>0$ and $|\rho|<1$. Then X and Y are said to be bivariate normally distributed.

Key components: Scaled exponential function with a quadratic and negative function as its exponent.


1. Marginal distributions are normal:

$$
X\sim N(\mu_X,\sigma_X^2),\quad Y\sim N(\mu_Y,\sigma_Y^2)
$$

2. Conditional distributions are normal:

$$
X|Y=y\sim N\left(\mu_X+\frac{\sigma_X}{\sigma_Y}\rho(y-\mu_Y),(1-\rho^2)\sigma_X^2\right)
$$

$$
Y|X=x\sim N\left(\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho(x-\mu_X),(1-\rho^2)\sigma_Y^2\right)
$$

3. Independence $\Leftrightarrow$ Uncorrelation

[Function of One Random Variable]

Let X be a RV of either discrete or continuous type with its pmf or pdf denoted by $f(x)$. Consider a function of X, say $Y=u(X)$. Then Y is also a RV and has its pmf or pdf.

How to compute the pmf or pdf of Y?

In what follows, we consider the case where $Y=u(X)$ is a one-to-one mapping.


1. For discrete RV, when $Y=u(X)$ be a one-to-one mapping with inverse $X=v(Y)$. Then the pmf of Y is

$$
g(y)=f[v(y)]\quad \text{for }y\in S_Y
$$

2. For continuous RV, when $Y=u(X)$ is continuous, strictly decreasing or increasing and has inverse function $X=v(Y)$, whose derivative $\frac{dv(y)}{dy}$ exists, the pdf of Y, denoted by $g(y)$,

$$
g(y)=f(v(y))\left|\frac{dv(y)}{dy}\right|
$$


### Example 2, page 174

Let X have the pdf

$$
f(x)=3(1-x)^2,\quad 0<x<1.
$$

Consider $Y=(1-X)^3$ and calculate the pdf of Y, $g(y)$.


$$
Y=u(X)=(1-X)^3
$$

$\to$ continuous, strictly decreasing

$$
\text{Inverse function}\quad \to\quad X=v(Y)=1-Y^{1/3}
$$

1. The sample space of Y is $S_Y=(0,1)$, since $0<x<1$.
2.

$$
\begin{aligned}
g(y)&=f(v(y))\left|\frac{dv(y)}{dy}\right|,
\quad \text{where}\quad \frac{dv(y)}{dy}=-\frac{1}{3}y^{-2/3}\\
&=3\left(1-(1-y^{1/3})\right)^2\left|-\frac{1}{3}y^{-2/3}\right|\\
&=1,\quad 0<y<1.
\end{aligned}
$$

$$
Y\sim U(0,1)
$$


### Theorem 5.1-1, page 175

Given a random distribution, it is possible to construct a RV such that this RV has the given random distribution.

**Theorem 5.1-1 [Random Number Generator]:**

Let $Y\sim U(0,1)$ and $F(x):(a,b)\to[0,1]$, where a could be $-\infty$ and b could be $\infty$, have the properties of the cdf of a continuous RV, such that $F(a)=0$, $F(b)=1$ and is strictly increasing. Then $X=F^{-1}(Y)$ is continuous RV with cdf $F(x)$.


Proof: Idea — we need to show $P(X\le x)=F(x)$

$$
P(X\le x)=P(F^{-1}(Y)\le x)=P(Y\le F(x))
$$

$$
\text{since }\{y\mid F^{-1}(y)\le x\}=\{y\mid y\le F(x)\}.
$$

Note that $Y\sim U(0,1)\Rightarrow P(Y\le y)$

$$
P(Y\le y)=\int_0^y 1dz=y,\quad 0<y<1
$$

Therefore,

$$
P(X\le x)=P(Y\le F(x))=F(x)
$$


### Remarks

Theorem 5.1-1 can be used to construct a random number generator for distributions with strictly increasing cdf based on the random generator for a uniform distribution.

Random number generator

1. Generate a random number y from U(0, 1)
2. Take $x=F^{-1}(y)$

Then x is a random number generated from the distribution or RV with cdf $F(x)$.


### Example 3

**Question:**

Assume that we know how to generate a random number from $Y\sim U(0,1)$.

- Can we generate a random number from the exponential distribution with parameter $\theta,$ whose pdf is given by
$$
f(x)=\frac{1}{\theta}e^{-x/\theta},\quad x\ge 0
$$

- Can we run computer simulation to collect the waiting time until the first customer that arrives at a cinema or a hospital?

The cdf of X is

$$
F(x)=P(X\le x)=\int_0^x \frac{1}{\theta}e^{-t/\theta}dt=1-e^{-x/\theta},\quad x\ge 0,
$$

which is strictly increasing.

1. If we know how to generate a random number from
$Y\sim U(0, 1),$ say the random number generated is y.

2. Then $x=F^{-1}(y)$ is the random number generated from the exponential distribution with $\theta$, where

$$
x=F^{-1}(y)=-\theta\ln(1-y),\quad y\in(0,1)
$$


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


The histogram of 10000 random numbers x for exponential distribution with $\theta=4$


Matlab script for the random number generator: figure(1); y=rand(10000,1); % generate 10000 random number y from U(0,1) histogram(y,’normalization’,’pdf’) % draw the histogram of 10000 y hold on; plot(0:0.01:1,ones(1,length(0:0.01:1)),’r’, ’linewidth’,2) % plot the true pdf of U(0,1) grid on; legend(’histogram’, ’true pdf’) figure(2); theta=4; x=-theta*log(1-y); % generate 10000 random number x histogram(x,’normalization’,’pdf’) % draw the histogram of 10000 x hold on; plot(0:0.01:25,exp(-(0:0.01:25)/theta)/theta,’r’, ’linewidth’,2) % plot the true pdf of exponential distribution with theta=4 grid on;


### Theorem 5.1-2, page 176

[Theorem 5.1-2] Suppose that X is a continuous RV with $S_X=(a,b)$, and moreover, its cdf $F(x)$ is strictly increasing. Then the RV Y, defined by $Y=F(X)$, has a uniform distribution, that is, $Y\sim U(0,1)$.


Proof: Since F(a) = 0, F(b) = 1 and F(x) is strictly increasing,

$$
Y=F(X)\quad \text{with the range }S_Y=[0,1].
$$

Consider the cdf of Y:

$$
P(Y\le y)=P(F(X)\le y),\quad y\in[0,1]
$$


Since F(x) is strictly increasing, $\{F(X)\le y\}\Leftrightarrow\{X\le F^{-1}(y)\}$.

$$
P(Y\le y)=P(F(X)\le y)=P(X\le F^{-1}(y)),\quad 0\le y\le 1.
$$

Since $P(X\le x)=F(x)$, we have

$$
P(Y\le y)=F(F^{-1}(y))=y,\quad 0\le y\le 1\to \text{cdf of }U(0,1)
$$


### Example 2, page 174, continued

Let X have the pdf

$$
f(x)=3(1-x)^2,\quad 0<x<1
$$

Consider $Y=(1-X)^3$ and then $Y\sim U(0,1)$.

The result can be obtained from Theorem 5.1-2. Since

$$
F(x)=1-(1-x)^3
$$

is strictly increasing, then

$$
F(X)=1-(1-X)^3\sim U(0,1)
$$

which implies $(1-X)^3=[1-F(X)]\sim U(0,1)$.


### The case: Y = u(X) not one-to-one

[Function of One Random Variable]

Let X be a RV of either discrete or continuous type with its pmf or pdf denoted by $f(x)$. Consider a function of X, say $Y=u(X)$. Then Y is also a RV and has its pmf or pdf.

How to compute the pmf or pdf of Y?

When $Y=u(X)$ is not one-to-one, there is no general result.


### Example 4

**Question:**

Assume that X is a continuous RV with pdf

$$
f(x)=\frac{1}{\pi(1+x^2)},\quad x\in(-\infty,\infty)
$$

Let $Y=X^2$. Find the pdf of Y.

Clearly, $S_Y=[0,\infty)$. Let the cdf of Y be $G(y)$. Then

$$
G(y)=P(Y\le y),\quad y\in[0,\infty)
=P(X^2\le y)
=P(-\sqrt{y}\le X\le \sqrt{y})
=\int_{-\sqrt{y}}^{\sqrt{y}}f(x)dx
$$

$$
G(y)=\int_{-\sqrt{y}}^{\sqrt{y}}\frac{1}{\pi(1+x^2)}dx
=2\int_0^{\sqrt{y}}\frac{1}{\pi(1+x^2)}dx
$$

$$
\Rightarrow g(y)=G'(y)=\frac{2}{\pi(1+y)}\times\frac{1}{2}\times\frac{1}{\sqrt{y}}
=\frac{1}{\pi(1+y)\sqrt{y}}
$$


# Lecture 20:


### Review of Last Lecture

Key concepts and/or techniques:

[Function of One Random Variable]

Let X be a RV of either discrete or continuous type with its pmf or pdf denoted by $f(x)$. Consider a function of X, say $Y=u(X)$. Then Y is also a RV and has its pmf or pdf.

How to compute the pmf or pdf of Y?

1. Y = u(X) is one-to-one
2. Random number generator: let $Y\sim U(0,1)$, $F(x)$ is a strictly increasing cdf of a continuous random distribution and then

$$
X=F^{-1}(Y)
$$

is a continuous RV with $F(x)$ as its cdf.

3. If $Y=u(X)$ is NOT one-to-one, then there are no general results and we can only rely on the definition and properties of pmf or pdf.


[Theorem: Random Number Generator]

Let $Y\sim U(0,1)$ and $F(x):(a,b)\to[0,1]$, where a could be $-\infty$ and b could be $\infty$, have the properties of the cdf of a continuous RV, such that $F(a)=0$, $F(b)=1$ and is strictly increasing. Then $X=F^{-1}(Y)$ is a continuous RV with cdf $F(x)$.

[Algorithm: Random number generator from a random distribution with strictly increasing cdf $F(x)$]

1. Generate a random number y from U(0, 1)
2. Take $x=F^{-1}(y)$

Then x is a random number generated from the continuous RV with cdf $F(x)$.


Histogram for continuous distribution

The simplest form of a histogram is constructed as follows

1. divide (or ”bin”) the sample space of the distribution into a
sequence of adjacent, non-overlapping and equally spaced subintervals.

2. treat each subinterval as an event, then count how many
observed numerical outcomes fall into each subinterval and calculate the relative frequency

3. draw a rectangle erected over the bin with height equal to the
relative frequency divided by the width of each subinterval. Remark:

- Note that the area of the histogram is equal to 1, thus histogram gives an approximation of the probability density function of the underlying random variable.

## Section 5.3 Multivariate RV


### Motivation

Random Experiment: Any procedure that can be repeated infinitely times and has more than one possible outcomes.

Performing a random experiment one time, the outcome may contain

- a scalar $\to$ univariate RV: $X$, $f(x)$, pmf or pdf
- a pair of two scalars $\to$ bivariate RV: $(X,Y)$, $f(x,y)$, pmf or pdf
- a tuple of several scalars $\to$ multivariate RV: $(X_1,X_2,\cdots,X_n)$
- the corresponding joint pmf or pdf $f(x_1,x_2,\cdots,x_n)$


### Joint pmf or pdf for multivariate RV

- Discrete type: $X_1,X_2,\cdots,X_n$ are all discrete

joint pmf $f(x_1,\cdots,x_n):S\to(0,1]$

1. $f(x_1,\cdots,x_n)>0$, $(x_1,\cdots,x_n)\in S$

2. $\sum_{x_1,\cdots,x_n\in S}f(x_1,\cdots,x_n)=1$

3. $P((X_1,\cdots,X_n)\in A)=\sum_{(x_1,\cdots,x_n)\in A}f(x_1,\cdots,x_n)$

- Continuous type: $X_1,X_2,\cdots,X_n$ are all continuous

joint pdf $f(x_1,\cdots,x_n):S\to(0,\infty)$

1. $f(x_1,\cdots,x_n)>0$, $(x_1,\cdots,x_n)\in S$

2. $\int_S f(x_1,\cdots,x_n)dx_1\cdots dx_n=1$

3. $P((X_1,\cdots,X_n)\in A)=\int_A f(x_1,\cdots,x_n)dx_1\cdots dx_n$


### Derivation of Joint pmf or pdf

A critical problem is how to derive the joint pmf or pdf of multivariate RVs. However, there is no general solution. Only in some special cases, it is easy to derive the joint pmf of pdf of multivariable RVs.

Note that the multivariate RVs arise in many different ways.

For example, we can perform a random experiment n times and let $X_i$, $i=1,\cdots,n$ denote the RV for the ith repetition of the random experiment. Then $(X_1,\cdots,X_n)$ is a multivariate RV.

If the n repetitions of the random experiment are independent then the joint pmf or pdf is easy to derive.


### Example 1, page 188

Roll a fair die twice. Let $X_1$ denote the point of the first roll and $X_2$ the point of the second roll.

For $X_1=x_1$, its pmf

$$
f_{X_1}(x_1)=P(X_1=x_1)=\frac{1}{6},\quad x_1=1,2,3,4,5,6.
$$

For $X_2=x_2$, its pmf

$$
f_{X_2}(x_2)=P(X_2=x_2)=\frac{1}{6},\quad x_2=1,2,3,4,5,6.
$$


Assume that the two rolls are independent, then $X_1$ and $X_2$ are independent, and thus for $X_1=x_1$, $X_2=x_2$, the joint pmf of $X_1$ and $X_2$,

$$
f(x_1,x_2)=P(X_1=x_1,X_2=x_2)=P(X_1=x_1)P(X_2=x_2)=f_{X_1}(x_1)\cdot f_{X_2}(x_2)
$$


### n Independent RVs

**Definition:**

The n RVs $X_1,\cdots,X_n$ are said to be (mutually) independent if

$$
f(x_1,\cdots,x_n)=f_{X_1}(x_1)\cdots f_{X_n}(x_n),
$$

where $f(x_1,\cdots,x_n)$ is the joint pmf or pdf of $X_1,\cdots,X_n$, and $f_{X_i}(x_i)$ is the marginal pmf or pdf of $X_i$, $i=1,\cdots,n$. A necessary condition for the independence of the n RVs $X_1,\cdots,X_n$ is

$$
S=S_{X_1}\times \cdots\times S_{X_n}.
$$

Remark: If $X_1,\cdots,X_n$ are independent, then any pair of them, any triple of them, $\cdots$, any $(n-1)$ of them are also independent.


### Random Sample of Size n From a Common

Distribution

**Definition:**

Independently and identically distributed (i.i.d.) RVs $X_1,X_2,\cdots,X_n$, are also called random sample of size n from a common distribution. In this case,

$$
f(x_1,\cdots,x_n)=f_X(x_1)\cdots f_X(x_n)
$$

where $f_X(x)$ is the pmf or pdf of the common random distribution.


### Example 2, page 190

**Question:**

Let $X_1,X_2,X_3$ be a random sample of size 3 from a distribution with pdf

$$
f(x)=e^{-x},\quad x\in(0,\infty)
$$

Q1: Derive the joint pdf of $X_1,X_2$ and $X_3$?

Q2: $P(0<X_1<1,\ 2<X_2<4,\ 3<X_3<7)$?


Q1: Derive the joint pdf of $X_1,X_2$ and $X_3$?

$$
g(x_1,x_2,x_3)=f(x_1)f(x_2)f(x_3)=e^{-x_1-x_2-x_3},\quad x_i\in(0,\infty),\quad i=1,2,3.
$$


Q2: $P(0<X_1<1,\ 2<X_2<4,\ 3<X_3<7)$?

$$
P(0<X_1<1,\ 2<X_2<4,\ 3<X_3<7)
=P(0<X_1<1)P(2<X_2<4)P(3<X_3<7)
=\int_0^1 e^{-x_1}dx_1\cdot\int_2^4 e^{-x_2}dx_2\cdot\int_3^7 e^{-x_3}dx_3
$$

Calculation would be much more complicated if otherwise.


### Mathematical Expectation

Let $X_1,X_2,\cdots,X_n$ be multivariate RVs and have the joint pmf or pdf given by $f(x_1,x_2,\cdots,x_n)$, $(x_1,\cdots,x_n)\in S$. For a function $u(X_1,X_2,\cdots,X_n)$, its mathematical expectation is

$$
E[u(X_1,X_2,\cdots,X_n)]
=
\begin{cases}
\sum_{(x_1,\cdots,x_n)\in S}u(x_1,\cdots,x_n)\cdot f(x_1,\cdots,x_n), & \text{discrete RVs}\\
\int_S u(x_1,\cdots,x_n)f(x_1,\cdots,x_n)dx_1\cdots dx_n, & \text{continuous RV}
\end{cases}
$$

Note: Mathematical Expectation is a linear operator.


In the case where $X_1,\cdots,X_n$ are independent,

$$
f(x_1,\cdots,x_n)=f_{X_1}(x_1)\cdots f_{X_n}(x_n),\quad S=S_{X_1}\times \cdots\times S_{X_n}.
$$

$$
E[u(X_1,X_2,\cdots,X_n)]
=
\begin{cases}
\sum_{x_1\in S_{X_1}}\cdots\sum_{x_n\in S_{X_n}}u(x_1,\cdots,x_n)\cdot f_{X_1}(x_1)\cdots f_{X_n}(x_n), & \text{discrete}\\
\int_{S_{X_1}}\cdots\int_{S_{X_n}}u(x_1,\cdots,x_n)\cdot f_{X_1}(x_1)\cdots f_{X_n}(x_n)dx_1\cdots dx_n, & \text{continuous}
\end{cases}
$$


### Theorem 5.3-1, page 191

[Theorem 5.3-1, page 191] Assume that $X_1,X_2,\cdots,X_n$ are independent RVs and
$$
Y=u_1(X_1)u_2(X_2)\cdots u_n(X_n)
$$

If $E[u_i(X_i)]$, $i=1,\cdots,n$ exist, then

$$
E[Y]=E[u_1(X_1)u_2(X_2)\cdots u_n(X_n)]
=E[u_1(X_1)]E[u_2(X_2)]\cdots E[u_n(X_n)]
$$

Remark: This is an extension of the result that when X and Y are independent, $E(XY)=E(X)E(Y)$.


### Proof Theorem 5.3-1, page 191

$X_1,X_2,\cdots,X_n$ are independent

$$
\Rightarrow
\begin{cases}
f(x_1,\cdots,x_n)=f_{X_1}(x_1)\cdots f_{X_n}(x_n)\\
S=S_{X_1}\times\cdots\times S_{X_n}
\end{cases}
$$

where $f(x_1,\cdots,x_n)$ is the joint pmf, $f_{X_i}(x_i)$ is the marginal pmf or pdf of $X_i$, $i=1,\cdots,n$.


### Proof of Theorem 5.3-1, page 191

We only consider the discrete case. (The continuous case is left as an exercise)

$$
\begin{aligned}
E[u_1(X_1)\cdots u_n(X_n)]
&=\sum_{(x_1,x_2,\cdots,x_n)\in S}u_1(x_1)u_2(x_2)\cdots u_n(x_n)f(x_1,x_2,\cdots,x_n)\\
&=\sum_{x_1\in S_{X_1}}\sum_{x_2\in S_{X_2}}\cdots\sum_{x_n\in S_{X_n}}u_1(x_1)u_2(x_2)\cdots u_n(x_n)f_{X_1}(x_1)f_{X_2}(x_2)\cdots f_{X_n}(x_n)\\
&=\sum_{x_1\in S_{X_1}}u_1(x_1)f_{X_1}(x_1)
\sum_{x_2\in S_{X_2}}u_2(x_2)f_{X_2}(x_2)\cdots
\sum_{x_n\in S_{X_n}}u_n(x_n)f_{X_n}(x_n)\\
&=E[u_1(X_1)]\cdot E[u_2(X_2)]\cdots E[u_n(X_n)].
\end{aligned}
$$


### Theorem 5.3-2, page 192

[Theorem 5.3-2, page 192] Assume that $X_1,X_2,\cdots,X_n$ are independent RVs with respective mean $\mu_1,\mu_2,\cdots,\mu_n$ and variances $\sigma_1^2,\sigma_2^2,\cdots,\sigma_n^2$, respectively. Consider $Y=\sum_{i=1}^{n}a_iX_i$, where $a_1,a_2,\cdots,a_n$ are real constants. Then
$$
E(Y)=\sum_{i=1}^{n}a_i\mu_i\quad \text{and}\quad Var(Y)=\sum_{i=1}^{n}a_i^2\sigma_i^2.
$$


### Proof of Theorem 5.3-2, page 192

$$
E(Y)=E\left(\sum_{i=1}^{n}a_iX_i\right)=\sum_{i=1}^{n}a_iE(X_i)=\sum_{i=1}^{n}a_i\mu_i,
$$

by that expectation is a linear operator.

$$
\begin{aligned}
Var(Y)
&=E[(Y-E(Y))^2]\\
&=E\left[\left(\sum_{i=1}^{n}a_iX_i-\sum_{i=1}^{n}a_i\mu_i\right)^2\right]\\
&=E\left[\left(\sum_{i=1}^{n}a_i(X_i-\mu_i)\right)^2\right]\\
&=E\left[\sum_{i=1}^{n}\sum_{j=1}^{n}a_ia_j(X_i-\mu_i)(X_j-\mu_j)\right]\\
&=\sum_{i=1}^{n}\sum_{j=1}^{n}a_ia_jE[(X_i-\mu_i)(X_j-\mu_j)]\\
&=\sum_{i=1}^{n}a_i^2\sigma_i^2.
\end{aligned}
$$


When $i\ne j$, since $X_i$ and $X_j$ are independent

$$
E[(X_i-\mu_i)(X_j-\mu_j)]=0
$$

When $i=j$,

$$
E[(X_i-\mu_i)(X_i-\mu_i)]=\sigma_i^2
$$


# Lecture 21


### Review of Last Lecture

Key concepts and/or techniques:

1. Multivariate RV, $X_1,\cdots,X_n$
2. Independence of $X_1,\cdots,X_n$
3. Random sample of size n, i.e., i.i.d.
4. If $X_1,\cdots,X_n$ are independent, then

$$
E[u_1(X_1)u_2(X_2)\cdots u_n(X_n)]=E[u_1(X_1)]E[u_2(X_2)]\cdots E[u_n(X_n)]
$$

5. If $X_1,\cdots,X_n$ are independent, then

$$
E\left[\sum_{i=1}^{n}a_iX_i\right]=\sum_{i=1}^{n}a_iE[X_i]
$$

$$
Var\left[\sum_{i=1}^{n}a_iX_i\right]=\sum_{i=1}^{n}a_i^2Var[X_i]
$$


- Discrete type: $X_1,X_2,\cdots,X_n$ are all discrete

Joint pmf $f(x_1,\cdots,x_n):S\to(0,1]$

1. $f(x_1,\cdots,x_n)>0$, $(x_1,\cdots,x_n)\in S$

2. $\sum_{x_1,\cdots,x_n\in S}f(x_1,\cdots,x_n)=1$

3. $P((X_1,\cdots,X_n)\in A)=\sum_{(x_1,\cdots,x_n)\in A}f(x_1,\cdots,x_n)$

- Continuous type: $X_1,X_2,\cdots,X_n$ are all continuous

Joint pdf $f(x_1,\cdots,x_n):S\to(0,\infty)$

1. $f(x_1,\cdots,x_n)>0$, $(x_1,\cdots,x_n)\in S$

2. $\int_S f(x_1,\cdots,x_n)dx_1\cdots dx_n=1$

3. $P((X_1,\cdots,X_n)\in A)=\int_A f(x_1,\cdots,x_n)dx_1\cdots dx_n$


[N independent RVs]

The n RVs $X_1,\cdots,X_n$ are said to be (mutually) independent if

$$
f(x_1,\cdots,x_n)=f_{X_1}(x_1)\cdots f_{X_n}(x_n),
$$

where $f(x_1,\cdots,x_n)$ is the joint pmf or pdf of $X_1,\cdots,X_n$, and $f_{X_i}(x_i)$ is the marginal pmf or pdf of $X_i$, $i=1,\cdots,n$. A necessary condition for the independence of the n RVs $X_1,\cdots,X_n$ is

$$
S=S_{X_1}\times\cdots\times S_{X_n}.
$$

Remark: If $X_1,\cdots,X_n$ are independent, then any pair of them, any triple of them, $\cdots$, any $(n-1)$ of them are also independent.


[Theorem 5.3-1, page 191] Assume that $X_1,X_2,\cdots,X_n$ are independent RVs and

$$
Y=u_1(X_1)u_2(X_2)\cdots u_n(X_n)
$$

If $E[u_i(X_i)]$, $i=1,\cdots,n$ exist. Then

$$
E[Y]=E[u_1(X_1)u_2(X_2)\cdots u_n(X_n)]
=E[u_1(X_1)]E[u_2(X_2)]\cdots E[u_n(X_n)]
$$

Remark: This is an extension of the result that when X and Y are independent, $E(XY)=E(X)E(Y)$.


[Theorem 5.3-2, page 192] Assume that $X_1,X_2,\cdots,X_n$ are independent RVs with respective mean $\mu_1,\mu_2,\cdots,\mu_n$ and variances $\sigma_1^2,\sigma_2^2,\cdots,\sigma_n^2$, respectively. Consider $Y=\sum_{i=1}^{n}a_iX_i$, where $a_1,a_2,\cdots,a_n$ are real constants. Then

$$
E(Y)=\sum_{i=1}^{n}a_i\mu_i\quad \text{and}\quad Var(Y)=\sum_{i=1}^{n}a_i^2\sigma_i^2.
$$


### Example 2, page 193

When $X_1,X_2,\cdots,X_n$ are independent and identically distributed RV with mean $\mu$ and variance $\sigma^2$. Consider

$$
\bar X=\sum_{i=1}^{n}\frac{1}{n}X_i.
$$

- $\bar X$ is a function of $X_1,X_2,\cdots,X_n$ and thus a RV.
- $\bar X$ has the following mean and variance:

$$
E(\bar X)=\sum_{i=1}^{n}\frac{1}{n}\mu=\mu,\quad Var(\bar X)=\sum_{i=1}^{n}\left(\frac{1}{n}\right)^2\sigma^2=\frac{\sigma^2}{n}
$$


### Statistic

**Definition:**

Any function of the random sample $X_1,X_2,\cdots,X_n$ that do not have any unknown parameters is called a statistic.

**Definition:**

Let $X_1,X_2,\cdots,X_n$ be independent and identically distributed with mean $\mu$. Then the sample mean is defined as

$$
\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i,
$$

and a statistic and also an estimator of mean $\mu$.

In what follows, we will study the properties of the sample mean $\bar X$.


### Example: Understanding the Sample Mean

Consider the uniform distribution over $\{1,2,3,4,5,6\}$:

1. In theory,

$$
\mu=E(X)=\frac{1+2+3+4+5+6}{6}=3.5
$$

2. In practice, the sample mean $\bar X$ can be used to estimate the mean $\mu=E(X)$ by performing the random experiment of drawing random sample of size n for very large n

Table: Values of Random Samples and Sample Mean for $n=200$

| N | $X_1$ | $X_2$ | $\cdots$ | $X_{199}$ | $X_{200}$ | $\bar X$ |
|---|---:|---:|---|---:|---:|---:|
| 1 | 3 | 5 | $\cdots$ | 2 | 6 | 3.45 |
| 2 | 1 | 4 | $\cdots$ | 5 | 3 | 3.52 |
| $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ |
| 99 | 6 | 2 | $\cdots$ | 4 | 1 | 3.48 |
| 100 | 4 | 3 | $\cdots$ | 6 | 2 | 3.51 |


Consider the uniform distribution over $\{1,2,3,4,5,6\}$:

1. In theory,

$$
\mu=E(X)=\frac{1+2+3+4+5+6}{6}=3.5
$$

2. In practice, the sample mean $\bar X$ can be used to estimate the mean $\mu=E(X)$ by performing the random experiment of drawing random sample of size n for very large n

Table: Values of Random Samples and Sample Mean for $n=2000$

| N | $X_1$ | $X_2$ | $\cdots$ | $X_{1999}$ | $X_{2000}$ | $\bar X$ |
|---|---:|---:|---|---:|---:|---:|
| 1 | 3 | 5 | $\cdots$ | 2 | 4 | 3.512 |
| 2 | 1 | 6 | $\cdots$ | 3 | 5 | 3.498 |
| $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ |
| 99 | 4 | 2 | $\cdots$ | 6 | 1 | 3.505 |
| 100 | 5 | 3 | $\cdots$ | 4 | 2 | 3.501 |


Consider the uniform distribution over $\{1,2,3,4,5,6\}$:

1. In theory,

$$
\mu=E(X)=\frac{1+2+3+4+5+6}{6}=3.5
$$

2. In practice, the sample mean $\bar X$ can be used to estimate the mean $\mu=E(X)$ by performing the random experiment of drawing random sample of size n for very large n


## Section 5.4 Moment generating function technique


### Motivation and Goal

Motivation

Mgf, if exists, uniquely determines the distribution of the RV. Therefore, the distribution of a RV can be equivalently found via its mgf.

Goal

To derive the distribution of functions of multivariate RVs $X_1,\cdots,X_n$ with mgf technique, where the function takes the form of

$$
Y=\sum_{i=1}^{n}a_iX_i
$$


### Example 1, page 195

Example

Let $X_1$ and $X_2$ be independent RVs with uniform distribution on $\{1,2,3,4\}$. Let $Y=X_1+X_2$. What is the distribution of Y, i.e., pmf of Y?


Example

Let $X_1$ and $X_2$ be independent RVs with uniform distribution on $\{1,2,3,4\}$. Let $Y=X_1+X_2$. What is the distribution of Y, i.e., pmf of Y?

$$
M_Y(t)=E(e^{tY})=E[e^{t(X_1+X_2)}]=E[e^{tX_1}e^{tX_2}]
=E(e^{tX_1})\cdot E(e^{tX_2})=M_{X_1}(t)\cdot M_{X_2}(t)
$$

$$
f(x)=\frac{1}{4},\quad x=1,2,3,4
$$

$$
\Rightarrow M_X(t)=E(e^{tX})=\sum_{x=1}^{4}f(x)e^{tx}=\frac{1}{4}\sum_{x=1}^{4}e^{tx}
$$


$$
\begin{aligned}
M_Y(t)&=M_{X_1}(t)\cdot M_{X_2}(t)\\
&=\left(\frac{1}{4}\sum_{x_1=1}^{4}e^{tx_1}\right)
\left(\frac{1}{4}\sum_{x_2=1}^{4}e^{tx_2}\right)\\
&=\frac{1}{16}e^{2t}+\frac{2}{16}e^{3t}+\frac{3}{16}e^{4t}+\frac{4}{16}e^{5t}
+\frac{3}{16}e^{6t}+\frac{2}{16}e^{7t}+\frac{1}{16}e^{8t}\\
&=\sum_{y\in S_Y}e^{ty}g(y)
\end{aligned}
$$

Then the pmf of Y can be derived as follows

$$
S_Y=\{2,3,\cdots,8\}
$$

$$
g(y)=P(Y=y)=\text{the coefficient of }e^{yt},\quad y\in S_Y.
$$


### Theorem 5.4-1, page 196

[Theorem 5.4-1, page 196] If $X_1,X_2,\cdots,X_n$ are independent RVs with respective mgfs $M_{X_i}(t)$, where $|t|<h_i$ for $h_i>0$, $i=1,2,\cdots,n$.
$$
M_Y(t)=\prod_{i=1}^{n}M_{X_i}(a_it)
$$

where $|a_it|<h_i$, $i=1,\cdots,n$.


### Proof of Theorem 5.4-1, page 196

$$
\begin{aligned}
M_Y(t)&=E[e^{tY}]=E\left[e^{t\sum_{i=1}^{n}a_iX_i}\right]\\
&=E[e^{ta_1X_1}e^{ta_2X_2}\cdots e^{ta_nX_n}]\\
&=E[e^{a_1tX_1}]\cdots E[e^{a_ntX_n}]\\
&=\prod_{i=1}^{n}M_{X_i}(a_it)
\end{aligned}
$$

$$
M_{X_i}(t)\text{ is defined for }|t|<h_i,\quad M_{X_i}(a_it)\text{ is defined for }|a_it|<h_i.
$$


### Corollary 5.4-1, page 197

[Corollary 5.4-1, page 197] If $X_1,X_2,\cdots,X_n$ is a random sample of size n from a distribution with mgf $M(t)$, where $|t|<h$, then

(a) The mgf of $Y=\sum_{i=1}^{n}X_i$, is

$$
M_Y(t)=\prod_{i=1}^{n}M(t)=(M(t))^n,\quad |t|<h
$$

(b) The mgf of $\bar X=\sum_{i=1}^{n}\frac{1}{n}X_i$ is

$$
M_{\bar X}(t)=\prod_{i=1}^{n}M\left(\frac{1}{n}t\right)=\left[M\left(\frac{t}{n}\right)\right]^n,\quad \frac{t}{n}<h
$$


### Example 2, page 197

Let $X_1,X_2,\cdots,X_n$ denote the outcome of n Bernoulli trials each with probability of success p. Let $Y=\sum_{i=1}^{n}X_i$, then what is the distribution of Y?

Recall that the mgf of $X_i$, $i=1,2,\cdots,n$ is

$$
M(t)=1-p+pe^t,\quad -\infty<t<\infty
$$

Then by Corollary 5.4-1,

$$
M_Y(t)=\prod_{i=1}^{n}(1-p+pe^t)=(1-p+pe^t)^n\Rightarrow Y\sim b(n,p)
$$


### Theorem 5.4-2, page 198

[Theorem 5.4-2, page 198] Let $X_1,X_2,\cdots,X_n$ be independent chi-square RVs with $r_1,r_2,\cdots,r_n$ degrees of freedom, respectively, i.e., $X_i\sim \chi^2(r_i), i=1,\cdots,n$. Then

$$
Y=X_1+X_2+\cdots+X_n\text{ is }\chi^2(r_1+r_2+\cdots+r_n)
$$


### Proof of Theorem 5.4-2, page 198

Recall from Thm 5.4-1, if $X_1,\cdots,X_n$ are independent RVs with respective mgfs $M_{X_i}(t), |t|<h_i, i=1,\cdots,n$. Then $Y=\sum_{i=1}^{n}X_i$ has the mgf

$$
M_Y(t)=\prod_{i=1}^{n}M_{X_i}(t),\quad |t|<h_i,\quad i=1,\cdots,n.
$$

Then recall that the mgf for chi-square distribution with degree of freedom $r_i$ is

$$
M_{X_i}(t)=(1-2t)^{-r_i/2}
$$

Then we have

$$
M_Y(t)=\prod_{i=1}^{n}M_{X_i}(t)=(1-2t)^{-r_1/2}(1-2t)^{-r_2/2}\cdots(1-2t)^{-r_n/2}=(1-2t)^{-\frac{1}{2}(r_1+\cdots+r_n)}
$$

$$
\Rightarrow Y\sim \chi^2(r_1+\cdots+r_n)
$$


### Corollary 5.4-2, page 198

[Corollary 5.4-2, page 198] Let $Z_1,Z_2,\cdots,Z_n$ have standard normal distributions, $N(0,1)$. If these random variables are independent, then

$$
W=Z_1^2+Z_2^2+\cdots+Z_n^2\sim \chi^2(n)
$$


### Proof of Corollary 5.4-2, page 198

Recall from Theorem 3.3-1, $X\sim N(\mu,\sigma^2)$ with $\sigma^2>0$,

$$
\Rightarrow \frac{X-\mu}{\sigma}\sim N(0,1)
$$

then from Theorem 3.3-2,

$$
Z=\frac{X-\mu}{\sigma}\sim N(0,1)\Rightarrow Z^2=\frac{(X-\mu)^2}{\sigma^2}\sim \chi^2(1)
$$

For the current case, $Z_i^2\sim \chi^2(1), i=1,\cdots,n$. Then by Theorems 5.4-1, 5.4-2, and the independence of $Z_1,\cdots,Z_n$,

$$
W=\sum_{i=1}^{n}Z_i^2\sim \chi^2(n)
$$


### Corollary 5.4-3, page 198

[Corollary 5.4-3, page 198] If $X_1,X_2,\cdots,X_n$ are independent and have normal distributions $N(\mu_i,\sigma_i^2), i=1,2,\ldots,n$, respectively, then the distribution of

$$
W=\sum_{i=1}^{n}\left(\frac{X_i-\mu_i}{\sigma_i}\right)^2\sim \chi^2(n)
$$

Proof: Let $Z_i=\frac{X_i-\mu_i}{\sigma_i}$, obviously, $Z_i\sim N(0,1)$ and $Z_i^2\sim \chi^2(1), i=1,\cdots,n$. Then by Theorems 5.4.1, 5.4.2, and the independence of $X_1,\cdots,X_n$, we complete the proof.


# Lecture 22


### Review of Last Lecture

Key concepts and/or techniques:

1. Sample mean: Let $X_1,X_2,\cdots,X_n$ be independent and
identically distributed with mean $\mu$. Then the sample mean is defined as

$$
\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i,
$$

and a statistic and also an estimator of mean $\mu$.

2. Mgf technique: Mgf, if exists, uniquely determines the
distribution of the RV. Therefore, the distribution of a RV can be equivalently found via its mgf. Use the mgf technique to derive the distribution of

$$
Y=\sum_{i=1}^{n}a_iX_i
$$


[Theorem 5.4-1] If $X_1,X_2,\cdots,X_n$ are independent RVs with respective mgfs $M_{X_i}(t)$ where $|t|<h_i$ for positive number $h_i$, $i=1,2,\cdots,n$. Then the mgf of $Y=\sum_{i=1}^{n}a_iX_i$ is

$$
M_Y(t)=\prod_{i=1}^{n}M_{X_i}(a_it),
$$

where $|a_it|<h_i, i=1,\cdots,n$.


[Theorem 5.4-2] Let $X_1,X_2,\cdots,X_n$ be independent chi-square RVs with $r_1,r_2,\cdots,r_n$ degrees of freedom, respectively, i.e., $X_i\sim \chi^2(r_i), i=1,\cdots,n$. Then

$$
Y=X_1+X_2+\cdots+X_n\text{ is }\chi^2(r_1+r_2+\cdots+r_n)
$$

[Corollary 5.4-3]

If $X_1,X_2,\cdots,X_n$ are independent and have normal distributions $N(\mu_i,\sigma_i^2), i=1,2,\ldots,n$, respectively, then the distribution of

$$
\sum_{i=1}^{n}\left(\frac{X_i-\mu_i}{\sigma_i}\right)^2\sim \chi^2(n)
$$


## Section 5.5 Random function associated with normal

distribution


### Theorem 5.5-1, page 200

[Theorem 5.5-1] If $X_1,X_2,\cdots,X_n$ are n independent normal variables with means $\mu_1,\mu_2,\cdots,\mu_n$ and variances $\sigma_1^2,\sigma_2^2,\cdots,\sigma_n^2$, respectively, then $Y=\sum_{i=1}^{n}a_iX_i$ has the normal distribution
$$
Y\sim N\left(\sum_{i=1}^{n}a_i\mu_i,\sum_{i=1}^{n}a_i^2\sigma_i^2\right)
$$


### Proof of Theorem 5.5-1, page 200

By Theorem 5.4-1, we have

$$
\begin{aligned}
M_Y(t)
&=\prod_{i=1}^{n}M_{X_i}(a_it)\\
&=\prod_{i=1}^{n}\exp\left(\mu_ia_it+\frac{1}{2}\sigma_i^2a_i^2t^2\right)\\
&=\exp\left\{\left(\sum_{i=1}^{n}\mu_ia_i\right)t+\frac{1}{2}\left(\sum_{i=1}^{n}a_i^2\sigma_i^2\right)t^2\right\}
\end{aligned}
$$


### Example 1, page 201

Let $X_1$ and $X_2$ be the pounds of butter fat produced by 2 cows, respectively. Assume that

$$
X_1\sim N(693.2,22820),\quad X_2\sim N(631.7,19205)
$$

**and** moreover, $X_1$ and $X_2$ are independent. What’s the probability
$$
P(X_1 > X_2)?
$$


Let $Y=X_1 - X_2$. Then $Y\sim N(693.2 - 631.7, 22820+19205)=N(61.5, 42025)$

$$
P(X_1>X_2)=P(Y>0)=P\left(\frac{Y-61.5}{\sqrt{42025}}>\frac{0-61.5}{\sqrt{42025}}\right)=1-\Phi(-0.3)=0.6179.
$$


### Corollary 5.5-1, Page 201

[Corollary 5.5-1] If $X_1,X_2,\cdots,X_n$ is a random sample of size n from the normal distribution $N(\mu,\sigma^2)$, then the sample mean $\bar X$ has the following distribution

$$
\bar X\sim N\left(\mu,\frac{\sigma^2}{n}\right)\Leftrightarrow \frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1)
$$

Proof: Let $a_i=\frac{1}{n}, \mu_i=\mu, \sigma_i^2=\sigma^2, i=1,\cdots,n$. Then by Theorem 5.5-1, we obtain the result.


### Example 2, page 201

Let $X_1,X_2,\cdots,X_n$ be a random sample of size n from $N(50,16)$,

$$
\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i\sim N\left(50,\frac{16}{n}\right)
$$

- To illustrate the effect of n: The larger n, the smaller the variance $\frac{16}{n}$.
- pdf of $\bar X$: The sharper the peak, the more concentrated in a small interval centered at 50.

### Sample Variance

**Definition:**

Let $X_1,X_2,\cdots,X_n$ be independent and identically distributed with mean $\mu$ and variance $\sigma^2$. Then the sample variance is defined as

$$
S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2,
$$

and an estimator of the variance $\sigma^2$, because

$$
E(S^2)=\sigma^2.
$$


Note that

$$
\begin{aligned}
\sum_{i=1}^{n}(X_i-\mu)^2
&=\sum_{i=1}^{n}(X_i-\bar X+\bar X-\mu)^2\\
&=\sum_{i=1}^{n}(X_i-\bar X)^2+2\sum_{i=1}^{n}(X_i-\bar X)(\bar X-\mu)+\sum_{i=1}^{n}(\bar X-\mu)^2
\end{aligned}
$$

where

$$
\sum_{i=1}^{n}(X_i-\bar X)(\bar X-\mu)=(\bar X-\mu)\sum_{i=1}^{n}(X_i-\bar X)=(\bar X-\mu)\left(\sum_{i=1}^{n}X_i-n\bar X\right)=(\bar X-\mu)(n\bar X-n\bar X)=0
$$

Therefore,

$$
S^2=\frac{1}{n-1}\left[\sum_{i=1}^{n}(X_i-\mu)^2-\sum_{i=1}^{n}(\bar X-\mu)^2\right]
$$

Then note that

$$
E\left(\sum_{i=1}^{n}(X_i-\mu)^2\right)=\sum_{i=1}^{n}E[(X_i-\mu)^2]=n\cdot\sigma^2
$$

$$
E\left(\sum_{i=1}^{n}(\bar X-\mu)^2\right)=\sum_{i=1}^{n}E[(\bar X-\mu)^2]=n\cdot\frac{\sigma^2}{n}=\sigma^2
$$

Therefore,

$$
E(S^2)=\frac{1}{n-1}(n\sigma^2-\sigma^2)=\sigma^2
$$


### Example: Understanding the Sample Variance

Consider the uniform distribution over $\{1,2,3,4,5,6\}$:

1. In theory,

$$
\sigma^2=Var(X)=\frac{(1-3.5)^2+(2-3.5)^2+\cdots+(6-3.5)^2}{6}=2.9167
$$

2. In practice, the sample variance $S^2$ can be used to estimate the variance $\sigma^2=Var(X)$ by performing the random experiment of drawing random sample of size n for large n

Table: Values of Random Samples, Sample Mean and Sample Variance for n = 200

| N | $X_1$ | $X_2$ | $\cdots$ | $X_{199}$ | $X_{200}$ | $\bar X$ | $S^2$ |
|---|---:|---:|:---:|---:|---:|---:|---:|
| 1 | 3 | 5 | $\cdots$ | 2 | 6 | 3.45 | 2.89 |
| 2 | 1 | 4 | $\cdots$ | 5 | 3 | 3.52 | 2.76 |
| $\vdots$ | $\vdots$ | $\vdots$ | $\ddots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |
| 99 | 6 | 2 | $\cdots$ | 4 | 1 | 3.48 | 2.91 |
| 100 | 4 | 3 | $\cdots$ | 6 | 2 | 3.51 | 2.85 |

Consider the uniform distribution over $\{1,2,3,4,5,6\}$:

1. In theory,

$$
\sigma^2=Var(X)=\frac{(1-3.5)^2+(2-3.5)^2+\cdots+(6-3.5)^2}{6}=2.9167
$$

2. In practice, the sample variance $S^2$ can be used to estimate the variance $\sigma^2=Var(X)$ by performing the random experiment of drawing random sample of size n for large n

Table: Values of Random Samples, Sample Mean and Sample Variance for n = 2000

| N | $X_1$ | $X_2$ | $\cdots$ | $X_{1999}$ | $X_{2000}$ | $\bar X$ | $S^2$ |
|---|---:|---:|:---:|---:|---:|---:|---:|
| 1 | 3 | 5 | $\cdots$ | 2 | 4 | 3.512 | 2.876 |
| 2 | 1 | 6 | $\cdots$ | 3 | 5 | 3.498 | 2.891 |
| $\vdots$ | $\vdots$ | $\vdots$ | $\ddots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |
| 99 | 4 | 2 | $\cdots$ | 6 | 1 | 3.505 | 2.884 |
| 100 | 5 | 3 | $\cdots$ | 4 | 2 | 3.501 | 2.879 |

Consider the uniform distribution over $\{1,2,3,4,5,6\}$:

1. In theory,

$$
\sigma^2=Var(X)=\frac{(1-3.5)^2+(2-3.5)^2+\cdots+(6-3.5)^2}{6}=2.9167
$$

2. In practice, the sample variance $S^2$ can be used to estimate
the variance $\sigma^2=Var(X)$ by performing the random experiment of drawing random sample of size n for large n


### Theorem 5.5-2, page 202

[Theorem 5.5-2] Let $X_1,X_2,\cdots,X_n$ be random sample of size n from the normal distribution $N(\mu,\sigma^2)$ with $\sigma^2>0$. Then the sample mean $\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i$ and the sample variance $S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2$ are independent, and
$$
\frac{(n-1)S^2}{\sigma^2}=\sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)
$$

The independence of $\bar X$ and $S^2$ is not proved here but deferred to Section 6.7 on page 294, and we only prove the second part.


### Proof of Theorem 5.5-2, page 202

Following the proof of $E(S^2)=\sigma^2$, we have

$$
\frac{n-1}{\sigma^2}S^2=\sum_{i=1}^{n}\left(\frac{X_i-\mu}{\sigma}\right)^2-\sum_{i=1}^{n}\left(\frac{\bar X-\mu}{\sigma}\right)^2
$$

Now let

$$
W=\sum_{i=1}^{n}\left(\frac{X_i-\mu}{\sigma}\right)^2,\quad Z=\frac{\bar X-\mu}{\sigma/\sqrt{n}}
$$

Then

$$
W=\frac{(n-1)S^2}{\sigma^2}+Z^2
$$

Further note that $W\sim \chi^2(n), Z^2\sim \chi^2(1)$, and moreover, $S^2$ and $\bar X$ are independent by assumption.


Note that $W\sim \chi^2(n), Z^2\sim \chi^2(1)$, $S^2$ and $\bar X$ are independent

$$
E[e^{tW}]=E\left[e^{t\left(\frac{(n-1)S^2}{\sigma^2}+Z^2\right)}\right]=E\left[e^{t\frac{(n-1)S^2}{\sigma^2}}\right]E[e^{tZ^2}]
$$

$$
(1-2t)^{-n/2}=E\left[e^{t\frac{(n-1)S^2}{\sigma^2}}\right]\cdot(1-2t)^{-1/2},\quad t<\frac{1}{2}
$$

$$
\Rightarrow E\left[e^{t\frac{(n-1)S^2}{\sigma^2}}\right]=(1-2t)^{-(n-1)/2},\quad t<\frac{1}{2}
\Rightarrow \frac{(n-1)S^2}{\sigma^2}\sim \chi^2(n-1)
$$


### A remark

Combining Corollary 5.4-3 and Thm 5.5-2 leads to the observation:

If $X_1,X_2,\cdots,X_n$ is a random sample of size n from $N(\mu,\sigma^2)$, then

$$
\sum_{i=1}^{n}\left(\frac{X_i-\mu}{\sigma}\right)^2\sim \chi^2(n),\quad \sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)
$$

When the mean $\mu$ is replaced by the sample mean $\bar X$, one degree of freedom is lost.
This is because there is an additional constraint

$$
\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i
$$


### Example 5.5-3, page 204

Let $X_1,X_2,X_3,X_4$ be a random sample of size 4 from the normal distribution $N(76.4,383)$.

$$
\sum_{i=1}^{4}\frac{(X_i-76.4)^2}{383}\sim \chi^2(4),\quad \sum_{i=1}^{4}\frac{(X_i-\bar X)^2}{383}\sim \chi^2(3)
$$


### Student’s t Distribution

[Theorem 5.5-3] Let

$$
T=\frac{Z}{\sqrt{U/r}},
$$

where $Z\sim N(0,1), U\sim \chi^2(r)$, and Z and U are independent. Then T has a student’s t distribution

$$
f(t)=\frac{\Gamma\left(\frac{r+1}{2}\right)}{\sqrt{\pi r}\Gamma\left(\frac{r}{2}\right)}\frac{1}{\left(1+\frac{t^2}{r}\right)^{(r+1)/2}},\quad t\in(-\infty,\infty),
$$

where r is called the degrees of freedom, and we simply write $T\sim t(r)$.


### Sketch of Proof of Theorem 5.5-3, page 204

Since Z and U are independent, their joint pdf $g(z,u)$ is

$$
g(z,u)=\frac{1}{\sqrt{2\pi}}e^{-z^2/2}\cdot\frac{1}{\Gamma\left(\frac{r}{2}\right)2^{r/2}}u^{r/2-1}e^{-u/2},\quad z\in R,\ u\in[0,\infty)
$$

1. The cdf of T, F(t) is

$$
F(t)=P(T\le t)=P\left(\frac{Z}{\sqrt{U/r}}\le t\right)=P\left(Z\le \sqrt{\frac{U}{r}}t\right)
$$

2. The pdf of T,
$$
f (t)=F' (t)
$$


### Student’s t Distribution: Heavy-tailed Distribution

Student’s t distribution is a heavy tailed distribution

Standard normal distribution :

$$
f(x)=\frac{1}{\sqrt{2\pi}}e^{-\frac{1}{2}x^2},\quad x\in(-\infty,\infty)
$$

Students’ t distribution with r = 1 :

$$
f(x)=\frac{1}{\pi(1+x^2)},\quad x\in(-\infty,\infty)
$$

Therefore, Student’s t distribution is a better choice than the normal distribution when the data contains outliers.


### A Student’s t RV based on Random Samples from Normal Distribution

By using the result of Corollary 5.5-1 and Theorems 5.5-2 and 5.5-3, we can construct an important student’s t random variable.

Assume that $X_1,X_2,\cdots,X_n$ is a random sample of size n from a normal distribution $N(\mu,\sigma^2)$.

Let

$$
Z=\frac{\bar X-\mu}{\sigma/\sqrt{n}},\quad U=\frac{(n-1)S^2}{\sigma^2}
$$

Then $Z\sim N(0,1)$ and $U\sim \chi^2(n-1)$. Since Z and U are independent, then

$$
T=\frac{Z}{\sqrt{U/(n-1)}}=\frac{\bar X-\mu}{S/\sqrt{n}}\sim t(n-1)
$$


### A remark

If $X_1,\cdots,X_n$ is a random sample of size n from a normal distribution $N(\mu,\sigma^2)$, then

$$
\frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1),\quad \frac{\bar X-\mu}{S/\sqrt{n}}\sim t(n-1)
$$


# Lecture 23


### Review of Last Lecture

Key concepts and/or techniques:

1. Distribution of functions of $X_1,\cdots,X_n$, which are
independent and normally distributed

- mgf technique
- first cdf and then pdf

[Theorem 5.5-1] If $X_1,X_2,\cdots,X_n$ are n independent normal variables with means $\mu_1,\mu_2,\cdots,\mu_n$ and variances $\sigma_1^2,\sigma_2^2,\cdots,\sigma_n^2$, respectively, then $Y=\sum_{i=1}^{n}a_iX_i$ has the normal distribution

$$
Y\sim N\left(\sum_{i=1}^{n}a_i\mu_i,\sum_{i=1}^{n}a_i^2\sigma_i^2\right)
$$


[Corollary 5.5-1] If $X_1,X_2,\cdots,X_n$ is a random sample of size n from the normal distribution $N(\mu,\sigma^2)$, then the sample mean $\bar X$ has the following distribution

$$
\bar X\sim N\left(\mu,\frac{\sigma^2}{n}\right)\Leftrightarrow \frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1)
$$

**Definition:**

Let $X_1,X_2,\cdots,X_n$ be independent and identically distributed with mean $\mu$ and $\sigma^2$. Then the sample variance is defined as

$$
S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2,\quad E(S^2)=\sigma^2.
$$


[Theorem 5.5-2] Let $X_1,X_2,\cdots,X_n$ be random sample of size n from the normal distribution $N(\mu,\sigma^2)$. Then the sample mean $\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i$ and the sample variance $S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2$ are independent, and

$$
\frac{(n-1)S^2}{\sigma^2}=\sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)
$$


[Student’s t distribution] Let

$$
T=\frac{Z}{\sqrt{U/r}}
$$

where $Z\sim N(0,1), U\sim \chi^2(r)$, and Z and U are independent. Then T has a student’s t distribution, i.e., $T\sim t(r)$, where r is called the degrees of freedom. Let

$$
Z=\frac{\bar X-\mu}{\sigma/\sqrt{n}},\quad U=\frac{1}{\sigma^2}\sum_{i=1}^{n}(X_i-\bar X)^2=\frac{(n-1)S^2}{\sigma^2}
$$

$$
T=\frac{Z}{\sqrt{U/(n-1)}}=\frac{\bar X-\mu}{S/\sqrt{n}}\sim t(n-1)
$$


Let $X_1,\cdots,X_n$ be a random sample of size n from a normal distribution $N(\mu,\sigma^2)$. Then we have

- $$\sum_{i=1}^{n}\left(\frac{X_i-\mu}{\sigma}\right)^2\sim \chi^2(n),\quad \sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)$$
- $$\frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1),\quad \frac{\bar X-\mu}{S/\sqrt{n}}\sim t(n-1)$$


## Section 5.6 The Central Limit Theorem


### Motivation

Let $\bar X$ be the sample mean of a random sample $X_1,X_2,\cdots,X_n$ of size n from $N(\mu,\sigma^2)$. Then for any n,

$$
\frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1)\Longleftrightarrow \bar X\sim N\left(\mu,\frac{\sigma^2}{n}\right)\Longleftrightarrow \sum_{i=1}^{n}X_i\sim N(n\mu,n\sigma^2)
$$

The result can be extended to more general random distributions: as $n\to\infty$, the sequence $\frac{\bar X-\mu}{\sigma/\sqrt{n}}$ converges to $N(0,1)$ in some sense, which concerns the topic of convergence of sequence of random variables!


### Convergence of Sequence of Numbers

**Definition:**

A sequence of numbers $\{a_n\}$ is said to converge to a limit a,

if for any $\epsilon>0$, there exists $N\in N$ such that

$$
|a_n-a|<\epsilon,\quad \text{for all }n>N.
$$

For simplicity, we write

$$
\lim_{n\to\infty}a_n=a.
$$

How to define convergence of sequence of random variables?


### Convergence of Sequence of Random Variables

Key: How to measure the closeness between two random variables?

- probability
- mathematical expectation

### Convergence in Distribution

**Definition:**

A sequence of random variables $\{Z_n\}$ is said to converge in distribution, or converge weakly, or converge in law to a random variable Z, denoted by $Z_n\xrightarrow{d}Z$, if

$$
\lim_{n\to\infty}F_n(z)=F(z),
$$

for every number $z\in R$ at which $F(z)$ is continuous, where $F_n(z)$ and $F(z)$ are the cdfs of random variables $Z_n$ and $Z$, respectively.


### Remark

For a given z at which $F(z)$ is continuous, let

$$
a_n=F_n(z)=P(Z_n\le z),\quad a=F(z)=P(Z\le z)
$$

The convergence in distribution of sequence of random variables

$$
\lim_{n\to\infty}F_n(z)=F(z),
$$

can be interpreted as the convergence of sequence of numbers

$$
\lim_{n\to\infty}a_n=a,
$$

that is, for any $\epsilon>0$, there exists $N\in N$ such that

$$
|P(Z_n\le z)-P(Z\le z)|<\epsilon,\quad \text{for all }n>N.
$$


### Example 1

Let $\{Z_n\}$ be a sequence of random variables such that

$$
F_n(z)=
\begin{cases}
1-\left(1-\frac{1}{n}\right)^{nz}, & z>0,\\
0, & z\le 0.
\end{cases}
$$

Then prove that $Z_n$ converges in distribution to exponential

$$
\text{distribution with }\theta=1,\text{ whose cdf }F(z)=0\text{ for }z\le 0\text{ and }F(z)=1-e^{-z}\text{ for }z>0.
$$


For $z\le 0, F_n(z)=F(z)$, for $n=2,\cdots$.

For $z>0$, we have

$$
\lim_{n\to\infty}F_n(z)=1-\lim_{n\to\infty}\left(1-\frac{1}{n}\right)^{nz}=1-e^{-z}=F(z)
$$


### Central Limit Theorem (CLT), page 208

**CLT:**

Let $\bar X$ be the sample mean of the random sample of size n, $X_1,X_2,\cdots,X_n$ from a distribution with a finite mean $\mu$ and a finite nonzero variance $\sigma^2$, then as $n\to\infty$, the sequence of random variables

$$
\frac{\bar X-\mu}{\sigma/\sqrt{n}}\xrightarrow{d}N(0,1).
$$

Practical use of CLT: for large n,

- $\frac{\bar X-\mu}{\sigma/\sqrt{n}}$ can be approximated by $N(0,1)$.
- $\bar X$ can be approximated by $N\left(\mu,\frac{\sigma^2}{n}\right)$.
- $\sum_{i=1}^{n}X_i$ can be approximated by $N(n\mu,n\sigma^2)$.

### Practical use of CLT

Table: Approximate Probabilities for Large n

| Probability Approximation | Approximate Distribution |
|---|---|
| $P\left(a\le \frac{\bar X-\mu}{\sigma/\sqrt{n}}\le b\right)\approx P(a\le Y\le b)$ | $Y\sim N(0,1)$ |
| $P(a\le \bar X\le b)\approx P(a\le Y\le b)$ | $Y\sim N\left(\mu,\frac{\sigma^2}{n}\right)$ |
| $P\left(a\le \sum_{i=1}^{n}X_i\le b\right)\approx P(a\le Y\le b)$ | $Y\sim N(n\mu,n\sigma^2)$ |

Then recall that if $Y\sim N(\mu,\sigma^2)$

$$
P(a\le Y\le b)=P\left(\frac{a-\mu}{\sigma}\le \frac{Y-\mu}{\sigma}\le \frac{b-\mu}{\sigma}\right)=\Phi\left(\frac{b-\mu}{\sigma}\right)-\Phi\left(\frac{a-\mu}{\sigma}\right)
$$

where $\Phi(\cdot)$ is the cdf of $N(0,1)$.


### Example 2, page 209

**Question:**

Let $X_1,\cdots,X_{25}$ be a random sample of size $n=25$ from a distribution with mean 15 and variance 4.

Q1: Compute $P(14.4<\bar X<15.6)$ approximately?


Q1: By CLT, $\bar X$ approximately have

$$
N\left(\mu,\frac{\sigma^2}{n}\right)=N\left(15,\frac{4}{25}=0.4^2\right)
$$

$$
\begin{aligned}
P(14.4<\bar X<15.6)
&=P\left(\frac{14.4-15}{0.4}<\frac{\bar X-15}{0.4}<\frac{15.6-15}{0.4}\right)\\
&=\Phi(1.5)-\Phi(-1.5)\\
&=0.9332-(1-0.9332)\\
&=0.8664
\end{aligned}
$$


### Example 3, page 210

Let $X_1,\cdots,X_n$ be a random sample of size n from the uniform distribution $U(0,1)$.

Recall its pdf, mean and variance are as follows:

$$
f(x)=1,\quad x\in[0,1].\quad E(X)=\mu=\frac{1}{2},\quad Var(X)=\sigma^2=\frac{1}{12}.
$$


Consider $Y=\sum_{i=1}^{n}X_i$. Our goal is to check the difference between the pdf of Y and the pdf of its approximation $N(n\mu,n\sigma^2)$ from CLT.

- check n = 2, pdf of Y ,

$$
g(y)=
\begin{cases}
y, & y\in[0,1],\\
2-y, & y\in[1,2].
\end{cases}
$$

pdf of $N\left(2\cdot\frac{1}{2},2\cdot\frac{1}{12}\right)=N\left(1,\frac{1}{6}\right)$

- check n = 4.

We sketch the derivation of the pdf of Y for n = 2.

Clearly, the joint pdf of $(X_1,X_2)$ is

$$
f(x_1,x_2)=1,\quad 0<x_1<1,\ 0<x_2<1.
$$

1. cdf of Y , $G(y)=P(Y\le y)=P(X_1+X_2\le y)$
2. pdf of Y , $g(y)=G'(y)$ at which G(y) is differentiable

1. cdf of Y , $G(y)=P(Y\le y)=P(X_1+X_2\le y)$
- $y\in(0,1)$,
  $$
  G(y)=\int_{0}^{y}\int_{0}^{y-x_1}1dx_2dx_1=\frac{1}{2}y^2
  $$
- $y\in(1,2)$,
  $$
  G(y)=\int_{0}^{y-1}\int_{0}^{1}1dx_2dx_1+\int_{y-1}^{1}\int_{0}^{y-x_1}1dx_2dx_1=-1+2y-\frac{1}{2}y^2
  $$
2. pdf of Y , $g(y)=G'(y)$ at which G(y) is differentiable
- $y\in(0,1), g(y)=y$
- $y\in(1,2), g(y)=2-y$

## Section 5.7 Approximations for Discrete Distributions


### Motivation

By CLT, we will use normal distributions to approximate the discrete distribution of $\bar X$ or $\sum_{i=1}^{n}X_i$, where $X_1,\cdots,X_n$ is a random sample of size n from discrete distributions, in the sense that the pdf of the normal distribution is close to the histogram of the discrete distribution of $\bar X$ or $\sum_{i=1}^{n}X_i$.


### Histogram for Discrete Distribution

Consider a discrete RV Y with pmf f (y) : $S\to (0, 1]$ with

$$
S=\{0,1,\cdots,n\}.
$$

Then the histogram for Y is

$$
h(y)=f(k),\quad y\in\left(k-\frac{1}{2},k+\frac{1}{2}\right),\quad k=0,1,\cdots,n
$$

For $k=0,1,\cdots,n$, $P(Y=k)=f(k)$ corresponds to the area of the rectangle with a height of $P(Y=k)$ and a base of length 1 centered at k.


### Approximate Discrete Distribution by Continuous Distribution

Key idea: The area below the histogram corresponds to probability, which make the histogram has similar property as the pdf of continuous distribution.

Key usage: If it is possible to find a continuous distribution with pdf ”close” to the histogram of the discrete distribution, then we can compute the probability of discrete distribution approximately by using the continuous distribution.

However, there is a catch, which is called the half-unit correction!


# Lecture 24


### Review of Last Lecture

Key concepts and/or techniques:

1. Convergence of sequence of RVs
- convergence in distribution
2. CLT: from random samples drawn from a distribution with
finite mean and finite variance $\sigma^2>0$

$$
\frac{\bar X-\mu}{\sigma/\sqrt{n}}\xrightarrow{d}N(0,1)
$$

3. Application of CLT:
- $\frac{\bar X-\mu}{\sigma/\sqrt{n}}$ can be approximated by $N(0,1)$.
- $\bar X$ can be approximated by $N\left(\mu,\frac{\sigma^2}{n}\right)$.
- $\sum_{i=1}^{n}X_i$ can be approximated by $N(n\mu,n\sigma^2)$.
4. Histogram of and Approximation for discrete distribution

Convergence in distribution

A sequence of random variables $\{Z_n\}$ is said to converge in distribution, or converge weakly, or converge in law to a random variable Z, denoted by $Z_n\xrightarrow{d}Z$, if

$$
\lim_{n\to\infty}F_n(z)=F(z),
$$

for every number $z\in R$ at which $F(z)$ is continuous, where $F_n(z)$ and $F(z)$ are the cdfs of random variables $Z_n$ and Z, respectively.

Note: convergence of sequence of numbers.


**CLT:**

Let $\bar X$ be the sample mean of the random sample of size n, $X_1,X_2,\cdots,X_n$ from a distribution with a finite mean $\mu$ and a finite nonzero variance $\sigma^2$, then as $n\to\infty$, the random variable $\frac{\bar X-\mu}{\sigma/\sqrt{n}}$ converge in distribution to $N(0,1)$.

Practical use of CLT: for large n,

- $\frac{\bar X-\mu}{\sigma/\sqrt{n}}$ can be approximated by $N(0,1)$.
- $\bar X$ can be approximated by $N\left(\mu,\frac{\sigma^2}{n}\right)$.
- $\sum_{i=1}^{n}X_i$ can be approximated by $N(n\mu,n\sigma^2)$.

Table: Approximate Probabilities for Large n

| Probability Approximation | Approximate Distribution |
|---|---|
| $P\left(a\le \frac{\bar X-\mu}{\sigma/\sqrt{n}}\le b\right)\approx P(a\le Z\le b)$ | $Z\sim N(0,1)$ |
| $P(a\le \bar X\le b)\approx P(a\le Z\le b)$ | $Z\sim N\left(\mu,\frac{\sigma^2}{n}\right)$ |
| $P\left(a\le \sum_{i=1}^{n}X_i\le b\right)\approx P(a\le Z\le b)$ | $Z\sim N(n\mu,n\sigma^2)$ |

Then recall that if $Z\sim N(\mu,\sigma^2)$

$$
P(a\le Z\le b)=P\left(\frac{a-\mu}{\sigma}\le \frac{Z-\mu}{\sigma}\le \frac{b-\mu}{\sigma}\right)=\Phi\left(\frac{b-\mu}{\sigma}\right)-\Phi\left(\frac{a-\mu}{\sigma}\right)
$$

where $\Phi(\cdot)$ is the cdf of $N(0,1)$.


Histogram of and Approximation for discrete distribution

Consider a discrete RV Y with pmf $f(y):S\to(0,1]$ with

$$
S=\{0,1,\cdots,n\}.
$$

Then the histogram for Y is

$$
h(y)=f(k),\quad y\in\left(k-\frac{1}{2},k+\frac{1}{2}\right),\quad k=0,1,\cdots,n
$$

The area below the histogram corresponds to probability, which make the histogram has similar property as the pdf of continuous distribution. If it is possible to find a continuous distribution with pdf ”close” to the histogram of the discrete distribution, then we can compute the probability of discrete distribution approximately by using the continuous distribution.


### Half-unit correction for continuity

Now, let $Y=\sum_{i=1}^{n}X_i$, where $X_1,\cdots,X_n$ are i.i.d. random sample drawn from discrete distribution with mean $\mu$ and variance $\sigma^2$, then

$$
P(Y=k)\approx P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)
$$

discrete RV approximated by continuous RV

pmf $f(y)$

by CLT for large n, $Y=\sum_{i=1}^{n}X_i$ can be approximated by $Z\sim N(n\mu,n\sigma^2)$ in the sense that the pdf of Z is close to the histogram of Y

hard to calculate easy to calculate


### Binomial distribution

Let $X_1,\cdots,X_n$ be a random sample of size n from Bernoulli distribution $b(1,p)$, whose mean is p and variance $p(1-p)$. Then

$$
Y=\sum_{i=1}^{n}X_i\sim b(n,p)
$$

with mean np and variance $np(1-p)$.

To calculate $P(Y=k)$ by definition, i.e.,

$$
P(Y=k)=\binom{n}{k}p^k(1-p)^{n-k}
$$

is complicated.


Now we try to calculate $P(Y=k)$ by CLT,

$$
\frac{Y/n-p}{\sqrt{p(1-p)/n}}\xrightarrow{d}N(0,1)
$$

For sufficiently large n,

$$
Y\sim b(n,p)\text{ can be approximated by }Z\sim N(np,np(1-p))
$$

and thus probability for $b(n,p)$ can be approximated by that for $N(np,np(1-p))$.


$$
P(Y=k)\approx P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)
$$

$$
f(k)=\frac{n!}{k!(n-k)!}p^k(1-p)^{n-k},\quad Z\sim N(np,np(1-p))\text{ for large }n
$$

$$
\begin{aligned}
P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)
&=P\left(\frac{k-\frac{1}{2}-np}{\sqrt{np(1-p)}}\le \frac{Z-np}{\sqrt{np(1-p)}}\le \frac{k+\frac{1}{2}-np}{\sqrt{np(1-p)}}\right)\\
&=\Phi\left(\frac{k+\frac{1}{2}-np}{\sqrt{np(1-p)}}\right)-\Phi\left(\frac{k-\frac{1}{2}-np}{\sqrt{np(1-p)}}\right),
\end{aligned}
$$

$\Phi(\cdot)$ is the cdf for $N(0,1)$.


### Example 1, page 216

**Question:**

Assume $Y\sim b(10,0.5)$. Q: $P(3\le Y<6)$?

1. By definition,
$$
P(3\le Y < 6)=\sum_{k=3}^{5} P(Y=k)=\sum_{k=3}^{5} f (k)=0.5683
$$

2. By CLT, Y =

$$
\sum_{i=1}^{10}X_i,
$$

$X_1,\cdots,X_{10}$ are i.i.d. from $b(1,0.5)$.

$Y\sim b(10,0.5)$ can be approximated by $Z\sim N(np,np(1-p))=N(5,2.5)$


$$
\begin{aligned}
P(3\le Y<6)
&=\sum_{k=3}^{5}P(Y=k)\approx\sum_{k=3}^{5}P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)\\
&=P(2.5\le Z\le 5.5)\\
&=P\left(\frac{2.5-5}{\sqrt{2.5}}\le \frac{Z-5}{\sqrt{2.5}}\le \frac{5.5-5}{\sqrt{2.5}}\right)\\
&=\Phi(0.316)-\Phi(-1.581)
\end{aligned}
$$

$\approx 0.6240 - 0.0570=0.5670$.


### Example 2, page 217

Let $X_1,X_2,\cdots,X_{20}$ be a random sample of size 20 drawn from Poisson distribution with mean and variance $\lambda=1$. Then

Q1. what is the distribution of $Y=\sum_{i=1}^{20}X_i$?

Q2. find $P(16<Y\le 21)$ approximately?

Q1: Recall that the mgf of Poisson distribution with mean $\lambda>0$ is

$$
M(t)=e^{\lambda(e^t-1)},\quad t\in R
$$

Then by Theorem 5.4-1, the mgf of Y, $M_Y(t)$ takes the form of

$$
M_Y(t)=\prod_{i=1}^{20}e^{(e^t-1)}=e^{20(e^t-1)},
$$

implying that Y has a Poisson distribution with mean equal to 20.

Therefore,

$$
P(16<Y\le 21)=\sum_{x=17}^{21}\frac{20^xe^{-20}}{x!}=0.4226.
$$


Q2: Let $X_1,X_2,\cdots,X_n$ be a random sample of size n from the Poisson distribution with mean and variance $\lambda=1$. Then by CLT,

$$
\frac{Y/n-1}{1/\sqrt{n}}\xrightarrow{d}N(0,1).
$$

Therefore, for large n, Y can be approximated by $Z\sim N(n,n)$.

When n = 20,

$$
\begin{aligned}
P(16<Y\le 21)
&=\sum_{k=17}^{21}P(Y=k)\approx\sum_{k=17}^{21}P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)\\
&\approx P(16.5\le Z\le 21.5)\\
&=P\left(\frac{16.5-20}{\sqrt{20}}\le \frac{Z-20}{\sqrt{20}}\le \frac{21.5-20}{\sqrt{20}}\right)\\
&\approx \Phi(0.335)-\Phi(-0.783)=0.4142
\end{aligned}
$$


## Section 5.8 Chebyshev’s Inequality and Convergence in

Probability


### Motivation

CLT: given a random sample of size n, say $X_1,\cdots,X_n$, from a random distribution (the distribution may be unknown) with its mean and variance known, it is possible to compute approximately the probability of events for $\bar X$ or $\sum_{i=1}^{n}X_i$.

Chebyshev’s inequality: given a RV X (whose distribution may be unknown) with its mean and variance known, it is possible to compute approximately the probability of events for X.


### Theorem 5.8-1 [Chebyshev’s inequality]

**Theorem 5.8-1(Chebyshev’s inequality):**

If a RV X has a finite mean $\mu$ and finite nonzero variance $\sigma^2,$ then for every $k\ge 1,$

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$


### Proof of Theorem 5.8-1

Consider the discrete RV case. Let $f(x):S\to(0,1]$ be the pmf.

$$
\sigma^2=E[(X-\mu)^2]=\sum_{x\in S}(x-\mu)^2f(x)=\sum_{x\in A}(x-\mu)^2f(x)+\sum_{x\in A'}(x-\mu)^2f(x)
$$

where

$$
A=\{x||x-\mu|\ge k\sigma\}
$$


Since

$$
\sum_{x\in A'}(x-\mu)^2f(x)\ge 0
$$

$$
\sigma^2\ge \sum_{x\in A}(x-\mu)^2f(x)\ge k^2\sigma^2\sum_{x\in A}f(x)=k^2\sigma^2P(X\in A)
$$


### Corollary 5.8-1, Page 222

Corollary 5.8-1(Chebyshev’s inequality)

If a RV X has a finite mean $\mu$ and finite nonzero variance $\sigma^2$, then for any $\epsilon>0$,

$$
P(|X-\mu|\ge \epsilon)\le \frac{\sigma^2}{\epsilon^2}
$$


### Graphical Interpretation of Cheybshev’s Inequality

This links to the interpretation of $\sigma^2$: a measure of dispersion of the values that X can take with respect to its mean $\mu$.


### Example 1, page 222

Let X be a RV with mean $\mu=25$ and variance $\sigma^2=16$.

Question: Find a lower bound for $P(17<X<33)$ and an upper bound for $P(|X-25|\ge 12)$.

Lower bound for:

$$
P(17<X<33)=1-P(|X-\mu|\ge 2\sigma)\ge 1-\frac{1}{4}
$$

Upper bound for:

$$
P(|X-25|\ge 12)=P(|X-\mu|\ge 3\sigma)\le \frac{1}{9}
$$

Note: X is arbitrary!


### Convergence in Probability

**Definition:**

A sequence of RVs $\{Z_n\}$ is said to converge in probability to a RV Z, often denoted by, $Z_n\xrightarrow{p}Z$, if for any $\epsilon>0$,

$$
\lim_{n\to\infty}P(|Z_n-Z|\ge \epsilon)=0.
$$


### Example 1

Assume that $Z_n$ has an exponential distribution with $\theta=1/n, n=1,2,\cdots$. Then show that $Z_n\xrightarrow{p}0$, i.e., the sequence of RVs

$$
\{Z_n\}\text{ converges in probability to }Z=0.
$$

First, recall that the pdf of an exponential distribution with $\theta$ is

$$
f(x)=\frac{1}{\theta}e^{-x/\theta},\quad x\ge 0.
$$

Then for any $\epsilon>0$,

$$
\lim_{n\to\infty}P(|Z_n-0|\ge \epsilon)=\lim_{n\to\infty}P(Z_n\ge \epsilon)=\lim_{n\to\infty}e^{-n\epsilon}=0,
$$

where the first equation is true because $Z_n\ge 0$, and the second equation is obtained by using the fact that $Z_n$ has an exponential distribution with $\theta=1/n$.


# Lecture 25


### Review of Last Lecture

Key concepts and/or techniques:

1. Half-unit correction for continuity

$$
P(Y=k)\approx P\left(k-\frac{1}{2}<Y<k+\frac{1}{2}\right)
$$

2. Chebyshev’s inequality: If the RV X has a finite mean $\mu$ and
finite nonzero variance $\sigma^2$, then for every $k\ge 1$,

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

3. Convergence of sequence of random variables is defined
through convergence of sequence of numbers, i.e.,

$$
\lim_{n\to\infty}a_n=a
$$

- convergence in distribution $(Z_n\xrightarrow{d}Z)$: $a_n=P(Z_n\le z)$ and $a=P(Z\le z)$, where $P(Z\le z)$ is continuous
- convergence in probability $(Z_n\xrightarrow{p}Z)$: $a_n=P(|Z_n-Z|\ge \epsilon)$ and $a=0$, for any $\epsilon>0$

Half-unit correction for continuity

Now, if $Y=\sum_{i=1}^{n}X_i$, where $X_1,\cdots,X_n$ are i.i.d. random sample drawn from discrete distributions with mean $\mu$ and variance $\sigma^2$.

$$
P(Y=k)\approx P\left(k-\frac{1}{2}<Y<k+\frac{1}{2}\right)
$$

discrete RV approximate by continuous RV

pmf $f(y)$

by CLT for large n, Y can be approximated by $N(n\mu,n\sigma^2)$ in the sense that the pdf of the normal distribution is close to the histogram of Y

hard to calculate easy to calculate


[Chebyshev’s inequality] If the RV X has a finite mean $\mu$ and finite nonzero variance $\sigma^2$, then for every $k\ge 1$,

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

If $\epsilon=k\sigma$, then

$$
P(|X-\mu|\ge \epsilon)\le \frac{\sigma^2}{\epsilon^2}
$$


**Definition:**

A sequence of RVs $\{Z_n\}$ is said to converge in probability to a RV Z, often denoted by, $Z_n\xrightarrow{p}Z$, if for any $\epsilon>0$,

$$
\lim_{n\to\infty}P(|Z_n-Z|\ge \epsilon)=0.
$$


### Theorem [Law of Large Number]

Theorem (Law of Large Numbers)

Let $X_1,X_2,\cdots,X_n$ be a random sample of size n drawn from a distribution with finite mean $\mu$ and finite nonzero variance, and let $\bar X$ be the sample mean. Then $\bar X\xrightarrow{p}\mu$, i.e., for any $\epsilon>0$,

$$
\lim_{n\to\infty}P(|\bar X-\mu|\ge \epsilon)=0
$$


### Proof of Law of Large Number

Note that

$$
E(\bar X)=\mu,\quad Var(\bar X)=\frac{1}{n}\sigma^2
$$

By the Chebyshev’s inequality, i.e., Corollary 5.8-1, for every $\epsilon>0$.

$$
P(|\bar X-\mu|\ge \epsilon)\le \frac{1}{\epsilon^2}\frac{\sigma^2}{n}
$$


Taking limits on both sides yield

$$
0\le \lim_{n\to\infty}P(|\bar X-\mu|\ge \epsilon)\le \lim_{n\to\infty}\frac{\sigma^2}{\epsilon^2n}=0
$$

$$
\Rightarrow \lim_{n\to\infty}P(|\bar X-\mu|\ge \epsilon)=0
$$

or equivalently

$$
\lim_{n\to\infty}P(|\bar X-\mu|<\epsilon)=1
$$


## Section 5.9 Limiting Moment Generating Functions


### Motivation

Binomial distribution $b(n,p)$ can be approximated by the Poisson distribution with $\lambda=np$ when n is large and p is fairly small:

- the approximation is good if $n\ge 20$ and $p\le 0.05$
- the approximation is very good if $n\ge 100$ and $p\le 0.01$
- the approximation becomes better with larger n and smaller p

Recall the pmf of $b(n,p)$ is

$$
f(x)=\binom{n}{x}p^x(1-p)^{n-x},\quad x=0,1,\cdots,n
$$

and the pmf of $Poisson(\lambda)$ is

$$
f(x)=\frac{\lambda^xe^{-\lambda}}{x!},\quad x=0,1,\cdots
$$


### Example 1, page 227

**Question:**

Let $Y\sim b(50,1/25)$. Q: $P(Y\le 1)$?

1. By definition,
$$
P(Y\le 1)=P(Y=0)+P(Y=1)=\left(\frac{24}{25}\right)^{50}+50\left(\frac{1}{25}\right)\left(\frac{24}{25}\right)^{49}=0.4
$$

2. By approximation with Poisson distribution $\lambda=np=2$

$$
P(Y\le 1)\approx \frac{2^0e^{-2}}{0!}+\frac{2^1e^{-2}}{1!}=3e^{-2}=0.406
$$


### Why? and an Interesting Observation

First, recall the mgf of $b(n,p)$ is $M(t)=(1-p+pe^t)^n$.

Then, we will consider the limit of $M(t)=(1-p+pe^t)^n$ as $n\to\infty$ such that $np=\lambda$ is a constant.

$$
M(t)=\left(1-\frac{\lambda}{n}+\frac{\lambda}{n}e^t\right)^n=\left[1+\frac{\lambda(e^t-1)}{n}\right]^n
$$

Since $\lim_{n\to\infty}\left(1+\frac{b}{n}\right)^n=e^b$

$$
\lim_{n\to\infty}M(t)=e^{\lambda(e^t-1)}
$$

$\to$ mgf for Poisson distribution


### Theorem 5.9-1, page 226

Limiting mgf technique

Let $\{M_n(t)\}_{n=1}^{\infty}$ be a sequence of mgfs for t in an open interval around $t=0$. If $\lim_{n\to\infty}M_n(t)=M(t)$, for t in the open interval around $t=0$. Then the sequence of RVs

$$
Z_n\xrightarrow{d}Z,
$$

where $M_n(t)$ and $M(t)$ are mgfs of $Z_n$ and Z, respectively.

$$
\lim_{n\to\infty}M_n(t)=M(t)\Rightarrow Z_n\xrightarrow{d}Z
$$


### Convergence of b(n, p)

$b(n,p)$ converges in distribution to

- a Poisson distribution according to the limiting mgf technique
- a standard normal distribution in some sense according to CLT

How to understand?

Convergence of $b(n,p)$

1. as $n\to\infty$ with $\lambda=np$ being a constant, and let $Z_n\sim b(n,p)$ and $Z\sim Poisson(\lambda)$, then $Z_n\xrightarrow{d}Z$.

2. as $n\to\infty$ with p being a constant, and let
$Z_n\sim b(n,p)$ and $Z\sim N(0,1)$, then

$$
\frac{Z_n/n-p}{\sqrt{p(1-p)/n}}\xrightarrow{d}Z
$$


### Proof of CLT

**CLT:**

Let $\bar X$ be the sample mean of the random sample of size n, $X_1,X_2,\cdots,X_n$ from a distribution with a finite mean $\mu$ and a finite nonzero variance $\sigma^2$, then

$$
\frac{\bar X-\mu}{\sigma/\sqrt{n}}\xrightarrow{d}N(0,1).
$$

The idea of the proof:

1. Let

$$
W_n=\frac{\bar X-\mu}{\sigma/\sqrt{n}},
$$

and then show the mgf of $W_n$, say $M_n(t)$, converges to the mgf of $N(0,1)$ for t in an open interval around $t=0$.

2. By Theorem 5.9-1,

$$
W_n\xrightarrow{d}N(0,1)
$$


### Proof of CLT, page 208

$$
\begin{aligned}
E[e^{tW_n}]
&=E\left[\exp\left\{t\frac{\frac{1}{n}\sum_{i=1}^{n}(X_i-\mu)}{\sigma/\sqrt{n}}\right\}\right]\\
&=E\left[\exp\left\{\frac{t}{\sqrt{n}}\frac{\sum_{i=1}^{n}(X_i-\mu)}{\sigma}\right\}\right]\\
&=E\left[\exp\left(\frac{t}{\sqrt{n}}\frac{X_1-\mu}{\sigma}\right)\cdots\exp\left(\frac{t}{\sqrt{n}}\frac{X_n-\mu}{\sigma}\right)\right]\\
&=E\left[\exp\left(\frac{t}{\sqrt{n}}\frac{X_1-\mu}{\sigma}\right)\right]\cdots E\left[\exp\left(\frac{t}{\sqrt{n}}\frac{X_n-\mu}{\sigma}\right)\right]
\end{aligned}
$$

[independence]


Let

$$
Z_i=\frac{X_i-\mu}{\sigma},\quad i=1,\cdots,n
$$

Then $Z_1,\cdots,Z_n$ are i.i.d..

Let

$$
M(t)=E\{\exp(tZ_i)\},\quad |t|<h
$$

be the common mgf for $Z_i$, $i=1,\cdots,n$.

Then

$$
E[e^{tW_n}]=\left[M\left(\frac{t}{\sqrt{n}}\right)\right]^n,\quad \frac{t}{\sqrt{n}}<h.
$$


Now consider M(t). Actually, $Z_1,\ldots,Z_n$ are i.i.d. with mean 0 and variance 1. Then

$$
M(0)=1,\quad M'(0)=0,\quad M''(0)=1.
$$

By using Taylor’s expansion, there exists $|t_1|\le |t|$ such that

$$
M(t)=M(0)+M'(0)t+\frac{1}{2}M''(t_1)t^2=1+\frac{1}{2}M''(t_1)t^2=1+\frac{1}{2}t^2+\frac{1}{2}t^2[M''(t_1)-1].
$$


Then

$$
E(e^{tW_n})=\left[M\left(\frac{t}{\sqrt{n}}\right)\right]^n=\left[1+\frac{1}{2}\frac{t^2}{n}+\frac{1}{2}\frac{t^2}{n}[M''(t_1)-1]\right]^n,\quad \frac{t}{\sqrt{n}}<h,\ |t_1|\le \frac{|t|}{\sqrt{n}}.
$$

Since $M''(t)$ is continuous at $t=0$ and as $n\to\infty$, $t_1\to 0$,

$$
\lim_{n\to\infty}M''(t_1)-1=1-1=0.
$$

Note that

$$
\lim_{n\to\infty}\left(1+\frac{b}{n}\right)^n=e^b
$$

we have

$$
\lim_{n\to\infty}E(e^{tW_n})=\lim_{n\to\infty}\left[1+\frac{1}{2}\frac{t^2}{n}+\frac{1}{2}\frac{t^2}{n}[M''(t_1)-1]\right]^n=e^{t^2/2}
$$

$\to$ mgf of $N(0,1)$

By Theorem 5.9-7,

$$
W_n=\frac{\bar X-\mu}{\sigma/\sqrt{n}}\xrightarrow{d}N(0,1)
$$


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

1. pmf for discrete RV: $f(x,y):S\to(0,1]$
   - $f(x,y)>0,\ (x,y)\in S$
   - $\sum_{(x,y)\in S}f(x,y)=1$
   - $P((X,Y)\in A)=\sum_{(x,y)\in A}f(x,y),\quad A\subseteq S$

2. pdf for continuous RV: $f(x,y):S\to(0,\infty)$
   - $f(x,y)>0,\ (x,y)\in S$
   - $\iint_S f(x,y)dxdy=1$
   - $P((X,Y)\in A)=\iint_A f(x,y)dxdy,\quad A\subseteq S$


### Partial Description: Mathematical Expectation

$$
E[u(X,Y)]=
\begin{cases}
\sum_{(x,y)\in S}u(x,y)f(x,y), & \text{discrete RV},\\
\iint_S u(x,y)f(x,y)dxdy, & \text{continuous RV}.
\end{cases}
$$

- Covariance and Correlation Coefficient

$$
Cov(X,Y)=E[(X-E[X])(Y-E[Y])]
$$

$$
\rho(X,Y)=\frac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}},\quad |\rho|\le 1
$$


### Covariance and Correlation Coefficient

1. $Cov(X,Y)>0$, $(X-E[X])$ and $(Y-E[Y])$ tend to have the same sign; $\rho=1\Rightarrow X-E[X]=c(Y-E[Y])$ with $c>0$

2. $Cov(X,Y)<0$, $(X-E[X])$ and $(Y-E[Y])$ tend to have the opposite sign; $\rho=-1\Rightarrow X-E[X]=c(Y-E[Y])$ with $c<0$


### How to Derive Joint Distributions

1. by definition: go back to the original sample space, calculate
the probability, and then derive the joint pmf or pdf

2. independent RV: the joint pmf or pdf is the product of the
marginal ones


### Independent RVs

X and Y are said to be independent if

$$
f(x,y)=f_X(x)f_Y(y)
$$

The implication of independent RVs: for any $A\subset S_X$ and $B\subset S_Y$, the two events $X\in A$ and $Y\in B$ are independent.

A necessary condition for X and Y to be independent

$$
S=S_X\times S_Y
$$

Independence $\Rightarrow$ Uncorrelation

1. The converse is not true in general.
2. The converse is however true for multivariate normal
(Gaussian) distribution.


### How to Derive Marginal Distributions

Given two discrete or continuous RVs (X,Y) taking values in S and their joint pmf or joint pdf $f(x,y)$, define accordingly the marginal pmf or marginal pdf to assign the probability for RV X:

$$
S_X=\{\text{all possible values of }X\},\quad S_Y(x)=\{y|(x,y)\in S\},\quad \text{for }x\in S_X
$$

$$
S_Y=\{\text{all possible values of }Y\},\quad S_X(y)=\{x|(x,y)\in S\},\quad \text{for }y\in S_Y
$$

1. marginal pmf for discrete RV: $f_X(x):S_X\to(0,1]$

$$
f_X(x)=\sum_{y\in S_Y(x)}f(x,y)
$$

2. marginal pdf for continuous RV: $f_X(x):S_X\to(0,\infty)$

$$
f_X(x)=\int_{S_Y(x)}f(x,y)dy
$$


### How to Derive Conditional Distributions

Conditional pmf and pdf

Given two discrete or continuous RVs (X,Y) taking values in S and their joint pmf or joint pdf $f(x,y)$, and marginal pmf or marginal pdf $f_X(x)$, define accordingly the conditional pmf or conditional pdf to assign the probability of events for RV Y given that X = x:

$$
h(y|x)=\frac{f(x,y)}{f_X(x)},\quad f_X(x)>0,\quad y\in S_Y(x)
$$

In particular, for $A\subseteq S_Y(x)$,

$$
P(Y\in A|X=x)=\sum_{y\in A}h(y|x),\quad \text{or}\quad \int_{y\in A}h(y|x)dy
$$

Conditional mathematical expectation

$$
E[u(Y)|X=x]=
\begin{cases}
\sum_{y\in S_Y(x)}u(y)h(y|x), & \text{discrete RV},\\
\int_{S_Y(x)}u(y)h(y|x)dy, & \text{continuous RV}.
\end{cases}
$$


### How to Calculate Mathematical Expectations?

- by definition
- by using the marginal and conditional distributions and their mathematical expectations

Recall that

$$
Cov(X,Y)=E(XY)-E(X)E(Y)
$$

Suppose that $E(X)$ and $E(Y)$ can be computed. Then, we can calculate $E(XY)$ through the conditional the marginal distribution.

$$
E(XY)=
\begin{cases}
\sum_{x\in S_X}xE(Y|X=x)f_X(x), & \text{discrete RV},\\
\int_{S_X}xE(Y|X=x)f_X(x)dx, & \text{continuous RV}.
\end{cases}
$$

$$
=E(XE(Y|X))=E(YE(X|Y))
$$


### Typical Bivariate Distribution: Trinomial Distribution

Description: The random experiment has three mutually exclusive and exhaustive outcomes:

- “perfect”,
- “second”
- “defective”

We repeat the experiment n independent times, and moreover, the probabilities

- $p_X$: the probability of “perfect”,
- $p_Y$: the probability of “second”
- $p_Z$: the probability of “defective”

remain the same for each repetition. Such n repetitions can be called a trinomial experiment.

For the trinomial experiment, we are interested in the number of perfects, the number of seconds and the number of defectives.

If $(X,Y)\sim Trinomial(n,p_X,p_Y)$, then

1. Joint pmf:

$$
f(x,y)=\frac{n!}{x!y!(n-x-y)!}p_X^xp_Y^y(1-p_X-p_Y)^{n-x-y},\quad (x,y)\in S,
$$

$$
S=\{(x,y)|x+y\le n,\ x=0,1,\cdots,n,\ y=0,1,\cdots,n\}
$$

2. Marginal distribution is binomial: $X\sim b(n,p_X)$ and $Y\sim b(n,p_Y)$

3. Conditional distribution is binomial:

$$
Y|X=x\sim b\left(n-x,\frac{p_Y}{1-p_X}\right),\quad X|Y=y\sim b\left(n-y,\frac{p_X}{1-p_Y}\right)
$$

4. Covariance and correlation coefficient:

$$
Cov(X,Y)=-np_Xp_Y
$$


### Typical Bivariate Distribution: Normal Distribution

**Definition:**

Let X and Y be 2 continuous RVs and have the joint pdf

$$
f(x,y)=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[-\frac{1}{2}q(x,y)\right],\quad x\in R,\ y\in R
$$

where $|\rho|<1$ and

$$
q(x,y)=\frac{1}{1-\rho^2}\left[\left(\frac{x-\mu_X}{\sigma_X}\right)^2-2\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\left(\frac{y-\mu_Y}{\sigma_Y}\right)+\left(\frac{y-\mu_Y}{\sigma_Y}\right)^2\right]\ge 0
$$

Then X and Y are said to be bivariate normally distributed.

Key components: Scaled exponential function with a quadratic and negative function as its exponent.


1. Marginal distribution is normal

$$
X\sim N(\mu_X,\sigma_X^2)\quad \text{and}\quad Y\sim N(\mu_Y,\sigma_Y^2)
$$

2. Conditional distribution is normal
given X = x, Y is normally distribution with

$$
E[Y|X=x]=\mu_Y+\rho\sigma_Y\frac{x-\mu_X}{\sigma_X},\quad Var(Y|X=x)=(1-\rho^2)\sigma_Y^2.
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
- for finite $n\in N$ and for $n\to\infty$

### Why to Study Multivariate RV?

- the outcome of a random experiment is a tuple of several scalars.
- to study several random phenomena jointly whose outcome is a scalar, or equivalently, to study several univariate RVs jointly

### Full and Partial Description

Full Description: Joint pmf and pdf

1. pmf for discrete RV: $f(x_1,\cdots,x_n):S\to(0,1]$
   - $f(x_1,\cdots,x_n)>0,\ (x_1,\cdots,x_n)\in S$
   - $\sum_{(x_1,\cdots,x_n)\in S}f(x_1,\cdots,x_n)=1$
   - $P((X_1,\cdots,X_n)\in A)=\sum_{(x_1,\cdots,x_n)\in A}f(x_1,\cdots,x_n),\quad A\subset S$

2. pdf for continuous RV: $f(x_1,\cdots,x_n):S\to(0,\infty)$
   - $f(x_1,\cdots,x_n)>0,\ (x_1,\cdots,x_n)\in S$
   - $\int_S f(x_1,\cdots,x_n)dx_1,\cdots,dx_n=1$
   - $P((X_1,\cdots,X_n)\in A)=\int_A f(x_1,\cdots,x_n)dx_1,\cdots,dx_n,\quad A\subset S$

Partial Description: Mathematical expectation of a function $u(X_1,X_2,\cdots,X_n)$

$$
E[u(X_1,X_2,\cdots,X_n)]=
\begin{cases}
\sum_{(x_1,\cdots,x_n)\in S}u(x_1,\cdots,x_n)\cdot f(x_1,\cdots,x_n), & \text{discrete RVs},\\
\int_S u(x_1,\cdots,x_n)f(x_1,\cdots,x_n)dx_1,\cdots,dx_n, & \text{continuous RV}.
\end{cases}
$$

Note: Mathematical Expectation is a linear operator.


### How to Derive Joint Distributions

1. by definition: go back to the original sample space, calculate
the probability, and then derive the joint pmf or pdf, which is in general very complicated

2. independent RV: the joint pmf or pdf is the product of the
marginal ones and it is thus in general assumed that the multivariate RVs $X_1,\cdots,X_n$ are independent

As a result of the independence of $X_1,\cdots,X_n$, it is easier to derive

- marginal and conditional distributions, which are same
- mathematical expectation, which involves single summation or integral

### Independent RVs

RVs $X_1,X_2,\cdots,X_n$ are said to be independent if

$$
f(x_1,x_2,\cdots,x_n)=f_{X_1}(x_1)f_{X_2}(x_2)\cdots f_{X_n}(x_n)
$$

A necessary condition for $X_1,X_2,\cdots,X_n$ to be independent

$$
S=S_{X_1}\times\cdots\times S_{X_n}
$$

Random sample of size n from a common distribution: n independent and identically distributed, i.i.d., RVs $X_1,X_2,\cdots,X_n$.


### Functions of One RV

- by definition

Assume $Y=u(X)$ have an inverse function $X=v(Y)$ and for continuous case, further assume $Y=u(X)$ is strictly increasing or decreasing and $v'(y)$ exists. Then the pmf or pdf of Y is

$$
g(y)=
\begin{cases}
f(v(y)), & y\in u(S)\quad \text{discrete RV},\\
f(v(y))|v'(y)|, & y\in u(S)\quad \text{continuous RV}.
\end{cases}
$$

For continuous RV:

1. cdf of Y : $G(y)=P(Y\le y), y\in u(S)$
2. pdf of Y : $g(y)=G'(y), y\in u(S)$
Note: You need to check whether the assumptions hold before you apply the above formulas!


### Functions of $n\in N$ Independent RVs

- by definition
- by mgf technique
**Theorem 5.3-1:**

Assume $X_1,X_2,\cdots,X_n$ are independent and $Y=u_1(X_1)u_2(X_2)\cdots u_n(X_n)$. If $E[u_i(X_i)], i=1,2,\cdots,n$, exist, then

$$
E(Y)=E[u_1(X_1)\cdots u_n(X_n)]=E[u_1(X_1)]\cdots E[u_n(X_n)]
$$


**Theorem 5.3-2:**

If $X_1,X_2,\cdots,X_n$ are independent RVs with respective means $\mu_1,\mu_2,\cdots,\mu_n$ and variances $\sigma_1^2,\sigma_2^2,\cdots,\sigma_n^2$, then the mean and the variance of

$$
Y=\sum_{i=1}^{n}a_iX_i,
$$

where $a_1,a_2,\cdots,a_n$ are constants, are, respectively,

$$
E(Y)=\sum_{i=1}^{n}a_i\mu_i\quad \text{and}\quad Var(Y)=\sum_{i=1}^{n}a_i^2\sigma_i^2.
$$


### Sample Mean and Sample Variance

Let $X_1,X_2,\cdots,X_n$ be independent and identically distributed with mean $\mu$ and variance $\sigma^2$. Then

- the sample mean is defined as

$$
\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i,
$$

and an estimator of mean $\mu$, because $E(\bar X)=\mu$.

- the sample variance is defined as

$$
S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2,
$$

and an estimator of the variance $\sigma^2$, because $E(S^2)=\sigma^2$.

### Functions of $n\in N$ Independent RVs: Moment Generating

Function Technique

Mgf, if exists, uniquely determines the distribution of the RV. So distribution of a RV can be found through its mgf, e.g., normal or Gaussian $N(\mu,\sigma^2)$:

$$
M(t)=\exp\left(\mu t+\frac{1}{2}\sigma^2t^2\right)
$$

**Theorem 5.4-1:**

If $X_1,X_2,\cdots,X_n$ are independent RVs with respective moment generating functions $M_{X_i}(t), i=1,2,3,\cdots,n$, where $-h_i<t<h_i, i=1,2,\cdots,n$, for positive numbers $h_i, i=1,2,\cdots,n$, then the moment-generating function of

$$
Y=\sum_{i=1}^{n}a_iX_i
$$

is

$$
M_Y(t)=\prod_{i=1}^{n}M_{X_i}(a_it),\quad \text{where }-h_i<a_it<h_i,\ i=1,2,\cdots,n.
$$


### Functions of $n\in N$ Independent $\chi^2$ RVs

**Theorem 5.4-2:**

Let $X_1,X_2,\cdots,X_n$ be independent chi-square RVs with $r_1,r_2,\cdots,r_n$ degrees of freedom, respectively. Then $Y=X_1+X_2+\cdots+X_n$ is $\chi^2(r_1+r_2+\cdots+r_n)$.

Corollary 5.4-2

Let $Z_1,Z_2,\cdots,Z_n$ have standard normal distributions, $N(0,1)$. If these RVs are independent, then $W=Z_1^2+Z_2^2+\cdots+Z_n^2$ has a distribution that is $\chi^2(n)$.


### Functions of $n\in N$ Independent Normal RVs(1/2)

**Theorem 5.5-1:**

If $X_1,X_2,\cdots,X_n$ are n independent normal variables with means $\mu_1,\mu_2,\cdots,\mu_n$ and variances $\sigma_1^2,\sigma_2^2,\cdots,\sigma_n^2$, respectively, then

$$
Y=\sum_{i=1}^{n}a_iX_i
$$

has the normal distribution

$$
Y\sim N\left(\sum_{i=1}^{n}a_i\mu_i,\sum_{i=1}^{n}a_i^2\sigma_i^2\right)
$$


**Theorem 5.5-2:**

Let $X_1,X_2,\cdots,X_n$ be a random sample of size n from the normal distribution $N(\mu,\sigma^2)$. Then the sample mean $\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i$ and the sample variance $S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2$ are independent, and

$$
\frac{(n-1)S^2}{\sigma^2}=\sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)
$$

$$
\sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)
$$

$$
\sum_{i=1}^{n}\left(\frac{X_i-\mu}{\sigma}\right)^2\sim \chi^2(n)
$$


### Functions of $n\in N$ Independent Normal RVs(2/2)

**Theorem 5.5-3 (Student’s t distribution):**

Let

$$
T=\frac{Z}{\sqrt{U/r}}
$$

where $Z\sim N(0,1), U\sim \chi^2(r)$, and Z and U are independent. Then T has a student’s t distribution

$$
f(t)=\frac{\Gamma\left(\frac{r+1}{2}\right)}{\sqrt{\pi r}\Gamma\left(\frac{r}{2}\right)}\frac{1}{\left(1+\frac{t^2}{r}\right)^{(r+1)/2}},\quad -\infty<t<\infty
$$

Student’s t distribution is a heavy tailed distribution in contrast with the normal distribution.


$$
T=\frac{\frac{\bar X-\mu}{\sigma/\sqrt{n}}}{\sqrt{\frac{(n-1)S^2}{\sigma^2}/(n-1)}}=\frac{\bar X-\mu}{S/\sqrt{n}}\sim t(n-1)
$$

$$
\frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1)
$$


### Functions of $n\to\infty$ Independent RVs

How to measure the closeness between two RVs? Probability or mathematical expectation

Convergence of sequence of RVs $\{Z_n\}$ is defined through convergence of sequence of numbers, i.e.,

$$
\lim_{n\to\infty}a_n=a
$$

- convergence in distribution $(Z_n\xrightarrow{d}Z)$: $a_n=P(Z_n\le z)$ and $a=P(Z\le z)$, for $z\in R$ at which $P(Z\le z)$ is continuous
- convergence in probability $(Z_n\xrightarrow{p}Z)$: $a_n=P(|Z_n-Z|\ge \epsilon)$ and $a=0$, for any $\epsilon>0$


### Central Limit Theorem (CLT)

**CLT:**

Let $\bar X$ be the sample mean of the random sample of size n, $X_1,X_2,\cdots,X_n$ from a distribution with a finite mean $\mu$ and a finite nonzero variance $\sigma^2$, then as $n\to\infty$, the sequence of RVs

$$
\frac{\bar X-\mu}{\sigma/\sqrt{n}}\xrightarrow{d}N(0,1).
$$

Practical use of CLT: for large n,

- $\frac{\bar X-\mu}{\sigma/\sqrt{n}}$ can be approximated by $N(0,1)$.
- $\bar X$ can be approximated by $N\left(\mu,\frac{\sigma^2}{n}\right)$.
- $\sum_{i=1}^{n}X_i$ can be approximated by $N(n\mu,n\sigma^2)$.

### Practical use of CLT

Table: Approximate Probabilities for Large n

| Probability Approximation | Approximate Distribution |
|---|---|
| $P\left(a\le \frac{\bar X-\mu}{\sigma/\sqrt{n}}\le b\right)\approx P(a\le Z\le b)$ | $Z\sim N(0,1)$ |
| $P(a\le \bar X\le b)\approx P(a\le Z\le b)$ | $Z\sim N\left(\mu,\frac{\sigma^2}{n}\right)$ |
| $P\left(a\le \sum_{i=1}^{n}X_i\le b\right)\approx P(a\le Z\le b)$ | $Z\sim N(n\mu,n\sigma^2)$ |

Then recall that if $Z\sim N(\mu,\sigma^2)$

$$
P(a\le Z\le b)=P\left(\frac{a-\mu}{\sigma}\le \frac{Z-\mu}{\sigma}\le \frac{b-\mu}{\sigma}\right)=\Phi\left(\frac{b-\mu}{\sigma}\right)-\Phi\left(\frac{a-\mu}{\sigma}\right)
$$

where $\Phi(\cdot)$ is the cdf of $N(0,1)$.


### Approximation for discrete distribution

To find a continuous distribution whose pdf is “close” to the histogram of the discrete distribution.

Let $Y=\sum_{i=1}^{n}X_i$, where $X_1,\cdots,X_n$ are i.i.d. random sample drawn from discrete distribution with mean $\mu$ and variance $\sigma^2$, then

$$
P(Y=k)\approx P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)
$$

discrete RV approximated by continuous RV

pmf $f(y)$

by CLT for large n, $Y=\sum_{i=1}^{n}X_i$ can be approximated by $Z\sim N(n\mu,n\sigma^2)$ in the sense that the pdf of Z is close to the histogram of Y

hard to calculate easy to calculate


### Chebyshev’s inequality

Chebyshev’s Inequality

If the RV X has a finite mean $\mu$ and finite nonzero variance $\sigma^2$, then for every $k\ge 1$,

$$
P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}
$$

Or equivalently, if $\epsilon=k\sigma$, then

$$
P(|X-\mu|\ge \epsilon)\le \frac{\sigma^2}{\epsilon^2}
$$


Graphical interpretation:

This links to the interpretation of $\sigma^2$: a measure of dispersion of the values that X can take with respect to its mean $\mu$.


### Law of Large Numbers (LLN)

Law of Large Numbers

Let $X_1,X_2,\cdots,X_n$ be a random sample of size n drawn from a distribution with finite mean $\mu$ and finite nonzero variance, and let $\bar X$ be the sample mean. Then $\bar X\xrightarrow{p}\mu$, i.e., for any $\epsilon>0$,

$$
\lim_{n\to\infty}P(|\bar X-\mu|\ge \epsilon)=0
$$


### Limiting mgf technique

Limiting mgf technique

Let $\{M_n(t)\}_{n=1}^{\infty}$ be a sequence of mgfs for t in an open interval around $t=0$. If $\lim_{n\to\infty}M_n(t)=M(t)$, for t in the open interval around $t=0$. Then the sequence of RVs

$$
Z_n\xrightarrow{d}Z,
$$

where $M_n(t)$ and $M(t)$ are mgfs of $Z_n$ and Z, respectively.

Convergence of $b(n,p)$

1. as $n\to\infty$ with $\lambda=np$ being a constant, and let $Z_n\sim b(n,p)$ and $Z\sim Poisson(\lambda)$, then $Z_n\xrightarrow{d}Z$.

2. as $n\to\infty$ with p being a constant, and let
$Z_n\sim b(n,p)$ and $Z\sim N(0,1)$, then

$$
\frac{Z_n/n-p}{\sqrt{p(1-p)/n}}\xrightarrow{d}Z
$$


### Backbone of Probability Theory

1. Set theory
2. Probability Axioms
3. Conditional Probability and Independent Events
4. RV
4.1 Univariate RV: pmf or pdf, cdf, mathematical expectations (mean, variance, mgf), typical distributions including the normal distribution

4.2 Bivariate RV: joint pmf or pdf, marginals, and conditionals, mathematical expectations (covariance, correlation coefficient), typical distributions including the normal distribution

4.3 Multivariate RV (n independent RVs): Theorem 5.3-1, functions of $n\in N$ independent RVs, convergence of sequence of RVs, functions of $n\to\infty$ independent RVs, CLT, LLN


### Final Exam

- The exam will cover Chapters 1-5, excluding Sections 3.4, 5.2
- The final exam contains 10 regular questions, which are in the similar format of the ones in the assignments. Among the 10 questions, 5 of them are taken from the assignments.
- You are allowed to bring ONE sheet of A4 paper, on which you can write/draw anything you want, but all notes on the paper must be hand-written by yourself (you can print out on a blank A4 paper your own notes hand-written on ipad or the similar, but it is NOT allowed to print out other‘s notes).
- The questions are designed to test your understanding and critical thinking of the key concepts/techniques/results in the probability theory, but NOT your capabilities to calculate complicate derivatives, integrals, and etc.
- Tables of probabilities for distributions will be provided, and calculators are allowed in the exam.
- You can bring a non-electronic dictionary, but no mathematical formula, notations, etc should be found in your dictionary.

