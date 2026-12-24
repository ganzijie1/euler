# 多个短区间的素数分布与根式次数

取正实数 \(\lambda_1,\ldots,\lambda_s\) 在 \(\mathbb Q\) 上线性无关，\(a_i=\lfloor\lambda_i N^2\rfloor\)，记
\[
 R_i=\operatorname{den}(H_{a_i+N}-H_{a_i})/\binom{a_i+N}{N},\qquad u_i=R_i^{1/N}>0 .
\]
由[平方尺度估计](gamma_interval_diagonal_zh.md)，每个 \(u_i\to e^\gamma\)。但充分大时
\[
 [\mathbb Q(u_1,\ldots,u_s):\mathbb Q]=N^s.
\]

## 同时计数

对固定区间 \(I\subset(0,1]\) 和固定形状 \(e\in\{0,1\}^s\)，有
\[
 \frac1N\sum_{\substack{p/N\in I\\(v_p(R_i))_i=e}}\log p
 \longrightarrow
 \int_I w(t)^{|e|}(1-w(t))^{s-|e|}dt,\qquad
 w(t)=1-\{1/t\},
\]
其中 \(|e|\) 是 1 的个数。先限制到 \(p\ge\rho N\)，\(\rho>0\)。由[根式归一化](gamma_interval_radical_zh.md)和[约分损失](gamma_interval_loss_zh.md)，除掉总对数为 \(o(N)\) 的素数外，\(v_p(R_i)\) 是 \(\{a_i/p\}<1-\{N/p\}\) 的指示函数。对任一非零固定整数向量 \(h\)，
\(\left|\sum h_i a_i\right|\asymp_h N^2\)。故[双线性和估计](gamma_interval_diagonal_zh.md)用于这个整数后，给出向量 \((\{a_i/p\})_i\) 在每个固定比例区间上的加权均匀分布，素数幂项可忽略。按 \(p/N\) 分段并取黎曼和得结果。最后令 \(\rho\downarrow0\)。

## 次数与高度

每个单坐标为 1 的形状都占正比例。因此对每个 \(i\) 可选一个不整除 \(N\) 的素数 \(p_i\)，使 \(v_{p_i}(R_i)=1,\ v_{p_i}(R_j)=0\ (j\ne i)\)。依次加入根式。在 \(p_i\) 上此前的多项式 \(X^N-R_j\) 都为整系数且模 \(p_i\) 无重根，所以此前的扩张在该处不分歧。故第 \(i\) 步仍能使用 Eisenstein 判别，次数为 \(N\)。即使先加入 \(N\) 次单位根，此论证仍成立。

对固定整数向量 \(k\)，写 \(Y=\prod_i u_i^{k_i}\)。上述次数及单位根作用给出
\[
 [\mathbb Q(Y):\mathbb Q]=N/\gcd(N,k_1,\ldots,k_s).
\]
上界由相应次幂有理得到，下界由加入单位根后独立改变各根的相位得到。令 \(\xi_i(t)\) 为独立的 Bernoulli 变量，参数为 \(w(t)\)，由有理数高度的绝对值公式
\[
 \lim h(Y)=\tfrac12\left(\gamma|\textstyle\sum_i k_i|+\int_0^1\mathbb E|\textstyle\sum_i k_i\xi_i(t)|\,dt\right).
\]
即使 \(\sum_i k_i=0\)，只要 \(k\ne0\)，高度极限仍严格为正。若要求 \(\sum_i k_i=1\) 以保留 \(e^\gamma\) 这个实极限，则次数恰为 \(N\)。

## 两个根式之比

取 \(k=(1,-1)\)。高度极限恰好为
\[
 \int_0^1 w(t)(1-w(t))\,dt=2-\log(2\pi).
\]
令 \(y=1/t\)，分段积分得前 \(m\) 段之和为
\(\sum_{j=1}^m((2j+1)\log(1+1/j)-2)=(2m+1)\log(m+1)-2\log(m!)-2m\)。用 Stirling 公式即得。若 \(a_{1,N},a_{2,N}\) 为两个 \(R_i\) 的既约分子，则
\[
 \lim\frac1N\log\gcd(a_{1,N},a_{2,N})=\gamma-2+\log(2\pi).
\]
这也来自 \(w^2=w-w(1-w)\)。若以 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 为前提，应用于 \(\pi i,\log(2\pi)\)，得 \(\pi,\log(2\pi)\) 代数独立。因此在 \(\gamma\) 有理的假设下，上述公因数增长率与 \(\pi\) 代数独立，尚无与此相矛盾的上界。

## 四个起点

取四个起点，固定形状 \((1,1,0,0)\)。相应的素数对数权重除以 \(N\) 后趋于
\[
 \int_0^1 w(t)^2(1-w(t))^2\,dt=\frac{3\zeta(3)}{\pi^2}-\frac13 .
\]
确实令 \(g(x)=x^2(1-x)^2\)，按 \(1/t\) 的整数部分分段，再利用 \(g(x)=g(1-x)\) 及余割的部分分式展开，积分等于
\[
 \frac{\pi^2}2\int_0^1g(x)\csc^2(\pi x)dx-\frac13
 =-\frac12\int_0^1g''(x)\log(2\sin\pi x)\,dx-\frac13 .
\]
两端 \(g,g'\) 均消失，故两次分部积分无边界项。代入 \(g''=12B_2\) 与两个函数的傅里叶展开得上式。这里没有对 \(\zeta(3)/\pi^2\) 的无理性作假设。
