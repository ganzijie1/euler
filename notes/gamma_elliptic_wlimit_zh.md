# 互补行列式的逐层同余

沿用[反射差](gamma_elliptic_reflection_zh.md)的记号，令 \(p\) 为奇素数，\(s_r=(-1)^{h_r}\)，
\[
 U_r(z)=s_r W_r(z)/p^{r+1}.
\]
则对 \(r\ge1\) 有逐系数同余
\[
 U_{r+1}(z)\equiv U_r(z^p)\pmod{p^r}.
\]
对任意 \(z\in\mathbb Z_p\)，\(U_r(z)\) 一致收敛，极限只依赖于 \(z\bmod p\)。

## 分带求和

写 \(N=p^r,\ h=h_r\)，对 \(0\le d\le h\) 置
\[
 B_r(d)=s_r N c_h c_{h-d}\frac{(h-d)!h!}{(N-d)!},
 \qquad
 I_{r,d}(z)=\sum_{l=h-d+1}^{h}\binom{N-d}{l}z^l(1-z)^{N-d-l}.
\]
对 \(W_r'\) 的公式从 0 积到 \(z\)，得到
\[
 U_r(z)=-\frac1{4p}\sum_{d=1}^{h} B_r(d) I_{r,d}(z).
\]
确实，\(t^{h-d}(1-t)^h\) 的积分从 0 到 \(z\) 等于 \((h-d)!h!/(N-d)!\) 乘二项分布从 \(h-d+1\) 起的尾和，对换两指数则尾和从 \(h+1\) 起。两式都可求导核对。

## 系数的伸缩

有
\[
 B_r(0)=s_r\frac{\binom{N-1}h^3}{16^{2h}},\qquad
 \frac{B_r(d)}{B_r(0)}
 =\binom Nd\binom hd\prod_{i=1}^d(1-N/(2i))^{-2}.
\]
由 \(c_j/c_{j-1}=(j-1/2)^2/j^2\) 直接相除可得。特别地若 \(e=v_p(d)\)，则 \(v_p(B_r(d))\ge r-e\)。

先看 \(B_{r+1}(0)/B_r(0)\)。用 \((-1)^h\binom{N-1}h=\prod_{i=1}^h(1-N/i)\)，升层后被 \(p\) 整除的下标正好恢复前层，其余因子均为 \(1\bmod p^{r+1}\)。而 \(16^{N(p-1)}\equiv1\bmod p^{r+1}\)。故此比值为 \(1\bmod p^{r+1}\)。

有
\[
 B_{r+1}(pd)/B_r(d)\equiv1\pmod{p^{e+1}} .
\]
对乘积部分仍只须保留 \(p\) 倍数。对两个二项式使用
\[
 \frac{\binom{pA+b}{pd}}{\binom Ad}\equiv1\pmod{p^{e+1}},
 \qquad 0\le b<p,\ A\ge d.
\]
把分子、分母分别写成 \(pd\) 个连续整数的积，删去全部 \(p\) 倍数后留下的单位模 \(p^{e+1}\) 各出现相同次数，删去的部分之比正是 \(\binom Ad\)。于是 \(B_{r+1}(pd)-B_r(d)\) 被 \(p^{r+1}\) 整除。

## 二项式带的伸缩

提取 \(X\) 的系数，利用 \(v_p(N-d)=e\)，有
\[
 ((1-z)+zX)^{p(N-d)}
 \equiv(1-z^p+z^p X^p)^{N-d}\pmod{p^{e+1}} .
\]
这是把模 \(p\) 的同余提升到 \(N-d\) 次幂。由于 \(h_{r+1}=ph+h_1\)，新求和区间内的 \(p\) 倍数恰好是原区间乘 \(p\)，故 \(I_{r+1,pd}(z)\equiv I_{r,d}(z^p)\bmod p^{e+1}\)。乘回 \(B_r(d)\) 后误差属于 \(p^{r+1}\)。其余 \(p\nmid d'\) 的新项本身含 \(p^{r+1}\)，代回即得逐层同余。

继续迭代可知 \(U_{r+t}(z)\equiv U_r(z^{p^t})\bmod p^r\)。在 \(\mathbb Z_p\) 上 \(z^{p^t}\) 一致趋于相应剩余类的 Teichmüller 代表元。因此极限存在且逐剩余类恒定。

[逐系数复算](verify_gamma_elliptic_wlimit.py)核对了 24 组相邻层。
