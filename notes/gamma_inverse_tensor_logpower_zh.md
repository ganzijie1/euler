# 高次对数矩的临界下标

令 \(r\ge0\) 固定，给定整数 \(s\ge1\)，取有限支撑的整数权重 \(w_n\)，下标为正整数，要求
\[
 \sum_n w_n n^j(\log n)^h=
 \begin{cases}1&(j,h)=(0,0),\\0&\text{其他},\end{cases}
 \qquad 0\le j\le s,\quad0\le h\le r.
\]
记最小允许最大下标为 \(M_r(s)\)。在 Schanuel 命题下，若 \(p\le s+1\) 为最大素数且 \(p>2r\)，则
\[
 p^{2r+1}\le M_r(s)\le(s+1)^{2r+1}.
\]
特别地 \(M_r(s)\sim s^{2r+1}\)，在 \(s+1\) 为素数时精确相等。上界无条件，\(r=0,1\) 的下界也无条件。若改为要求所有素因子赋值的形式多项式恒等式，则所有 \(r\) 的下界均无条件。

## 从对数到赋值

这里用到 [OpenAI 的 Schanuel 预印本中陈述的命题](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)。有限个不同素数的实对数由素分解唯一性知在有理数上独立。指数均为整数，所以 Schanuel 命题推出这些对数代数独立。把 \(\log n=\sum_p v_p(n)\log p\) 代入，比较 \((\log p)^h\) 的系数。对任何次数不超过 \(r\) 的多项式 \(R\) 得到
\[
 \sum_n w_n R(v_p(n))=R(0),\qquad
 \sum_n w_n n^j R(v_p(n))=0\quad(1\le j\le s).
\]
当 \(r=1\) 时有理线性独立即已足够。

## 检验连续赋值层

记 \(W_l=\sum_{v_p(n)=l}w_n\)。对任意素数 \(2r<p\le s+1\)，取 \(j=p-1\) 和 \(R(X)=\binom Xl\)，其中 \(0\le l\le r\)。低于 \(l\) 的项自动消失。将等式除以 \(p^{l(p-1)}\) 后模 \(p\) 化，利用 Fermat 小定理得 \(W_l\equiv0\bmod p\)。

若 \(l\ge 2r+1\) 时也都有 \(W_l\equiv0\bmod p\)，取
\[
 R(X)=\prod_{a=r+1}^{2r}(X-a).
\]
则质量公式左侧模 \(p\) 为零，右侧 \(R(0)\not\equiv0\bmod p\)，矛盾。所以必须有某个 \(l\ge2r+1\) 满足 \(p\nmid W_l\)。这证明了下界。

## 用乘法卷积达到上界

令 \(v_i=(-1)^{i-1}\binom{s+1}i\)，\(1\le i\le s+1\)，令 \(V(z)=\sum v_i i^z\)。取整数多项式
\[
 P_r(X)=\sum_{a=r+1}^{2r+1}\binom{2r+1}a X^a(1-X)^{2r+1-a}.
\]
\(P_r\) 在 0 至少消失 \(r+1\) 阶，\(1-P_r\) 在 1 至少消失 \(r+1\) 阶。由 \(V(0)=1,\ V(j)=0\ (1\le j\le s)\)，展开 \(P_r(V(z))=\sum w_n n^z\) 即得全部要求，支撑不超过 \((s+1)^{2r+1}\)。固定 \(r\) 时总变差为 \(e^{O_r(s)}\) 以内。

## 追加负次幂矩

若再要求 \(\sum_n w_n n^{-j}=0\) 对 \(1\le j\le d\)，由[整层检验](gamma_inverse_tensor_cubic_zh.md)得
\[
 N\ge p^{2r+1} M_p(d),\qquad
 M_p(d)=\max_{p^a\le d+1}p^a(d+2-p^a).
\]
理由是若 \(N\) 更小，则所有 \(l\ge2r+1\) 的 \(T_l=\sum_{p^l\mid n}w_n\) 都被 \(p\) 整除，故 \(W_l=T_l-T_{l+1}\) 也如此。对任意非零整数质量 \(b\)，只要 \(p\nmid b\)，同样结论成立。

若只在负次幂处要求普通矩消失，可以把上界构造同一个逆矩解作乘法卷积，但须注意它在原点的高阶对数导数。为保持全部条件，可将质量 1、负次矩消失的逆矩解 \(\lambda\) 先送入 \(1-(1-\widehat\lambda)^{r+1}\)，代价是支撑上限至多升至 \(r+1\) 次幂。对 \(r=1\) 可直接用对数已经消去的双因子解。本段没有断言一般 \(r\) 时混合问题的最优上界。
