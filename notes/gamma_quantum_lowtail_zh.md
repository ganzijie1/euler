# 半阶以下的精确二列格

沿用[正积分](gamma_quantum_tail_zh.md)的 \(D=N!,T,I_N\)。若 \(0<\sigma<1/2\) 固定，无条件有
\[
 \min_{1\le l\le D^\sigma}\|l I_N\|_{\mathbb Z}=D^{-\sigma+o(1)} .
\]
更强地，充分大 N 时，对 \(1\le l\le\sqrt D\exp(-C N)\) 有
\(l\|l I_N\|\ge\exp(-C N)\)，其中 C 为某个绝对常数。

## 显式基

取 \(0\le n<N/2,\ J=N-n-1,\ d=J-n,\ M=(J+1)!n!\)。定义
\[
 q(x)=\sum_{i=0}^n\binom ni\frac{(J+1)!}{(d+i+1)!}x^{d+i},
 \qquad p=[q\widehat F]_{\ge0},\quad
 \widehat F=\sum_{l\ge0}(-1)^l l!x^{-l}.
\]
置 \(Q=(\theta+1)q,\ P=\theta p-x(p-q)\)。则
\[
 qP-pQ=(-1)^{d+1} Mx^d.
\]
在 1 处两行 \((q,p),(Q,P)\) 构成整格 \(v\equiv Tu\bmod M\) 的基。

事实上 \(q\widehat F\) 的负 l 次系数为
\[
 (-1)^{d+l}(J+1)!\sum_{i=0}^n(-1)^i\binom ni
 \prod_{r=2}^l(d+i+r).
\]
这是整数多项式的 n 阶差分乘带符号阶乘，故被 M 整除，且 \(l\le n\) 时为零。用 \(\theta-x\) 作用后同余保持，由 \(M\mid D\) 得两行在 1 处的同余。无穷远减列后行列式次数至多 \(J-n=d\)。又 q 和 Q 被 \(x^d\) 整除，\(P(0)=0\)，
\[
 p(0)=(-1)^d(J+1)!\int_0^1t^d(1-t)^n\,dt=(-1)^dd!n!.
\]
故最低项系数如上，特别地在 1 处的行列式绝对值恰为格指数。[整数复算](verify_gamma_quantum_lowtail.py)覆盖 675 组。

## 高度和比较

直接由系数有某个常数 A 一致满足
\[
 |q(1)|+|Q(1)|\le e^{AN} n!,\qquad
 |p(1)|+|P(1)|\le e^{AN}(N-n)! .
\]
第一式用 \((J+1)!/(d+1)!=n!\binom{J+1}n\)，第二式用 \(x^i\) 对多项式部分的系数贡献最多为 \(i!\)。对任意 \(v\equiv Tu\bmod D\) 的非零整数对，和至少一条基向量的行列式不为零，故
\[
 1\le e^{AN}(|u|/n!+|v|/(N-n)!).
\]
令 \(u=l,\ v=lT+(-1)^NDk\)，k 为最近整数。取最小 n 使 \(n!\ge 2e^{AN}l\)。当 \(l\le\sqrt D\exp(-CN)\) 且 C 足够大时有 \(n<N/2\)，并有 \(n!\le2Ne^{AN}l\)。故
\[
 |v|\ge\tfrac12 e^{-AN}(N-n)!\ge D e^{-O(N)}/l.
\]
因 \(|v|\le l+D\|lI_N\|\)，进一步增大 C 便得结论。上界由抽屉原理给出。

这个论证用到 \(n<N/2\)。在 \(\sqrt D\) 附近，v 的估计与 \(gl\) 本身可能发生抵消。
