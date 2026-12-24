# 大分母收敛分数的最短方向保证

在[二维格](gamma_moment_switch_zh.md)中，若 \(b\ge10^{300}\)，\((b,a)\) 本原且 \(0<b\delta<1/3,\ \delta=|b\gamma-a|\)，则该向量在某一阶是唯一最短方向。下界 \(10^{300}\) 取大是为了简化初等估计。

## 选阶

取首次 \(\lambda_n/H_n\le \delta^2/b^2\)，这里 \(H_n\) 是[前文](gamma_moment_many_zh.md)的二次型系数。因 \(H_n\le2\)，有 \(\lambda_n< b^{-4}\)。由 \(S_n\le1+\log(n+1)\) 及 \(\lambda_n\ge\pi/(4S_n)\) 得 \(\log n>b^4/2\)。又 \(H_n\) 递减，\(\lambda_{n-1}/\lambda_n\le3 S_n/(S_n-4)<3.1\)，所以
\[
 1/\sqrt{3.1}\le h=\frac{b\sqrt{\lambda_n/H_n}}{\delta}\le1 .
\]

## 一个带常数的积分界

写 \(Q=P_n/\sqrt{\lambda_n},\ F(z)=\langle Q,\cos(zt)\rangle\)。有
\[
 \|Q\|_{\mathcal H}=1,\quad F(0)=\sqrt{\lambda_n},\quad
 |F(x)|<2b^{-2}\quad (|x|\le Y=e^{1600}).
\]
确实，在 \(|\Im z|\le1/2\)，由 Cauchy–Schwarz，\(|F(z)-F(0)|<10\)。该差在零点至少 \(2n+2\) 阶消失，故实段内至多为 \(10\tanh(\pi Y/2)^{2n+2}\le10\exp(-2n e^{-\pi Y})< b^{-2}\)。

用 \(\chi(t)=\min(1,\max(0,626-t))\)，令 \(A(t)=\chi(t)g(t)/w(t)\)。
因 \(g(t)\le2(1+t)e^{-t}\)，
\[
 \|(1-\chi)g/w\|_{\mathcal H}\le2/\sqrt{626}<0.08 .
\]
另有 \(\|A\|_{L^2(dt)}+\|A'\|_{L^2(dt)}<e^{650}\)。例如
\[
 g/w=\frac{2e^t}{(1+t)^4}
 \left(t+(1-t)\int_0^1 e^{s(t-t^2)}ds\right).
\]
在 \(0\le t\le626\)，积分至多 2，导数可用 2504 界。对 \(A\) 用余弦变换，低频由 \(F\) 的一致界，高频由 Plancherel 和一阶导数界给出
\[
 |\langle Q,A\rangle|\le
 10e^{650}(b^{-2}+1/Y)<0.001 .
\]
这里低频使用带权 Cauchy–Schwarz：
\[
 \int_0^Y|\widehat A(x)|dx
 \le\left(\int_0^\infty(1+x^2)|\widehat A(x)|^2dx\right)^{1/2}
 \left(\int_0^\infty(1+x^2)^{-1}dx\right)^{1/2}
 < 4 e^{650}.
\]
因此 \(|a_n-\gamma|\le0.081\sqrt{\lambda_n}\)。

## 最短方向与计数

于是
\[
 \frac{E_n(b,a)^2}{\sqrt{\det G_n}}
 \le b\delta\left(h+\frac{(1+0.081\sqrt2 h)^2}h\right)
 <3b\delta<1,
\]
中间用凸性检查两端。面积比较即得结论。

[前缀检查](verify_gamma_moment_cf.py)确认前 583720 个正部分商中有 242023 个至少为 3。连续两个递推步骤后分母至少翻倍，因此扣除开头 2000 个部分商，至少仍有 240023 个不同的唯一最短方向。
