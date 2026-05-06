# The Chinese University of Hong Kong, Shenzhen STA2001 - Probability and Statistics I Notes

These notes cover the content of this course in the 2025 summer term.
Some basic knowledge has already been covered in DDA2001, so it is not repeated here.

- Some basic concepts

  - Sample Space: the set of all possible outcomes of a random experiment.
  - Event: a subset of a sample space.
  - Relations among several sets \(A_1,A_2\cdots A_k\)
    - Mutually Exclusive \(\Leftrightarrow \forall i \neq j,A_i\cap A_j=\emptyset\)
    - Exhaustive: their union is the whole sample space.
- Two sampling methods

  - Ordered Sample: select \(r\) samples and record the order of selection.
  - Unordered Sample: select \(r\) samples without caring about the order of selection.
    A notation involved in sampling: \(_nP_r=\frac{n!}{(n-r)!}\)
- Conditional probability formula: \(P(R|E)=\frac{P(R\cap E)}{P(E)}\)
- Independent Events: if \(P(A\cap B)=P(A)P(B)\), then \(A,B\) are independent.
  If \(A,B,C\) are pairwise independent and \(P(A\cap B\cap C)=P(A)P(B)P(C)\), then \(A,B,C\) are mutually independent. This can be extended to more than three events, meaning that every nonempty subset of the events satisfies the same equality.
- Random Variable: let \(S\) be a sample space and \(T\) be a set of real numbers. A mapping \(X: S\to T\) is a random variable. The random variable itself, i.e. the function, is usually denoted by an uppercase letter, and its values are usually denoted by lowercase letters.
- Two graphical representations of a PMF: Line Graph and Probability Histogram.

  For a continuous random variable, the sample space can be divided into several intervals, and each interval can be treated as an event.
- \(Var(X)=E(X^2)-(E(X))^2\)
- \(r\)-th Moment:
  compute the mean of the \(r\)-th power of \(X\), namely \(E[X^r] = \sum_{x \in S} x^r f(x)\).

  \(r\)-th moment of \(X\) about \(b\):
  compute the mean of the \(r\)-th power of \((X - b)\), namely \(E[(X - b)^r] = \sum_{x \in S} (x - b)^r f(x)\).

  \(r\)-th factorial moment:
  compute the mean of \(X\) multiplied by \((X-1)\), \((X-2)\), ..., up to \((X-r+1)\), namely \(E[(X)_r] = E[X(X-1)\cdots(X-r+1)]\).
- Moment Generating Function

  If \(E(e^{tX})=\sum_{x\in\overline S} e^{tx}f(x)\) exists, i.e. converges, on an open interval containing 0, then \(M(t)=E(e^{tX})\) is a moment generating function of the random variable \(X\).

  Properties of moment generating functions:

  - \(M(0)=1,M'(0)=E(X),M''(0)=E(X^2)\)
  - If two random variables have the same moment generating function, then their PMF/PDF is the same.
  - In theory, it is impossible for a discrete random variable and a continuous random variable to have the same MGF.

  Typical forms of moment generating functions:

  - \(M(t)=(pe^t+(1-p))^n\): binomial distribution.
  - \(M(t)=\frac{pe^t}{1-(1-p)e^t}\): geometric distribution, where the random variable is defined as the total number of trials until the first success.
  - More examples are listed in the common random distributions below.
- Common discrete random distributions

  - Bernoulli Distribution: one trial.
  - Binomial Distribution: perform a fixed number of trials and count the number of successes.

    \(E(X)=np,\ Var(X)=np(1-p),E(X(X-1))=n(n-1)p^2,M(t)=[(1-p)+pe^t]^n\)
  - Negative Binomial Distribution: the expected number of trials needed to observe exactly \(r\) successes.

    The PMF of the negative binomial distribution is \(f(x) = \binom{x-1}{r-1} p^r (1-p)^{x-r}\), where \(x = r, r+1, \ldots\).

    \(E(X)=\frac rp,Var(X)=\frac{r(1-p)}{p^2},M(t)=\frac{(pe^t)^r}{[1-(1-p)e^t]^r}\)
  - Geometric Distribution: the negative binomial distribution with \(r=1\), so it is a special case of the negative binomial distribution.

    \(E(X)=\frac 1p,\ Var(X)=\frac{1-p}{p^2},M(t)=\frac{pe^t}{1-(1-p)e^t}\)
  - Uniform Distribution (Discrete, i.e. randomly choosing an integer in \([a,b]\)): \(\forall x,y\in\overline S,f(x)=f(y)\)

    \(E(X)=\frac{a+b}2,Var(X)=\frac{(b-a+1)^2-1}{12}\)
  - Poisson Distribution

    - Approximate Poisson Process: a situation satisfying the following conditions:
      1. Events occurring in non-overlapping time intervals do not affect each other.
      2. In an extremely short time interval, the probability that the event occurs once is proportional to the length of the time interval.
      3. In an extremely short time interval, it is impossible for the event to occur twice or more.

    Let \(\lambda\) be the average number of events occurring per unit time, and let \(X\) be the actual number of events occurring in one unit of time. Then the PMF of the Poisson distribution is

    \(f(k)=P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!}\)

    If the distribution of a random variable has the above form, it can be directly identified as a Poisson distribution.

    \(E(X)=Var(X)=\lambda,M(t)=e^{\lambda(e^t-1)}\)
- Common continuous random distributions

  - Uniform Distribution (Continuous)

    Under the standard definition, its PDF is not 0 at the boundary points.

    \(E(x)=\frac{a+b}2,Var(X)=\frac{(b-a)^2}{12}\)
  - Exponential Distribution: the waiting time before the first event occurs in an approximate Poisson process.

    Derivation:

    The probability that no event occurs in the time interval \([0,w]\) is \(e^{-\lambda w}\). Therefore, the CDF is \(F(w)=1-e^{-\lambda w}\). Differentiating gives:

    PDF \(f(w)=\lambda e^{-\lambda w}\), whose standard form is \(f(x)=\frac1\theta e^{-\frac x\theta}(\theta=\frac1\lambda)\).

    \(E(X)=\theta=\frac1\lambda,Var(X)=\theta^2=\frac1{\lambda^2},M(t)=\frac1{1-t\theta}\)
  - Gamma Distribution: the waiting time before the \(\alpha\)-th event occurs in an approximate Poisson process.

    \(F(w)=1-\sum_{k=0}^{\alpha-1}\frac{(\lambda w)^ke^{-\lambda w}}{k!}\)

    \(f(w)=F'(w)=\frac{\lambda^\alpha w^{\alpha-1}}{(\alpha-1)!}e^{-\lambda w}\)

    \(E(X)=\alpha\theta=\frac\alpha\lambda,Var(X)=\alpha\theta^2=\frac\alpha{\lambda^2},M(t)=\frac1{(1-t\theta)^\alpha}\)

    By defining the generalized factorial function, namely the Gamma function \(\Gamma(t)=\int_0^\infty y^{t-1}e^{-y}dy\), the Gamma distribution can be extended to the case where \(\alpha\) is not a positive integer.
  - Chi-square Distribution: a chi-square distribution with integer degree of freedom \(r\) is a Gamma distribution with \(\alpha=\frac r2,\lambda=\frac12\).

    \(f(x)=\frac{(\frac12)^{\frac r2}x^{\frac r2-1}}{\Gamma(\frac r2)}e^{-\frac x2}\)

    \(E(X)=r,Var(X)=2r,M(t)=(1-2t)^{-\frac r2}\)
  - Normal Distribution

    \(f(x)=\frac1{\sqrt{2\pi\sigma^2}}exp(-\frac12\cdot \frac{(x-\mu)^2}{\sigma^2})\), where \(\mu\) is the mean, \(\sigma^2\) is the variance, and \(X\sim N(\mu,\sigma^2)\).

    \(M(t)=exp(\mu t+\frac12\sigma^2t^2)\)

    In the standard normal distribution \((\mu=0,\sigma=1)\), \(z\_\alpha\) is a value satisfying \(P(Z\geq z\_\alpha)=\alpha\).

    Relationship between the normal distribution and the chi-square distribution: if \(X\sim N(\mu,\sigma^2)\), then \(\frac{(X-\mu)^2}{\sigma^2}\sim \chi^2(1)\).
- Percentile notation: percentiles can be denoted by \(\pi_p\). For example, \(\pi_{0.25}\) denotes the 25th percentile.
- Bivariate/Multivariate Distribution: a distribution whose outcome consists of two or more scalar values. According to whether the outcomes can be put into one-to-one correspondence with natural numbers, such distributions can be classified as discrete or continuous.

  - Discrete type

    - Joint PMF: \(f(x,y)\) denotes the probability that \(\{x,y\}\) occurs.
    - Marginal PMF: the marginal probability mass function, namely the probability that one random variable equals a certain value, \(f_X(x)=P(X=x)\).
    - Trinomial Distribution: a discrete random distribution related to bivariate distributions.

      Simply speaking, each trial has three mutually exclusive and exhaustive outcomes. After performing \(n\) trials, we count how many times each outcome appears. It is quite similar to the binomial distribution, which also makes sense from the name.
    - Independent Discrete Random Variables: \(\forall x\ y,f(x,y)=f_X(x)f_Y(y)\)

      When \(X,Y\) are independent, the sample space \(\overline S\) of their bivariate distribution is called rectangular.
    - Conditional PMF: \(g(x|y)=\frac{f(x,y)}{f_Y(y)}\)

      If \(X,Y\) are independent, then \(g(x|y)=f_X(x)\).
  - Continuous type

    For convenience, the sample space of this type is often extended to \(\mathbb R\times\mathbb R\).

    - Joint PDF: analogous to Joint PMF.
    - Marginal PDF: analogous to Marginal PMF, \(f_X(x)=\int_{\overline{S_Y(x)}}f(x,y)dy\).
    - Independent Continuous Random Variables: \(\forall x\ y,f(x,y)=f_X(x)f_Y(y)\)

      When \(X,Y\) are independent, the sample space \(\overline S\) of their bivariate distribution is called rectangular.
    - Conditional PDF: \(g(x|y)=\frac{f(x,y)}{f_Y(y)}\)
  - More than two random variables

    When \(f(x_1\cdots x_n)=\prod f_{X_i}(x_i)\), these random variables are called mutually independent. A necessary condition is \(\overline S=\prod \overline{S_{X_i}}\).

    - Random Sample of Size \(n\) From a Common Distribution:

      \(n\) independent and identically distributed random variables. In this case, they satisfy \(f(x_1\cdots x_n)=\prod f_{X_i}(x_i)\).
    - If \(X_1\cdots X_n\) are independent, then \(E(\prod u_i(X_i))=\prod E(u_i(X_i))\).
    - If \(X_1\cdots X_n\) are independent, let \(Y=\sum a_iX_i\). Then \(E(Y)=\sum a_i\mu_i,Var(Y)=\sum a^2_i\sigma^2_i\).
    - The two statements above also hold when \(X_1\cdots X_n\) follow different distributions.
  - Covariance:

    \(Cov(X,Y)=E[(X-E(X))(Y-E(Y))]=E(XY)-E(X)E(Y)\)

    - Relationship between covariance and the association of two variables:

      - \(=0\): uncorrelated.
      - \(>0\): positively correlated.
      - \(<0\): negatively correlated.
    - \(X,Y\) independent \(\Rightarrow Cov(X,Y)=0\), **but the converse is not true**.
    - \(Var(X+Y)=Var(X)+Var(Y)+2Cov(X,Y)\)
  - Correlation Coefficient: for two variables with nonzero variance, \(\rho(X,Y)=\frac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}}\)

    \(\rho(X,Y)\in[-1,1]\)

    \(\rho(X,Y)=1\Leftrightarrow \exist c\ s.t.\ Y-E(Y)=c(X-E(X))\)
  - Bivariate Normal Distribution:

    PDF \(f(x,y) = \frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[-\frac{1}{2}q(x,y)\right]\), where \(q(x,y) = \frac{1}{1-\rho^2}\left[\left(\frac{x-\mu_X}{\sigma_X}\right)^2 - 2\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\left(\frac{y-\mu_Y}{\sigma_Y}\right) + \left(\frac{y-\mu_Y}{\sigma_Y}\right)^2\right],|\rho|<1\)

    - Properties:

      \(X\sim N(\mu_X,\sigma^2_X),Y\sim N(\mu_Y,\sigma^2_Y)\)

      When \(Y=y\), \(X\sim N(\mu_X+\frac{\sigma_X}{\sigma_Y}\rho(y-\mu_Y),(1-\rho^2)\sigma^2_X)\). When \(X=x\), \(Y\sim N(\mu_Y+\frac{\sigma_Y}{\sigma_X}\rho(x-\mu_X),(1-\rho^2)\sigma^2_Y)\).
- Function of One Random Variable

  - \(X\) is discrete:

    Let \(Y=u(X)\). Then the PMF/PDF is \(g(y)=P(u(X)=y)=P(X=v(y))\). When actually computing the PMF/PDF of \(Y\), this equality is also used.
  - \(X\) is continuous, and let \(c\) be the lower bound of \(u(x)\):

    - \(Y=u(X)\) is continuous and increasing, and it has an inverse function \(X=v(Y)\). Then \(G(y)=\int_c^{v(y)}f(x)dx\).
    - \(Y=u(X)\) is continuous and decreasing, and it has an inverse function \(X=v(Y)\). Then \(G(y)=1-\int_c^{v(y)}f(x)dx\).
- Inverse Transform Sampling Theorem

  Let \(Y\sim U(0,1)\), and let \(F(x)\) be the CDF of a continuous random variable. Then \(X=F^{-1}(Y)\) is a random variable with CDF \(F(x)\).

  Proof: \(P(X\leq x)=P(F^{-1}(Y)\leq x)=P(Y\leq F(x))=F(x)\)
- Probability Integral Transform

  If \(X\) is a continuous random variable with \(\overline{S_X}=(a,b)\), and its CDF \(F(x)\) is increasing, then \(Y=F(X)\sim U(0,1)\).

  Proof: \(P(Y\leq y)=P(F(X)\leq y)=P(X\leq F^{-1}(y))=F(F^{-1}(y))=y\)
- Statistic

  A function of a random sample \(X_1\cdots X_n\) that contains no other unknown quantities is called a statistic.

  Example: the sample mean \(\overline X=\frac1n\sum X_i\). The sample mean is a statistic and is also an estimator of the distribution mean \(\mu\).

  - A technique for finding the PDF/PMF of a statistic: compute its MGF.

    For example, if \(Y=\sum a_iX_i\), then \(M_Y(t)=\prod M_{X_i}(a_it)\).

    - Corollary 1: when \(X_1\cdots X_n\) are chi-square distributions with degrees of freedom \(r_1\cdots r_n\), \(Y=\sum X_i\sim\chi^2(\sum r_i)\). The proof uses the method of computing MGFs.
    - Corollary 2: when \(Z_1\cdots Z_n\sim N(0,1)\), \(W=\sum Z^2_i\sim\chi^2(n)\). Proof: \(X\sim N(\mu,\sigma^2)\Rightarrow \frac{(X-\mu)^2}{\sigma^2}\sim\chi^2(1)\Rightarrow Z^2_i\sim\chi^2(1)\).
  - Statistics related to normally distributed random variables

    If \(X_1\cdots X_n\) are normally distributed random variables, then \(Y=\sum a_iX_i\sim N(\sum a_i\mu_i,\sum a^2_i\sigma^2_i)\).

    Corollary: \(X_1\cdots X_n\sim N(\mu,\sigma^2)\Rightarrow\overline X\sim N(\mu,\frac{\sigma^2}{n})\Rightarrow\frac{\overline X-\mu}{\sigma/\sqrt n}\sim N(0,1)\)
  - Sample Variance

    \(S^2=\frac1{n-1}\sum(X_i-\overline X)^2\), an estimator of the true variance \(\sigma^2\).

    The reason for using \(n-1\) is that using \(n\) would tend to underestimate the true variance.

    - \(E(S^2)=\sigma^2\). Key steps in the proof:

      \(\sum(X_i-\mu)^2=\sum(X_i-\overline X)^2+\sum(X_i-\overline X)(\overline X-\mu)+\sum(\overline X-\mu)^2=\sum(X_i-\overline X)^2+\sum(\overline X-\mu)^2\)

      \((n-1)S^2=\sum(X_i-\overline X)^2=\sum(X_i-\overline X)^2+\sum(\overline X-\mu)^2-\sum(\overline X-\mu)^2=\sum(X_i-\mu)^2-\sum(\overline X-\mu)^2\)

      \(E((n-1)S^2)=E(\sum(X_i-\mu)^2)-E(\sum(\overline X-\mu)^2)=n\sigma^2-n\cdot\frac{\sigma^2}{n}=(n-1)\sigma^2\)
    - Let \(X_1\cdots X_n\sim N(\mu,\sigma^2)\). Then \(\overline X,S^2\) are independent, and \(\frac{(n-1)S^2}{\sigma^2}=\sum(\frac{X_i-\overline X}{\sigma})^2\sim \chi^2(n-1)\).

      Proof of the latter: \(\frac{n-1}{\sigma^2}S^2=\sum(\frac{X_i-\mu}{\sigma})^2-\sum(\frac{\overline X-\mu}{\sigma})^2\). The two terms in this expression follow \(\chi^2(n)\) and \(\chi^2(1)\), respectively.
  - Student's t Distribution

    \(T=\frac Z{\sqrt{U/r}},Z\sim N(0,1),U\sim\chi^2(r)\)

    \(f(t)=\frac{\Gamma(\frac{r+1}{2})}{\sqrt{\pi r}\Gamma(\frac r2)}\frac1{(1+\frac{t^2}{r})^{\frac{r+1}{2}}},t\in\mathbb R\), written as \(T\sim t(r)\).

    The graph of this distribution is similar to the normal distribution, but flatter.

    If \(Z=\frac{\overline X-\mu}{\sigma/\sqrt n}\sim N(0,1),U=\frac{(n-1)S^2}{\sigma^2}\sim\chi^2(n-1)\), then \(T=\frac{Z}{\sqrt{U/(n-1)}}=\frac{\overline X-\mu}{S/\sqrt n}\sim t(n-1)\).
- Central Limit Theorem

  If \(\forall i,E(X_i)=\mu,Var(X_i)=\sigma^2\), then as \(n\to\infty\), \(\overline X\sim N(\mu,\frac{\sigma^2}{n})\Rightarrow\frac{\overline X-\mu}{\sigma/\sqrt n}\sim N(0,1)\).
- Using a continuous distribution, namely the normal distribution, to approximate the sum of a collection of discrete random variables

  - Sum of discrete random variables: define \(Y = \sum_{i=1}^n X_i\), where \(X_i\) are independent and identically distributed discrete random variables with mean \(\mu\) and variance \(\sigma^2\).
  - By the central limit theorem, when \(n\) is sufficiently large, the distribution of the discrete sum \(Y\) can be approximated by a continuous normal distribution \(N(n\mu, n\sigma^2)\).
  - Half-unit correction: to better approximate the point probability \(P(Y=k)\) of a discrete random variable \(Y\) using a continuous normal distribution, use half-unit correction:

    \[P(Y=k) \approx P\left(k - \frac{1}{2} < Y < k + \frac{1}{2}\right)
    \]

    The probability on the right-hand side is computed under the approximate normal distribution.

  Example:

  Binomial distribution \(Y\sim b(n,p)\)

  By the central limit theorem, \(n\to\infty\Rightarrow\frac{Y/n-p}{\sqrt{p(1-p)/n}}\sim N(0,1)\Rightarrow \frac{Y-np}{\sqrt{np(1-p)}}\sim N(0,1)\)

  \(P(Y=k)\approx P(k-\frac12<Y<k+\frac12)=P(\frac{k-\frac12-np}{\sqrt{np(1-p)}}<\frac{Y-np}{\sqrt{np(1-p)}}<\frac{k+\frac12-np}{\sqrt{np(1-p)}})\)
- Chebyshev’s Inequality

  For a random variable \(X\), \(P(|X-\mu|\geq k\sigma)\leq \frac1{k^2}\).

  Proof: let \(A=\{x\ s.t.\ |x-\mu|\geq k\sigma\}\). Then \(\sigma^2=\sum_{x\in A}(x-\mu)^2f(x)+\sum_{x\in A'}(x-\mu)^2f(x)\). Hence \(\sigma^2\geq \sum_{x\in A}(x-\mu)^2f(x)\geq k^2\sigma^2\sum_{x\in A}f(x)=k^2\sigma^2P(x\in A)\).

  Corollary: \(P(|X-\mu|\geq\epsilon)\leq \frac{\sigma^2}{\epsilon^2}\)
- Law of Large Numbers

  Let \(X_1,X_2\cdots\) be independent samples from the same distribution. Then \(\forall\epsilon>0,lim_{n\to\infty}P(|\overline X-\mu|\geq\epsilon)=0\).
- Convergence of sequences of random variables

  - Two different modes of convergence

    - Convergence in Distribution

      If \(\forall z ,lim_{n\to\infty}F_n(z)=F_Z(z)\), where \(F_Z\) is the CDF of the random variable \(Z\), then the sequence of random variables \(Z_1,Z_2\cdots\) converges in distribution to \(Z\), written as \(Z_n\xrightarrow DZ\).
    - Convergence in Probability

      If \(\forall\epsilon>0,lim_{n\to\infty}P(|Z_n-Z|\geq\epsilon)=0\), then the sequence of random variables \(Z_1,Z_2\cdots\) converges in probability to \(Z\), written as \(Z_n\xrightarrow PZ\).
  - Limiting MGF Technique: a method for determining convergence in **distribution**. This method can be used to prove the central limit theorem (?)

    If \(lim_{n\to\infty}M_n(t)=M_Z(t)\), then \(Z_n\xrightarrow DZ\).

    Therefore, \(b(n,p)\) has two approximation methods. One is the normal approximation described above; the other is to use this technique to compute that it is approximately \(Poisson(\lambda=np)\).
