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

---

### 2. Counting

| Sampling type | Replacement | Count |
|---|---:|---:|
| Ordered | without | \({}_nP_r\) |
| Ordered | with | \(n^r\) |
| Unordered | without | \(\binom{n}{r}\) |
| Unordered | with | \(\binom{n+r-1}{r}\) |

---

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

---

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

---

### 2. Line graph & histogram

Discrete line graph: values at \(x=1,2,3\).

Histogram: bars over intervals, with density \(f(x)\).

---

### 3. CDF

$$
P(a\le X\le b)
=
\int_a^b f(x)\,dx
=
F(b)-F(a)
$$

cdf

---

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

---

### 5. \(100p\)-th percentile / upper tail

$$
P(X\le x_p)=p
$$

The upper \(100\alpha\):

$$
P(X\ge z_\alpha)=\alpha
$$

---

### Right column

## Leibniz Rule

$$
F(k)=\int_{a(k)}^{b(k)} f(x,k)\,dx
$$

$$
F'(k)
=
f(b(k),k)b'(k)
-
f(a(k),k)a'(k)
+
\int_{a(k)}^{b(k)}
\frac{\partial f(x,k)}{\partial k}\,dx
$$

## Newsvendor

$$
F(\ell^*)=\frac{p-c}{p-s}
$$

Median minimization:

$$
\arg\min_{c\in S}E[|X-c|]=\text{median}
$$

## Series

$$
\sum_{x=1}^{\infty}\frac{1}{x^2}
=
\frac{\pi^2}{6}
$$

$$
\sum_{x=1}^{n}x^2
=
\frac{n(n+1)(2n+1)}{6}
$$

$$
\int_0^\infty x e^{-x}\,dx=1
$$

## Exponential family

$$
f(x\mid \theta)=h(x)e^{\theta x-A(\theta)}
$$

$$
M(t)=e^{A(\theta+t)-A(\theta)}
$$

$$
\mu=\frac{d}{d\theta}A(\theta)
$$

$$
\sigma^2=\frac{d^2}{d\theta^2}A(\theta)
$$

Gamma-function facts:

$$
\Gamma\left(\frac12\right)=\sqrt{\pi}
$$

$$
\Gamma(n)=(n-1)!
$$

$$
\int_0^\infty e^{-x}\,dx=1
$$

---

## Exp 无记忆性

$$
P(T>s+t\mid T>s)=P(T>t)
$$

相等:

$$
T_i\sim \mathrm{Exp}(\lambda)
$$

Poisson-process notes:

$$
N(t+s)-N(s)\sim \mathrm{Poisson}(\lambda t)
$$

$$
N(s)\mid N(t)=n
\sim
\mathrm{Bin}\left(n,\frac{s}{t}\right)
$$

Limit:

$$
\lim_{n\to\infty}\left(1+\frac{a}{n}\right)^n=e^a
$$

---

# (III). Univariate Random Distributions

| Distribution | pdf / pmf | mgf | mean | Var | Right-affiliated notes |
|---|---|---|---:|---:|---|
| Binomial  <br> \((n=1\to \mathrm{Bern})\) | \(\displaystyle \binom{n}{x}p^x(1-p)^{n-x}\) <br> \(x=0,1,\ldots\) | \(\displaystyle (1-p+pe^t)^n\) | \(np\) | \(np(1-p)\) | \(X=\#\) success of \(n\) Ber |
| Negative Bino  <br> \((r=1\to \mathrm{Geo})\) | \(\displaystyle \binom{x-1}{r-1}p^r(1-p)^{x-r}\) <br> \(x=r,r+1,\ldots\) | \(\displaystyle \left(\frac{pe^t}{1-(1-p)e^t}\right)^r\) <br> \((1-p)e^t<1\) | \(\displaystyle \frac{r}{p}\) | \(\displaystyle \frac{r(1-p)}{p^2}\) | \(X=\) trial of \(r\)th success of Ber <br><br> Geo: \(\begin{cases} f(x)=p(1-p)^{x-1}\\ F(x)=1-(1-p)^x \end{cases}\) |
| Poisson | \(\displaystyle \frac{\lambda^x e^{-\lambda}}{x!}\) <br> \(x=0,1,\ldots\) | \(\displaystyle e^{\lambda(e^t-1)}\) | \(\lambda\) | \(\lambda\) | \(X_{\text{occur}}\) in a unit \(I\) <br><br> \(\displaystyle \binom{n}{k}p^k(1-p)^{n-k}\simeq \frac{(np)^k}{k!}e^{-np}\) |
| Gamma  <br> \((\alpha=1,\ \mathrm{Expon})\) <br> \((\theta=2,\ \alpha=\nu/2,\ \chi^2)\) | \(\displaystyle \frac{1}{\Gamma(\alpha)\theta^\alpha}x^{\alpha-1}e^{-x/\theta}\) <br> \(x\in \mathbb R^+\) | \(\displaystyle \frac{1}{(1-\theta t)^\alpha}\) <br> \(t<\frac{1}{\theta}\) | \(\alpha\theta\) | \(\alpha\theta^2\) | \(T_{\text{until }\alpha\text{th occur}}\) in APP <br><br> \(\displaystyle \Gamma(t)=\int_0^\infty y^{t-1}e^{-y}\,dy\) <br><br> Expon: \(\begin{cases} f(x)=\frac1\theta e^{-x/\theta}\\ F(x)=1-e^{-x/\theta} \end{cases}\) <br><br> Gamma: \(\begin{cases} f(x)=\frac{\lambda^\alpha x^{\alpha-1}}{(\alpha-1)!}e^{-\lambda x}\\ F(x)=1-\sum_{k=0}^{\alpha-1}\frac{(\lambda x)^k e^{-\lambda x}}{k!} \end{cases}\) |
| Normal  <br> \((\mu=0,\ \sigma^2=1,\ \mathrm{Std})\) | \(\displaystyle \frac{1}{\sqrt{2\pi}\sigma}e^{-\frac12\left(\frac{x-\mu}{\sigma}\right)^2}\) | \(\displaystyle e^{\mu t+\frac{\sigma^2t^2}{2}}\) | \(\mu\) | \(\sigma^2\) | \(z_{0.05}=1.645\) <br> \(z_{0.025}=1.960\) <br><br> \(\displaystyle \frac{X-\mu}{\sigma}\sim N(0,1)\) <br><br> \(\displaystyle \left(\frac{X-\mu}{\sigma}\right)^2\sim \chi^2(1)\) <br><br> \(\displaystyle X\sim N(\mu,\sigma^2)\) <br><br> \(\chi^2:\begin{cases} f(x)=\frac{1}{\Gamma(r/2)2^{r/2}}x^{r/2-1}e^{-x/2}\\ \mu=r,\quad \sigma^2=2r\\ M(t)=(1-2t)^{-r/2} \end{cases}\) |
| Uniform | \(\displaystyle \frac{1}{b-a}\) | \(\displaystyle \begin{cases} \frac{e^{tb}-e^{ta}}{t(b-a)}, & t\ne0\\ 1, & t=0 \end{cases}\) | \(\displaystyle \frac{a+b}{2}\) | \(\displaystyle \frac{(b-a)^2}{12}\) |  |
| Uniform (Discrete) | \(\displaystyle \frac{1}{b-a+1}\) | \(\displaystyle \begin{cases} \frac{e^{at}-e^{(b+1)t}}{(b-a+1)(1-e^t)}, & t\ne0\\ 1, & t=0 \end{cases}\) | \(\displaystyle \frac{a+b}{2}\) | \(\displaystyle \frac{(b-a+1)^2-1}{12}\) |  |

---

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