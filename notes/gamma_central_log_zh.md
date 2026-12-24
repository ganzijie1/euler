# 在负平方数上插值对数

取整数 \(1\le r<N\)，记 \(h_N=H_N-1/(2N)\)，\(E\) 是前移一格，\(\delta=E+E^{-1}-2\)。设
\[
 D_j=2j(2j+1)\binom{2j}j,\quad
 W_r=1-\sum_{j=1}^r\frac{(-1)^j}{D_j}\delta^j.
\]
则
\[
 0<(-1)^r(\gamma-h_N+W_r\log N)
 \le \frac{(2r+2)!}{2 D_{r+1}}\frac{1}{(r+1)\prod_{i=1}^r(N^2-i^2)}
 \frac{1}{N^2}.
\]
以下对上界的因子单独核算。

## Bernoulli 泛函

令 \(P_j(t)=2\prod_{i=0}^{j-1}(t+i^2)/(2j)!\)，有
\[
 P_j(-x^2)=(-1)^j\left(\binom{x+j-1}{2j}+\binom{x+j}{2j}\right).
\]
令 \(\mathcal B(x^k)=B_k\) 且 \(B_1=-1/2\)。由指数生成函数
\[
 \mathcal B\binom{x+s}{n}=[u^n](1+u)^s\log(1+u)/u
 =\frac{(-1)^{n-s}}{(n+1)\binom ns}\quad(0\le s\le n).
\]
最后等式也可对 \(\binom{s}{n+1}\) 关于 \(s\) 求导得到。记 \(d\mu(t)=dt/(e^{2\pi\sqrt t}-1)\)。由 Bernoulli 矩公式
\[
 \int_0^\infty P'_j(t)d\mu(t)=-\tfrac12\mathcal B(P_j(-x^2))=D_j^{-1}.
\]

## 插值与严格余项

在 \(0,-1^2,\ldots,-r^2\) 处插值 \(f(t)=\log(1+t/N^2)\)。插值多项式为
\[
 P(t)=\sum_{j=1}^r(-1)^j(\delta^j\log N)P_j(t).
\]
事实上在 \(t=-x^2\) 上对应偶函数 \(\log(N+x)+\log(N-x)-2\log N\)。提取中心差分 \(\delta^j\) 在原点的值时，低阶多项式被消去，更高阶在所用格点为零，而第 \(j\) 阶给出 \(2(-1)^j\)。

用 \(f(t)=\int_{N^2}^\infty (1/s-1/(s+t))ds\) 得精确余项
\[
 f(t)-P(t)=(-1)^r\int_{N^2}^\infty
 \frac{\prod_{i=0}^r(t+i^2)}{(s+t)\prod_{i=0}^r(s-i^2)}ds .
\]
\(t/(s+t)\) 和其余因子 \(t+i^2\) 在正半轴递增。对 \(t\) 求导后，绝对值至多把分子换成导数并把 \(s+t\) 换成 \(s\) 得到的量。用 \(s-i^2\ge s(1-i^2/N^2)\)，积分给出
\[
 \int_{N^2}^\infty\frac{ds}{s\prod_{i=0}^r(s-i^2)}
 \le\frac{1}{(r+1)N^2\prod_{i=1}^r(N^2-i^2)}.
\]
最后由 Binet 公式 \(\int f' d\mu=\gamma-h_N+\log N\) 得证。

## 同时清分母的余量

所有 \(D_j\) 在 \(1\le j\le r\) 上的最小公倍数正是 \(C_r=2\operatorname{lcm}(1,\ldots,2r+1)\)。事实上，每个素数幂 \(q\le2j+1\) 在 \(D_j/2\) 的赋值计数中有三种可能贡献：
\(q\mid j\)，\(q\mid 2j+1\)，或 \(2(j\bmod q)\ge q\)。它们互斥。反向对奇素数幂取 \(j=(q-1)/2\)，二次幂取 \(j=q/2\)。

故当 \(N\le 2r+1\) 时，\(C_r h_N\) 及 \(C_r W_r\) 的所有系数均为整数。并且 \(W_r\) 的系数绝对值和一致有界，因为 \(\sum 4^j/D_j<\infty\)。令 \(r/N\to x\in(1/2,1)\)，上界乘 \(C_r\) 后的对数至多
\[
 -N\left((1+x)\log(1+x)-(1-x)\log(1-x)-2x\log x-2x+o(1)\right).
\]
括号中常数在 \(x=1/\sqrt{1+e^2}\) 取得无约束最大值，但这不在当前区间内。在 \(x=1/2\) 处取 \(r=\lfloor N/2\rfloor\) 同样能清分母，余量为 \(\frac32\log 3-1>0.6479\)。令
\[
 R_N=\prod_{k=-r}^r(N+k)^{[E^k] C_r W_r}\in\mathbb Q_{>0}.
\]
若 \(\gamma\) 有理，则最终 \(\log R_N\) 与一个整数的距离至多 \(e^{-0.6479 N}\)，符号由 \(r\) 的奇偶性确定。\(R_N\) 的分子分母可能极大，单凭其有理性无法排除这种贴近。
