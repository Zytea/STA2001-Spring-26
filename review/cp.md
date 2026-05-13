# Cheat Sheet

## (I). Probability

### 1. Prob.

$$
P(A)=\lim_{n\to\infty}\frac{N(A)}{n}
$$

Axioms:

$$
P(A)\ge 0,\qquad P(S)=1
$$

If \(A_i\)'s are mutually exclusive:

$$
P\left(\bigcup_{i=1}^{\infty}A_i\right)
=
\sum_{i=1}^{\infty}P(A_i)
$$

### 2. Counting

| Sampling type | Replacement | Count |
|---|---:|---:|
| Ordered | without | \({}_nP_r\) |
| Ordered | with | \(n^r\) |
| Unordered | without | \(\binom{n}{r}\) |
| Unordered | with | \(\binom{n+r-1}{r}\) |

### 3. Conditional

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}
$$

Independent relation:

$$
P(A)=\frac{P(A\cap B)}{P(B)}
$$

Bayes:

$$
P(B_k\mid A_i)
=
\frac{
P(B_k)P(A_i\mid B_k)
}{
\sum_{j=1}^{m}P(B_j)P(A_i\mid B_j)
}
$$

Labels:

- posterior: \(P(B_k\mid A_i)\)
- prior: \(P(B_k)\)
- likelihood: \(P(A_i\mid B_k)\)
- marginal: \(\sum_{j=1}^{m}P(B_j)P(A_i\mid B_j)\)

Pairwise / mutual independence note:

$$
P(A\cap B\cap C)=P(A)P(B)P(C)
$$

## (II). RV

### 1. RV

$$
X:S\to \bar S\subseteq \mathbb R
$$

- \(\bar S\) countably finite / countably infinite \(\Rightarrow\) discrete
- \(\bar S\) uncountable \(\Rightarrow\) continuous

$$
P(X\in A)
=
P_S\left(\{s\mid X(s)\in A,\ s\in S\}\right)
$$

PMF / PDF notes:

$$
\bar S\to [0,1]\quad \text{pmf}
$$

$$
\bar S\to [0,\infty)\quad \text{pdf}
$$

PDF conditions:

$$
f\ge 0,\qquad \int f=1,\qquad P(A)=\int_A f
$$

### 2. Line graph & histogram

### 3. CDF

$$
P(a\le X\le b)
=
\int_a^b f(x)\,dx
=
F(b)-F(a)
$$

### 4. Expectation and transforms

$$
E[g(X)]
=
\int_S g(x)f(x)\,dx
$$

$$
g(x)=
\begin{cases}
X &\to \text{mean}\\
(X-E[X])^2 &\to \mathrm{Var}\equiv E[X^2]-E^2[X]\\
X^n &\to n\text{th moment}\\
e^{tx},\ |t|<h &\to \text{MGF: } M^{(r)}(0)=E[X^r]
\end{cases}
$$

### 5. \(100p\)-th percentile / upper tail

$$
P(X\le x_p)=p
$$

The upper \(100\alpha\):

$$
P(X\ge z_\alpha)=\alpha
$$

### 

# (III). Univariate Random Distributions

| Distribution | pdf / pmf | mgf | mean | Var | Right-affiliated notes |
|---|---|---|---:|---:|---|
| Binomial  <br> \((n=1\to \mathrm{Bern})\) | \(\displaystyle \binom{n}{x}p^x(1-p)^{n-x}\) <br> \(x=0,1,\ldots\) | \(\displaystyle (1-p+pe^t)^n\) | \(np\) | \(np(1-p)\) | \(X=\#\) success of \(n\) Ber |
| Negative Bino  <br> \((r=1\to \mathrm{Geo})\) | \(\displaystyle \binom{x-1}{r-1}p^r(1-p)^{x-r}\) <br> \(x=r,r+1,\ldots\) | \(\displaystyle \left(\frac{pe^t}{1-(1-p)e^t}\right)^r\) <br> \((1-p)e^t<1\) | \(\displaystyle \frac{r}{p}\) | \(\displaystyle \frac{r(1-p)}{p^2}\) | \(X=\) trial of \(r\)th success of Ber <br> Geo: \(\begin{cases} f(x)=p(1-p)^{x-1}\\ F(x)=1-(1-p)^x \end{cases}\) |
| Poisson | \(\displaystyle \frac{\lambda^x e^{-\lambda}}{x!}\) <br> \(x=0,1,\ldots\) | \(\displaystyle e^{\lambda(e^t-1)}\) | \(\lambda\) | \(\lambda\) | \(X_{\text{occur}}\) in a unit \(I\) <br> \(\displaystyle \binom{n}{k}p^k(1-p)^{n-k}\simeq \frac{(np)^k}{k!}e^{-np}\) |
| Gamma  <br> \((\alpha=1,\ \mathrm{Expon})\) <br> \((\theta=2,\ \alpha=\nu/2,\ \chi^2)\) | \(\displaystyle \frac{1}{\Gamma(\alpha)\theta^\alpha}x^{\alpha-1}e^{-x/\theta}\) <br> \(x\in \mathbb R^+\) | \(\displaystyle \frac{1}{(1-\theta t)^\alpha}\) <br> \(t<\frac{1}{\theta}\) | \(\alpha\theta\) | \(\alpha\theta^2\) | \(T_{\text{until }\alpha\text{th occur}}\) in APP <br> \(\displaystyle \Gamma(t)=\int_0^\infty y^{t-1}e^{-y}\,dy\)<br> Expon: \(\begin{cases} f(x)=\frac1\theta e^{-x/\theta}\\ F(x)=1-e^{-x/\theta} \end{cases}\) <br> Gamma: \(\begin{cases} f(x)=\frac{\lambda^\alpha x^{\alpha-1}}{(\alpha-1)!}e^{-\lambda x}\\ F(x)=1-\sum_{k=0}^{\alpha-1}\frac{(\lambda x)^k e^{-\lambda x}}{k!} \end{cases}\) |
| Normal  <br> \((\mu=0,\ \sigma^2=1,\ \mathrm{Std})\) | \(\displaystyle \frac{1}{\sqrt{2\pi}\sigma}e^{-\frac12\left(\frac{x-\mu}{\sigma}\right)^2}\) | \(\displaystyle e^{\mu t+\frac{\sigma^2t^2}{2}}\) | \(\mu\) | \(\sigma^2\) | \(z_{0.05}=1.645\) <br> \(z_{0.025}=1.960\) <br> \(\displaystyle \frac{X-\mu}{\sigma}\sim N(0,1)\) <br> \(\displaystyle \left(\frac{X-\mu}{\sigma}\right)^2\sim \chi^2(1)\) <br> \(\displaystyle X\sim N(\mu,\sigma^2)\) <br> \(\chi^2:\begin{cases} f(x)=\frac{1}{\Gamma(r/2)2^{r/2}}x^{r/2-1}e^{-x/2}\\ \mu=r,\quad \sigma^2=2r\\ M(t)=(1-2t)^{-r/2} \end{cases}\) |
| Uniform | \(\displaystyle \frac{1}{b-a}\) | \(\displaystyle \begin{cases} \frac{e^{tb}-e^{ta}}{t(b-a)}, & t\ne0\\ 1, & t=0 \end{cases}\) | \(\displaystyle \frac{a+b}{2}\) | \(\displaystyle \frac{(b-a)^2}{12}\) |  |
| Uniform (Discrete) | \(\displaystyle \frac{1}{b-a+1}\) | \(\displaystyle \begin{cases} \frac{e^{at}-e^{(b+1)t}}{(b-a+1)(1-e^t)}, & t\ne0\\ 1, & t=0 \end{cases}\) | \(\displaystyle \frac{a+b}{2}\) | \(\displaystyle \frac{(b-a+1)^2-1}{12}\) |  |

## Binomial / Negative Binomial Expansions

B Expansion:

$$
(a+b)^n
=
\sum_{x=0}^{n}\binom{n}{x}a^x b^{n-x}
$$

NB Expansion:

$$
(1-w)^{-r}
=
\sum_{x=r}^{\infty}\binom{x-1}{r-1}w^{x-r},
\qquad |w|<1
$$

### Common Facts:

$$
\Gamma\left(\frac12\right)=\sqrt{\pi}
$$

$$
\Gamma(n)=(n-1)!
$$

$$
\int_0^\infty e^{-x}\,dx=1
$$

$$
\lim_{n\to\infty}\left(1+\frac{a}{n}\right)^n=e^a
$$

## Exp 无记忆性

$$
P(T>s+t\mid T>s)=P(T>t)
$$

相邻 $T_i\sim \mathrm{Exp}(\lambda)$

Poisson-process notes:

$$
N(t+s)-N(s)\sim \mathrm{Poisson}(\lambda t)
$$

$$
N(s)\mid N(t)=n
\sim
\mathrm{Bin}\left(n,\frac{s}{t}\right)
$$

# (IV) Bivariate RV

1. Bivariate RV: $(X,Y)$ or X and Y with range $S\subseteq S_X\times S_Y\subseteq R^2$

2. Joint PMF  $f(x,y):S\to (0,1]$ : $f(x,y)=P(X=x,Y=y)$

   Marginal PMF: 

   $f_X(x)=\sum_{y \in \bar S_Y (x)}f(x,y)$, where \(\bar S_Y(x)=\{y\in \bar S_Y\mid f(x,y)>0\}\)

   $f_Y(y)=\sum_{x \in \bar S_X (y)}f(x,y)$, where \(\bar S_X(y)=\{x\in \bar S_X\mid f(x,y)>0\}\)

   Indi.: \(f(x,y)=f_X(x)f_Y(y) \implies S = S_X \times S_Y \ \&\  g(x|y)=f_X(x),\quad h(y|x)=f_Y(y)\)

3. $$E[g(X,Y)]=\sum_{(x,y)\in S}g(x,y)f(x,y)$$

4. $$
   \begin{aligned}
   E(X)
   &=\sum_{x\in S_X}x f_X(x)==\sum_{x\in S_X}x\sum_{y\in S_Y(x)}f(x,y) =\sum_{(x,y)\in S}x f(x,y)
   
   \end{aligned}
   $$

5. $Cov(X,Y)\triangleq E[(X-E(X))(Y-E(Y))]=E(XY)-E(X)E(Y)$

   $indi. \implies Cov(X,Y)=0$

​	$\rho(X,Y)=\frac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}} \quad \in [-1,1]$

6. Conditional distribution

   $$g(x|y)=\frac{f(x,y)}{f_Y(y)},\quad x\in S_X(y)$$

   $$h(y|x)=\frac{f(x,y)}{f_X(x)},\quad y\in S_Y(x)$$

​	Conditional expectation:
$$
E(g(Y)|X=x)=\sum_{y\in S_Y(x)}g(y)h(y|x)
$$
$$
E(Y|X=x)=\sum_{y\in S_Y(x)}yh(y|x)\to\text{conditional mean}
$$
$$
\begin{aligned}
Var(Y|X=x)&\triangleq E\{[Y-E(Y|X=x)]^2|X = x\} \\
&= \sum_{y\in S_Y(x)}[y-E(Y|X=x)]^2h(y|x) \\
&= E(Y^2|X=x)-[E(Y|X=x)]^2
\to\text{conditional variance} \\
\end{aligned}
$$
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

# (V) Bivariate Distributions

1. $(X,Y)\sim Trinomial(n,p_X,p_Y)$: 

   - Joint PMF: 
     $$
     f(x,y)=\frac{n!}{x!y!(n-x-y)!}p_X^x p_Y^y(1-p_X-p_Y)^{n-x-y},\quad (x,y)\in S
     $$

   - Marginal PMF: 
     $$
     f_X(x)=\sum_{y=0}^{n-x}f(x,y)=\binom{n}{x}p_X^x(1-p_X)^{n-x} \\
     X \sim b(n,p_X)
     $$

     $$
     f_Y(y)=\sum_{x=0}^{n-y}f(x,y)=\binom{n}{y}p_Y^y(1-p_Y)^{n-y} \\
     Y \sim b(n,p_Y)
     $$

   - Conditional PMF: 
     $$
     g(x|y)= \frac{f(x,y)}{f_Y(y)}=\binom{n-y}{x}\left(\frac{p_X}{1-p_Y}\right)^x \left(1-\frac{p_X}{1-p_Y}\right)^{n-x-y},\quad x\in S_X(y) \\
     Y|X \sim b(n-y,\frac{p_X}{1-p_Y})
     $$

     $$
     h(y|x)=\frac{f(x,y)}{f_X(x)}=\binom{n-x}{y}\left(\frac{p_Y}{1-p_X}\right)^y \left(1-\frac{p_Y}{1-p_X}\right)^{n-x-y},\quad y\in S_Y(x)\\
     X|Y \sim b(n-x,\frac{p_Y}{1-p_X})
     $$

     Conditional expectation:
     $$
     E (Y|X=x)=\sum_{y\in S_Y(x)}y h(y|x)=\frac{n-x}{1-p_X}p_Y
     $$
     

$$
\begin{aligned}
E(XY)&=(n^2-n)p_Xp_Y.
\end{aligned}
$$

$$
Cov(X,Y)=E(XY)-E(X)E(Y)=(n^2-n)p_Xp_Y-np_Xnp_Y=-np_Xp_Y
$$

2. $(X,Y)\sim N(\mu_X,\mu_Y,\sigma_X^2,\sigma_Y^2,\rho)$
   - Joint PMF:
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
   
   - Marginal PMF:
     $$
     X\sim N(\mu_X,\sigma_X^2),\quad Y\sim N(\mu_Y,\sigma_Y^2)
     $$
   
   - Conditional PMF:
     $$
     Y|X = x\sim N\left(\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),(1-\rho^2)\sigma_Y^2\right)
     $$
   
     $$
     X |Y = y\sim N\left(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),(1-\rho^2)\sigma_X^2\right)
     $$
   
     $$
     Cov(X,Y)=\rho\sigma_X\sigma_Y
     $$
   
   - $0<z_0<\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}$
     $$
     \begin{aligned}
     &\exp\left[-\frac{1}{2}q(x,y)\right]
     = z_0\cdot 2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2} \\
     \iff& \begin{aligned}
     &\left(\frac{x-\mu_X}{\sigma_X}\right)^2
     -2\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\left(\frac{y-\mu_Y}{\sigma_Y}\right)
     +\left(\frac{y-\mu_Y}{\sigma_Y}\right)^2\\
     &=-2(1-\rho^2)\ln\left(z_0 2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}\right) \\
     \end{aligned}
     \end{aligned}
     $$
     

# (VI) Distribution of Functions of RV

1. Let X be a discrete RV with pmf $f(x):S_X\to(0,1]$, and $Y=u(X)$ be a one-to-one mapping with inverse $X=v(Y)$.

$$
g(y)=f[v(y)]\quad \text{for }y\in S_Y
$$

2. Let X be a continuous RV with pdf $f(x):[c_1,c_2]\to[0,\infty)$ and $Y=u(X)$ is a function of X.
   $$
   g(y)=f(v(y))\left|v'(y)\right|
   $$

**Theorem 5.1-1 [Random Number Generator]:**

Let $Y\sim U(0,1)$ is  a continuous RV and strictly increasing $F(x):(-\infty,\infty)\to[0,1]$ with $F(a)=0$, $F(b)=1$. 

 $\iff X=F^{-1}(Y)$ is continuous RV with strictly increasing cdf $F(x)$.

>  When $Y=u(X)$ is not one-to-one, there is no general result.

# (VII) Multivariate RVs

1. $indi. \iff f(x_1,x_2,\ldots,x_n)=f_1(x_1)f_2(x_2)\cdots f_n(x_n)\implies S=S_{X_1}\times S_{X_2}\times\cdots\times S_{X_n}$
   $$
   E[u(X_1,X_2,\cdots,X_n)]
   =\int_S u(x_1,\cdots,x_n)f(x_1,\cdots,x_n)dx_1\cdots dx_n, \quad \text{continuous RV}
   $$

**[Theorem 5.3-1]** $X_1,X_2,\cdots,X_n$ $indi.$ with $Y=u_1(X_1)u_2(X_2)\cdots u_n(X_n)$

If $E[u_i(X_i)]$, $i=1,\cdots,n$ exist, then

$$
E[Y]=E[u_1(X_1)u_2(X_2)\cdots u_n(X_n)]
=E[u_1(X_1)]E[u_2(X_2)]\cdots E[u_n(X_n)]
$$

Remark: This is an extension that when X and Y are independent, $E(XY)=E(X)E(Y)$.

**[Theorem 5.3-2]** Assume that $X_1,X_2,\cdots,X_n$ are independent RVs with $\mu_1,\mu_2,\cdots,\mu_n$ and $\sigma_1^2,\sigma_2^2,\cdots,\sigma_n^2$, respectively. Consider $Y=\sum_{i=1}^{n}a_iX_i$,
$$
E(Y)=\sum_{i=1}^{n}a_i\mu_i\quad \text{and}\quad Var(Y)=\sum_{i=1}^{n}a_i^2\sigma_i^2.
$$

→ if normal, $Y\sim N\left(\sum_{i=1}^{n}a_i\mu_i,\sum_{i=1}^{n}a_i^2\sigma_i^2\right)$

→  $\bar X\sim N\left(\mu,\frac{\sigma^2}{n}\right)\Leftrightarrow \frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1)$

2. Sample $\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i,$ given $X_1,X_2,\cdots,X_n \ iid.$
2. Sample $S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2, \quad E(S^2)=\sigma^2.$

**[Theorem 5.4-1]** If $X_1,X_2,\cdots,X_n$ are independent RVs with respective mgfs $M_{X_i}(t)$, where $|t|<h_i$ for $h_i>0$, $i=1,2,\cdots,n$.
$$
M_Y(t)=\prod_{i=1}^{n}M_{X_i}(a_it)
$$

where $|a_it|<h_i$, $i=1,\cdots,n$.

 (a) The mgf of $Y=\sum_{i=1}^{n}X_i$, is $M_Y(t)=\prod_{i=1}^{n}M(t)=(M(t))^n,\quad |t|<h$

(b) The mgf of $\bar X=\sum_{i=1}^{n}\frac{1}{n}X_i$ is $M_{\bar X}(t)=\prod_{i=1}^{n}M\left(\frac{1}{n}t\right)=\left[M\left(\frac{t}{n}\right)\right]^n,\quad \frac{t}{n}<h$

**[Theorem 5.4-2]** Let $X_1,X_2,\cdots,X_n$ be independent chi-square RVs with $r_1,r_2,\cdots,r_n$ degrees of freedom, respectively, i.e., $X_i\sim \chi^2(r_i), i=1,\cdots,n$. Then
$$
Y=X_1+X_2+\cdots+X_n\text{ is }\chi^2(r_1+r_2+\cdots+r_n)
$$

→ Let $Z_1,Z_2,\cdots,Z_n \sim^{ind.} N(\mu_i,\sigma_i^2)\implies \sum_{i=1}^{n}\left(\frac{X_i-\mu_i}{\sigma_i}\right)^2\sim \chi^2(n)$

**[Theorem 5.5-2]** Let $X_1,X_2,\cdots,X_n$ be random sample of size n from the normal distribution $N(\mu,\sigma^2)$ with $\sigma^2>0$. Then the sample mean $\bar X=\frac{1}{n}\sum_{i=1}^{n}X_i$ and the sample variance $S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2$ are independent, and
$$
\frac{(n-1)S^2}{\sigma^2}=\sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)
$$


→ $\sum_{i=1}^{n}\left(\frac{X_i-\mu}{\sigma}\right)^2\sim \chi^2(n),\quad \sum_{i=1}^{n}\left(\frac{X_i-\bar X}{\sigma}\right)^2\sim \chi^2(n-1)$

### Student’s t Distribution

**[Theorem 5.5-3]** 
$$
T=\frac{Z}{\sqrt{U/r}} \sim t(r) \impliedby Z \sim N(0,1), U\sim \chi^2(r), \text{ Z, U indi.}
$$

$$
f(t)=\frac{\Gamma\left(\frac{r+1}{2}\right)}{\sqrt{\pi r}\Gamma\left(\frac{r}{2}\right)}\frac{1}{\left(1+\frac{t^2}{r}\right)^{(r+1)/2}},\quad t\in(-\infty,\infty),
$$

$$
F(t)=P(T\le t)=P\left(\frac{Z}{\sqrt{U/r}}\le t\right)=P\left(Z\le \sqrt{\frac{U}{r}}t\right)
$$

$X_1,X_2,\cdots,X_n \sim^{i.i.d.}N(\mu,\sigma^2)$.

Let

$$
\begin{aligned}
&Z
= \frac{\bar X-\mu}{\sigma/\sqrt{n}}\sim N(0,1),\quad U 
= \frac{(n-1)S^2}{\sigma^2} \sim \chi^2(n-1),\quad Z, U \text{ indi.} \\
\implies & T=\frac{Z}{\sqrt{U/(n-1)}}=\frac{\bar X-\mu}{S/\sqrt{n}}\sim t(n-1)
\end{aligned}
$$

# (VIII) Conv. 

1. CLT

   Let $\bar X$ be the sample mean of a random sample $X_1,X_2,\cdots,X_n$ of size n from $\mu,\sigma^2$. 

   $$
   \frac{\bar X-\mu}{\sigma/\sqrt{n}}\xrightarrow{d}N(0,1).
   $$

2. conv.

   $\lim_{n\to\infty}a_n=a \iff \forall \epsilon>0, \exists N_\epsilon\in \mathbb N^+, \forall n>N_\epsilon, |a_n-a|<\epsilon$

​	$Z_n\xrightarrow{d}Z \iff \lim_{n\to\infty}F_{Z_n}(z)=F_Z(z), \forall z\in C(F_Z)$

​	$Z_n\xrightarrow{p}Z \iff \forall \epsilon>0, \lim_{n\to\infty}P(|Z_n-Z|\ge \epsilon)=0$

| Probability Approximation                                    | Approximate Distribution                     |
| ------------------------------------------------------------ | -------------------------------------------- |
| $P\left(a\le \frac{\bar X-\mu}{\sigma/\sqrt{n}}\le b\right)\approx P(a\le Y\le b)$ | $Y\sim N(0,1)$                               |
| $P(a\le \bar X\le b)\approx P(a\le Y\le b)$                  | $Y\sim N\left(\mu,\frac{\sigma^2}{n}\right)$ |
| $P\left(a\le \sum_{i=1}^{n}X_i\le b\right)\approx P(a\le Y\le b)$ | $Y\sim N(n\mu,n\sigma^2)$                    |

2. Half-unit correction for continuity

   Let $Y=\sum_{i=1}^{n}X_i$, where $X_1,\cdots,X_n$ are $i.i.d.$ with mean $\mu$ and variance $\sigma^2$, then

   $$
   P(Y=k)\approx P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)
   $$

   → $Y\sim b(n,p)\text{ can be approximated by }Z\sim N(np,np(1-p))$

   $$
   \begin{aligned}
   P\left(k-\frac{1}{2}\le Z\le k+\frac{1}{2}\right)
   &=P\left(\frac{k-\frac{1}{2}-np}{\sqrt{np(1-p)}}\le \frac{Z-np}{\sqrt{np(1-p)}}\le \frac{k+\frac{1}{2}-np}{\sqrt{np(1-p)}}\right)\\
   &=\Phi\left(\frac{k+\frac{1}{2}-np}{\sqrt{np(1-p)}}\right)-\Phi\left(\frac{k-\frac{1}{2}-np}{\sqrt{np(1-p)}}\right),
   \end{aligned}
   $$

3. **Chebyshev’s inequality**

$$
\begin{aligned}
\forall k \geq  1, &\quad P(|X-\mu| \geq k \sigma) \leq \frac{1}{k^2}\\
&P(|X-\mu|\ge \epsilon)\le \frac{\sigma^2}{\epsilon^2}
\end{aligned}
$$

4. **Law of Large Numbers**

   $X_1,X_2,\cdots,X_n \ i.i.d.$ with mean $\mu$ and variance $\sigma^2$, then
   $$
   \bar X\xrightarrow{p}\mu
   $$

5. **Limiting MGF**

   Let $\{M_n(t)\}_{n=1}^{\infty}$ be a sequence of mgfs for t in an open interval around $t=0$. If $\lim_{n\to\infty}M_n(t)=M(t)$, for t in the open interval around $t=0$. Then the sequence of RVs

   $$
   Z_n\xrightarrow{d}Z,
   $$

   where $M_n(t)$ and $M(t)$ are mgfs of $Z_n$ and Z, respectively.

   $$
   \lim_{n\to\infty}M_n(t)=M(t)\Rightarrow Z_n\xrightarrow{d}Z
   $$

   