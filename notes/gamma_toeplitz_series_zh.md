# 局部阈值在零点的全展开

固定 \(p\ge5\)，令 \(q=p^h,\ h\ge1\)。沿用[局部阈值](gamma_toeplitz_local_zh.md)。存在与 \(h\) 无关的系数 \(d_p\)，使
\[
 \beta_{q,p}= B_p^*+d_p q+\sum_{m\ge2,\ 2\mid m} b_m q^m,\qquad
 b_m=\frac{2 B_m}{m(m-1)(1-p^{1-m})}
 \int_{\mathbb Z_p^\times}x^{1-m}\,d\mu(x).
\]
这里 \(\mu(a+p^j\mathbb Z_p)=(-1)^a\)，\(0\le a<p^j\)，是相容的有界测度。该展开在 \(q\in p\mathbb Z_p\) 收敛，且 \(d_p\equiv C_p-1\bmod p\)，\(b_2=-\log_p2/3\)。

## 按单位部分分解

写 \(F(q)=\beta_{q,p}+\log_p2-qC_p\)，\(F(1)=0\)。则
\(F(q)-pF(q/p)\) 在原交错和中只留下单位下标。对单位 \(x\) 令
\[
 g(x)=2x(\log_p(x/2)-1),\quad
 \Phi(x,q)=g(x)+\sum_{m\ge2}
 \frac{2 B_m(1/2)(2q)^m x^{1-m}}{m(m-1)} .
\]
这正是原式的单项 \(4qG_p(1/2+x/(2q))\)。
若 \(f\) 连续并在非单位处取零，则
\[
 \sum_{a=0}^{q-1}(-1)^af(a)=\tfrac12\int_{\mathbb Z_p}(f(x)+f(x+q))d\mu(x).
\]
由有限交错和移位可证。测度在单位上经 \(x\mapsto-x\) 变号，而 \(\Phi(x,q)\) 对 \(x\) 为奇函数，因此在对第二项展开时，奇数阶导数积分为零。

用 \(D=d/dx\) 记形式微分，则 \(\Phi=(qD/\sinh(qD))g\)，因为 Bernoulli 多项式生成函数在 \(1/2\) 处给出此算子。再乘以 \((1+\cosh(qD))/2\)，所得为 \((qD/2)\coth(qD/2)\)。在各个单位剩余类上用 Taylor 级数即可核对各项，分母的赋值损失为 \(O(\log m)\)，在 \(p\mathbb Z_p\) 内允许逐项积分。故
\[
 F(q)-pF(q/p)=\int_{\mathbb Z_p^\times}g\,d\mu+
 \sum_{m\ge2,\ 2\mid m}
 \frac{2B_m q^m}{m(m-1)}
 \int_{\mathbb Z_p^\times}x^{1-m}\,d\mu(x).
\]
从 \(h\ge2\) 起按系数求解此差分方程，齐次解为常数乘 \(q\)。由极限和[一阶同余](gamma_toeplitz_adjacent_zh.md)确定常数项和 \(d_p\bmod p\)。

## 二次项

取 \(s=(p-1)p^j\)。由有限交错几何和的指数生成函数 \(2/(1+e^t)\) 得
\[
 \int_{\mathbb Z_p^\times}x^{s-1}d\mu
 = (1-p^{s-1})\,2(1-2^s)B_s/s .
\]
左侧趋向 \(\int x^{-1}d\mu\)。有 \((1-p^{s-1})B_s\to1-1/p\)，可在每个单位剩余类 \(a+p\mathbb Z_p\) 上对 \((a+px)^s\) 作 Volkenborn 平均证明。常数项趋于 1，其余项为 \(\binom sk a^{s-k}p^k B_k\)，各固定 \(k\ge1\) 趋于零，且赋值至少 \(k-1\)。因此该逆一次矩等于 \(-2(1-1/p)\log_p2\)，给出所述 \(b_2\)。
