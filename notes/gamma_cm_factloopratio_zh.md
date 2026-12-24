# 指数化双积分的相邻系数比

取[系数](gamma_cm_factlooparith_zh.md) \(A_n=A_n(c)\)。则对任意素数 \(p\)、\(c\in\mathbb Z_p,\ m\ge1,\ 0\le r<p\)，有
\[
 \frac{A_{mp+r}}{A_{mp}}\equiv A_r\pmod{p^{2+v_p(m)}} .
\]

令 \(E_p(X)=\exp(\sum_{j\ge0}X^{p^j}/p^j)\)。它的系数在 \(\mathbb Z_p\)，因为对形式对数逐项比较得
\[
 E_p(X)=\prod_{p\nmid d}(1-X^d)^{-\mu(d)/d}.
\]
设 \(H(X)=(1-X)^{-c}\prod_{p\nmid d}E_p(X^d)^{1/d^2}\)。它也有整系数 \(h_j\)，这里的整性均指 \(p\) 进整性。由对数分拆
\[
 F_c(X)=H(X)T(X^p),\qquad
 T(Y)=\exp\left(\sum_{k\ge1}\frac{1-p^{1+v_p(k)}}{p^2 k^2}Y^k\right).
\]
因此 \(h_r=A_r\) 对 \(r<p\) 成立。记 \(t_l=[Y^l]T\)，则 \(v_p(t_l)\ge-2l-v_p(l!)\)。事实上在 \(T(p^2Y)\) 的指数里每项均整，因为 \(2k-2\ge2v_p(k)\)，再展开指数即可。现在
\[
 A_{mp+r}-A_r A_{mp}=\sum_{j=1}^m (h_{jp+r}-A_r h_{jp})t_{m-j}.
\]
由前文 \(A_{mp}\) 的精确赋值，每项除以它后的赋值至少为 \(2j+v_p(m!/(m-j)!)\ge2+v_p(m)\)。[有理数核验](verify_gamma_cm_factloop.py)同时检查了前 320 项。

## 实端极限

若 \(0<c<1\)，则 \(A_n\sim e^{\pi^2/6}n^{c-1}/\Gamma(c)\)。写 \(b_j=[X^j]\exp(\operatorname{Li}_2(X))\)，则 \(b_j\ge0,\ \sum b_j=e^{\pi^2/6}\)。由 \(jb_j=\sum_{l=1}^j b_{j-l}/l\)，先得 \(b_j=O(1/j)\)，再代入得 \(b_j=O(\log(j+1)/j^2)\)。将它与 \((1-X)^{-c}\) 的系数卷积，\(j\le n/2\) 的部分用支配收敛，\(j>n/2\) 的部分为 \(O(n^{c-2}\log n)\)。于是相邻比趋于 1。

特别是对有理 \(0<c<1\)，沿 \(n=k!\)，\(A_{n+1}/A_n\) 在实端趋于 1，在每个不整除参数分母的素数处趋于 \(1+c\)。这两个极限在每个这样的有理参数上都相容。
