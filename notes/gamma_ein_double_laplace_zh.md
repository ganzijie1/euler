# 过渡积分的两端展开

沿用[过渡公式](gamma_ein_double_transition_zh.md)，记 \(g(x)=A(\log x)\)，\(\theta=\pi/3,\ b_n=2-2\cos(n\theta)\)，\(b'_n=2\theta\sin(n\theta)\)。置
\[
 L(z)=\int_0^\infty e^{-zx}g(x)\frac{dx}x,\qquad
 M(z)=\int_0^\infty e^{-zx}g(x)\log x\frac{dx}x.
\]
两式在 \(\Re z>-1/2\) 全纯。任取复常数 \(c\)，设 \(W_c=M+cL\)。则
\[
 W_c=(c-\gamma)L+W_\gamma.
\]

## 原点

对 \(|z|<1\) 有
\[
 L(z)=\theta^2+\sum_{n\ge1}\frac{b_n}{n^2}(-z)^n,
\qquad
 W_\gamma(z)=\sum_{n\ge1}
 \frac{b_n(H_n-2/n)+b'_n}{n^2}(-z)^n.
\]
这是对 \((2-2\cos(\theta s))\Gamma(s)/s\) 在各正整数处取值及求导，利用 \(\psi(n)=H_{n-1}-\gamma\)。可先在 \(|z|<1/2\) 积分，再由级数延拓。特别
\[
 zL'(z)=\log\frac{1+z+z^2}{(1+z)^2}
\]
对正实 \(z\) 成立，因右侧在 \(z\mapsto 1/z\) 下不变，
\(L(z)+L(1/z)=\theta^2\)。

## 无穷远

对 \(z>1\)，直接代入
\(g(x)=\sum_{n\ge1}(-1)^{n-1} b_n x^n/(n\,n!)\)，得
\[
 L(z)=\sum_{n\ge1}\frac{(-1)^{n-1}b_n}{n^2z^n},\qquad
 W_\gamma(z)=\sum_{n\ge1}\frac{(-1)^{n-1}b_n}{n^2z^n}(H_{n-1}-\log z).
\]
绝对逐项积分由 \(z>1\) 保证。合并两端即给出
\[
 W_\gamma(z)+W_\gamma(1/z)=
 -L(z)\log z+\sum_{n\ge1}
 \frac{(-1)^{n-1}}{n^2 z^n}\left(\frac{b_n}{n}-b'_n\right).
\]
将 \(W_\gamma\) 改成 \(W_c\) 时，右边只多出 \((c-\gamma)\theta^2\)。这正是 \(W_c(0)\)，故用原点常数项归一化以后，反演关系对所有 \(c\) 一致。它无法单独判别 \(\gamma\) 是否有理。

## 有理参数的系数问题

取任意常数 \(c\)，从 \(z^n\) 系数中扣掉明确的 \(b'_n\) 项，余下系数为有理数对所有 \(n\ge1\) 成立，当且仅当 \(c-\gamma\in\mathbb Q\)。只看 \(n=1\) 就足以得到必要性。这说明需要从积分独立证明系数性质。
