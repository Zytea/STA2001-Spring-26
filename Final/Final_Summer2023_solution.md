# STA 2001 Final Exam Summer 2023 Solutions

## 1.

Solution: This question tests the linear transformation of a uniform random variable.

(a) Since

$$
W=a+(b-a)Y,\qquad a<b,
$$

we have, for any real number \(w\),

$$
F_W(w)=P(W\le w)
=P(a+(b-a)Y\le w)
=P\left(Y\le \frac{w-a}{b-a}\right).
$$

Because \(Y\sim U(0,1)\),

$$
F_W(w)=
\begin{cases}
0, & w\le a,\\[4pt]
\dfrac{w-a}{b-a}, & a<w<b,\\[8pt]
1, & w\ge b.
\end{cases}
$$

(b) The cdf above is the cdf of a uniform distribution on \((a,b)\). Hence

$$
W\sim U(a,b).
$$

## 2.

Solution: This question tests the mean and variance of a sample mean and the central limit theorem.

Let \(\overline X\) be the sample mean of \(n=30\) independent observations.

(a)

$$
E(\overline X)=E(X)=24.43.
$$

(b)

$$
\operatorname{Var}(\overline X)=\frac{\operatorname{Var}(X)}{n}
=\frac{2.20}{30}
=0.0733.
$$

(c) By the central limit theorem,

$$
\overline X\approx N\left(24.43,\frac{2.20}{30}\right).
$$

Thus

$$
P(24.17\le \overline X\le 24.82)
\approx
P\left(
\frac{24.17-24.43}{\sqrt{2.20/30}}
\le Z\le
\frac{24.82-24.43}{\sqrt{2.20/30}}
\right).
$$

The two standardized values are

$$
z_1\approx -0.96,\qquad z_2\approx 1.44.
$$

Therefore,

$$
P(24.17\le \overline X\le 24.82)
\approx \Phi(1.44)-\Phi(-0.96)
\approx 0.9251-0.1685
=0.7566.
$$

## 3.

Solution: This question tests joint pmfs, marginal distributions, covariance, and correlation.

The support points are

$$
(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),(3,0),(3,1),(3,2).
$$

(a) We normalize the joint pmf:

$$
\sum_{x=0}^3\sum_{\substack{y=0,1,2\\ y\le x}}
(x+1)(4-x)(y+1)(3-y)=154.
$$

Hence

$$
c=\frac1{154}.
$$

(b) The marginal pmf of \(X\) is

$$
P(X=0)=\frac6{77},\quad
P(X=1)=\frac{21}{77},\quad
P(X=2)=\frac{30}{77},\quad
P(X=3)=\frac{20}{77}.
$$

Thus

$$
\mu_X=E(X)=\frac{141}{77},
$$

and

$$
E(X^2)=\frac{321}{77}.
$$

Therefore,

$$
\sigma_X^2
=\operatorname{Var}(X)
=\frac{321}{77}-\left(\frac{141}{77}\right)^2
=\frac{4836}{5929}
\approx 0.8157.
$$

(c) The marginal pmf of \(Y\) is

$$
P(Y=0)=\frac{30}{77},\quad
P(Y=1)=\frac{32}{77},\quad
P(Y=2)=\frac{15}{77}.
$$

Thus

$$
\mu_Y=E(Y)=\frac{62}{77},
$$

and

$$
E(Y^2)=\frac{92}{77}.
$$

Therefore,

$$
\sigma_Y^2
=\operatorname{Var}(Y)
=\frac{92}{77}-\left(\frac{62}{77}\right)^2
=\frac{3240}{5929}
\approx 0.5465.
$$

(d) First compute

$$
E(XY)=\sum_{x,y}xy f(x,y)=\frac{12}{7}.
$$

Hence

$$
\operatorname{Cov}(X,Y)
=E(XY)-E(X)E(Y)
=\frac{12}{7}-\frac{141}{77}\cdot \frac{62}{77}
=\frac{1422}{5929}
\approx 0.2398.
$$

(e) The correlation coefficient is

$$
\rho
=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}
=
\frac{1422/5929}
{\sqrt{(4836/5929)(3240/5929)}}
=\frac{1422}{\sqrt{4836\cdot 3240}}
\approx 0.3592.
$$

## 4.

Solution: This question tests the change-of-variable formula and moments obtained from an mgf.

(a) Since \(Y=e^X\), we have \(X=\ln Y\). For \(y>0\),

$$
\frac{dx}{dy}=\frac1y.
$$

Using the change-of-variable formula,

$$
g(y)=f_X(\ln y)\left|\frac{d}{dy}\ln y\right|.
$$

Since \(X\sim N(\mu,\sigma^2)\),

$$
g(y)=
\frac1{y\sqrt{2\pi\sigma^2}}
\exp\left\{-\frac{(\ln y-\mu)^2}{2\sigma^2}\right\},
\qquad 0<y<\infty.
$$

(b) Since \(Y=e^X\),

$$
E(Y)=E(e^X)=M_X(1).
$$

Using

$$
M_X(t)=\exp\left(\mu t+\frac{\sigma^2t^2}{2}\right),
$$

we get

$$
E(Y)=M_X(1)=\exp\left(\mu+\frac{\sigma^2}{2}\right).
$$

Similarly,

$$
E(Y^2)=E(e^{2X})=M_X(2)
=\exp(2\mu+2\sigma^2).
$$

Therefore,

$$
\operatorname{Var}(Y)
=E(Y^2)-[E(Y)]^2
=e^{2\mu+2\sigma^2}-e^{2\mu+\sigma^2}
=e^{2\mu+\sigma^2}(e^{\sigma^2}-1).
$$

## 5.

Solution: This question tests the central limit theorem and the chi-square distribution.

If \(Y\sim \chi^2(n)\), then we may write

$$
Y=Z_1^2+Z_2^2+\cdots+Z_n^2,
$$

where \(Z_1,\ldots,Z_n\) are independent standard normal random variables.

Let

$$
U_i=Z_i^2.
$$

Then \(U_1,\ldots,U_n\) are i.i.d. \(\chi^2(1)\) random variables with

$$
E(U_i)=1,\qquad \operatorname{Var}(U_i)=2.
$$

Therefore,

$$
W=\frac{Y-n}{\sqrt{2n}}
=\frac{\sum_{i=1}^n U_i-n}{\sqrt{2n}}
=\frac{\sum_{i=1}^n (U_i-1)}{\sqrt{2n}}.
$$

By the central limit theorem,

$$
\frac{\sum_{i=1}^n (U_i-1)}{\sqrt{n\cdot 2}}
\xrightarrow{d} N(0,1).
$$

Thus the limiting cdf of \(W\) is the standard normal cdf:

$$
\lim_{n\to\infty}P(W\le w)=\Phi(w).
$$

## 6.

Solution: This question tests Bernoulli trials and Chebyshev's inequality.

Since each \(X_i\) is uniformly distributed on \(\{0,1\}\),

$$
P(X_i=0)=P(X_i=1)=\frac12.
$$

(a) The all-one sequence fixes every coordinate to be \(1\). Hence

$$
P(X_1=\cdots=X_n=1)=\left(\frac12\right)^n.
$$

(b) The alternating sequence with \(1\)'s on odd positions and \(0\)'s on even positions also fixes every coordinate. Hence

$$
P(X_i=1\text{ if }i\text{ is odd, and }X_i=0\text{ if }i\text{ is even})
=\left(\frac12\right)^n.
$$

(c) Let

$$
Y=\sum_{i=1}^n X_i.
$$

Then

$$
Y\sim \operatorname{Binomial}\left(n,\frac12\right),
$$

so

$$
E(Y)=\frac n2,\qquad \operatorname{Var}(Y)=\frac n4.
$$

For any \(\epsilon>0\),

$$
P\left(Y\notin \left(n\left(\frac12-\epsilon\right),n\left(\frac12+\epsilon\right)\right)\right)
=P\left(\left|Y-\frac n2\right|\ge n\epsilon\right).
$$

By Chebyshev's inequality,

$$
P\left(\left|Y-\frac n2\right|\ge n\epsilon\right)
\le
\frac{\operatorname{Var}(Y)}{n^2\epsilon^2}
=\frac{1}{4n\epsilon^2}.
$$

Choose \(n\) sufficiently large so that

$$
\frac1{4n\epsilon^2}\le \epsilon,
$$

for example \(n\ge 1/(4\epsilon^3)\). Then

$$
P\left(Y\in \left(n\left(\frac12-\epsilon\right),n\left(\frac12+\epsilon\right)\right)\right)
\ge 1-\epsilon.
$$

## 7.

Solution: This question tests order statistics for exponential random variables.

For \(y>0\),

$$
P(Y>y)=P(X_1>y,X_2>y,X_3>y).
$$

Since the \(X_i\)'s are independent and each has pdf \(e^{-x}\), \(x>0\), each \(X_i\sim \operatorname{Exponential}(1)\). Therefore,

$$
P(X_i>y)=e^{-y}.
$$

Hence

$$
P(Y>y)=e^{-y}e^{-y}e^{-y}=e^{-3y}.
$$

(a) Thus the cdf of \(Y\) is

$$
F_Y(y)=1-e^{-3y},\qquad y>0.
$$

Differentiating gives the pdf

$$
f_Y(y)=3e^{-3y},\qquad y>0,
$$

and \(f_Y(y)=0\) otherwise.

(b) Since \(Y\sim \operatorname{Exponential}(3)\),

$$
E(Y)=\frac13.
$$

## 8.

Solution: This question tests the multinomial distribution and conditional binomial distribution.

Let \(X\) be the number of threes and \(Y\) be the number of fives in 42 independent rolls.

(a) Given \(Y=y\), there are \(42-y\) rolls that are not fives. Conditional on a roll not being five, the probability that it is a three is

$$
P(\text{three}\mid \text{not five})
=\frac{1/6}{5/6}
=\frac15.
$$

Therefore,

$$
X\mid Y=y\sim \operatorname{Binomial}\left(42-y,\frac15\right).
$$

The conditional pmf is

$$
P(X=x\mid Y=y)
=\binom{42-y}{x}
\left(\frac15\right)^x
\left(\frac45\right)^{42-y-x},
$$

where \(x=0,1,\ldots,42-y\).

(b) The pair \((X,Y)\) follows a trinomial distribution. Thus

$$
P(X=x,Y=y)
=
\frac{42!}{x!y!(42-x-y)!}
\left(\frac16\right)^x
\left(\frac16\right)^y
\left(\frac46\right)^{42-x-y},
$$

where \(x,y\ge 0\) and \(x+y\le 42\).

## 9.

Solution: This question tests sums of independent Poisson random variables and conditional distributions.

(a) For \(m=0,1,2,\ldots\),

$$
P(Y=m)
=P(X_1+X_2=m)
=\sum_{k=0}^m P(X_1=k)P(X_2=m-k).
$$

Using independence,

$$
P(Y=m)
=\sum_{k=0}^m
e^{-\lambda_1}\frac{\lambda_1^k}{k!}
e^{-\lambda_2}\frac{\lambda_2^{m-k}}{(m-k)!}.
$$

Therefore,

$$
P(Y=m)
=e^{-(\lambda_1+\lambda_2)}
\frac1{m!}
\sum_{k=0}^m
\binom mk
\lambda_1^k\lambda_2^{m-k}.
$$

By the binomial theorem,

$$
P(Y=m)
=e^{-(\lambda_1+\lambda_2)}
\frac{(\lambda_1+\lambda_2)^m}{m!}.
$$

Hence

$$
Y\sim \operatorname{Poisson}(\lambda_1+\lambda_2).
$$

(b)

$$
\operatorname{Cov}(X_1,Y)
=\operatorname{Cov}(X_1,X_1+X_2)
=\operatorname{Var}(X_1)+\operatorname{Cov}(X_1,X_2).
$$

Since \(X_1\) and \(X_2\) are independent,

$$
\operatorname{Cov}(X_1,X_2)=0.
$$

Also,

$$
\operatorname{Var}(X_1)=\lambda_1,\qquad
\operatorname{Var}(Y)=\lambda_1+\lambda_2.
$$

Thus

$$
\rho_{X_1,Y}
=\frac{\operatorname{Cov}(X_1,Y)}
{\sqrt{\operatorname{Var}(X_1)\operatorname{Var}(Y)}}
=\frac{\lambda_1}{\sqrt{\lambda_1(\lambda_1+\lambda_2)}}
=\sqrt{\frac{\lambda_1}{\lambda_1+\lambda_2}}.
$$

(c) For nonnegative integers \(k_1,k_2\), conditioned on \(Y=m\),

$$
P(X_1=k_1,X_2=k_2\mid Y=m)=0
$$

unless \(k_1+k_2=m\). If \(k_1+k_2=m\), then

$$
P(X_1=k_1,X_2=k_2\mid Y=m)
=
\frac{P(X_1=k_1,X_2=k_2)}{P(Y=m)}.
$$

Therefore,

$$
P(X_1=k_1,X_2=k_2\mid Y=m)
=
\frac{
e^{-\lambda_1}\lambda_1^{k_1}/k_1!\,
e^{-\lambda_2}\lambda_2^{k_2}/k_2!
}{
e^{-(\lambda_1+\lambda_2)}
(\lambda_1+\lambda_2)^m/m!
}.
$$

Thus

$$
P(X_1=k_1,X_2=k_2\mid Y=m)
=
\frac{m!}{k_1!k_2!}
\left(\frac{\lambda_1}{\lambda_1+\lambda_2}\right)^{k_1}
\left(\frac{\lambda_2}{\lambda_1+\lambda_2}\right)^{k_2},
$$

where \(k_1,k_2\ge 0\) and \(k_1+k_2=m\).

Equivalently,

$$
X_1\mid Y=m\sim
\operatorname{Binomial}\left(m,\frac{\lambda_1}{\lambda_1+\lambda_2}\right),
\qquad X_2=m-X_1.
$$

## 10.

Solution: This question tests the \(t\) distribution and transformations of normal random variables.

(a) Since

$$
Z_2^2+Z_3^2\sim \chi^2(2),
$$

and \(Z_1\) is independent of \(Z_2^2+Z_3^2\), we have

$$
W=\frac{Z_1}{\sqrt{(Z_2^2+Z_3^2)/2}}\sim t(2).
$$

(b) Let

$$
T=\frac{Z_1}{\sqrt{Z_2^2}}=\frac{Z_1}{|Z_2|}.
$$

Then \(T\sim t(1)\). Using the density formula for the \(t\) distribution with one degree of freedom,

$$
f_T(t)
=
\frac{\Gamma(1)}
{\sqrt{\pi}\Gamma(1/2)}
(1+t^2)^{-1}
=\frac1{\pi(1+t^2)},
\qquad -\infty<t<\infty.
$$

Now

$$
V=\frac{Z_1}{\sqrt{(Z_1^2+Z_2^2)/2}}
=\frac{\sqrt2 Z_1}{\sqrt{Z_1^2+Z_2^2}}
=\frac{\sqrt2 T}{\sqrt{1+T^2}}.
$$

The transformation

$$
v=\frac{\sqrt2 t}{\sqrt{1+t^2}}
$$

maps \((-\infty,\infty)\) to \((-\sqrt2,\sqrt2)\). Its inverse is

$$
t=\frac{v}{\sqrt{2-v^2}},
\qquad -\sqrt2<v<\sqrt2.
$$

Also,

$$
\left|\frac{dt}{dv}\right|
=\frac{2}{(2-v^2)^{3/2}}.
$$

Thus

$$
f_V(v)
=f_T\left(\frac{v}{\sqrt{2-v^2}}\right)
\left|\frac{dt}{dv}\right|.
$$

Since

$$
1+\left(\frac{v}{\sqrt{2-v^2}}\right)^2
=\frac2{2-v^2},
$$

we obtain

$$
f_V(v)
=
\frac1{\pi\cdot 2/(2-v^2)}
\cdot
\frac2{(2-v^2)^{3/2}}
=
\frac1{\pi\sqrt{2-v^2}},
$$

for

$$
-\sqrt2<v<\sqrt2.
$$

Therefore,

$$
f_V(v)=
\frac1{\pi\sqrt{2-v^2}},
\qquad -\sqrt2<v<\sqrt2.
$$
