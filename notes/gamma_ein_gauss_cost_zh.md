# 二次指数将两尺度插值的最小倍数降到指数级

取 \(U=e^{-x}, V=e^{-x^2}\)，
\(H=2\operatorname{Ein}(x)-\operatorname{Ein}(x^2)\)。令 \(C_*(D,k)\) 为存在总次数至多 \(D\) 的整系数 \(B(x,U,V)\) 使
\[
 C H+B(x,U,V)=O(x^k)
\]
的最小正整数 \(C\)。若 \(100\sqrt k\le D\le k\)，下述推导给出
\[
 k+o(k)\le\log C_*(D,k)\le O(k).
\]
[只使用线性指数](gamma_ein_twoscale_cost_zh.md)时，在 \(D\asymp\sqrt k\) 且常数充分大时，最小倍数的对数为 \(\tfrac12 k\log k+O(k)\)。这里没有估计 \(B\) 的整系数大小。

## 归结为整数导数插值

\(B\) 在原点的各阶导数都是整数。对奇素数 \(p<k\) 有 \(H^{(p)}(0)=2/p\)，所以 \(p\mid C\)，由素数定理得下界。另一方面 \(H\) 前 \(k\) 个导数乘 \(\operatorname{lcm}(1,\dots,k)\) 后全为整数。下面对任意给定的 \(k\) 个整数导数作局部插值，证明使之能以整系数实现所需额外倍数的对数至多 \(O(k)\)。如[纯指数的最小倍数](gamma_ein_scalar_cost_zh.md)所述，可逐素数构造，因能实现的倍数构成 \(\mathbb Z\) 的理想。

对于 \(p\ge\lceil\sqrt{k}\rceil\)，取 \(\lceil\sqrt k\rceil\) 个节点 \(0,-1,\dots\)，总重数 \(k\) 均分，重数相差至多 1。用 \(x^i U^j/i!\) 表示第 \(j\) 个节点的第 \(i\) 个 Taylor 系数泛函。具体说，其第 \(n\) 阶导数为 \(\binom ni(-j)^{n-i}\)（\(n<i\) 时取零）。由节点模 \(p\) 互异，Hermite 插值矩阵模 \(p\) 可逆，且 \(i! \) 为单位，故无额外代价。

## 小素数时替代高次单项式

对 \(p<\lceil\sqrt k\rceil\)，取 \(p\) 个节点 \(0,-1,\ldots,-p+1\)，仍均分总重数 \(k\)。令 \(r=\lceil k/p\rceil\)，则 \(r\ge p\)。希望将 \(x^i/i!\)（\(0\le i<r\)）替换为低次数的 \(T_i(x,V)\)，保持全部导数模 \(p\) 的值。置
\[
 i=2a+\epsilon,\quad 0\le\epsilon\le1,\qquad
 N=4r,\quad l=\lceil\sqrt N\rceil .
\]
用 \(l\) 个整数节点 \(0,-1,\ldots,-l+1\)，均分总重数 \(N\)，构造
\(T_i(x,V)=x^\epsilon F_a(x^2,e^{-x^2})\)，满足
\[
 w_n=\left.\frac{d^n}{dy^n}F_a(y,e^{-y})\right|_{y=0}
 =\begin{cases} a!/i!& n=a,\\0&0\le n<N,\ n\ne a.\end{cases}
\]
这里 \(F_a\) 可依赖 \(i\)。使用有理 Hermite 插值，其单项式为 \(y^b e^{-jy},\ b<r_j\le l,\ j<l\)，其中 \(r_j\) 为节点重数。乘外层 \(U^j\) 后的总次数不超过 \(3l+p+1<100\sqrt k\)。

关键在于 \(w_n\) 满足首一整系数递推，特征多项式为 \(\prod_{j=0}^{l-1}(Z+j)^{r_j}\)。因此所有 \(w_n\in(a!/i!)\mathbb Z\)。对 \(n\ge N\)，对应的 \(x\) 导数为
\[
 \frac{(2n+\epsilon)!}{n!}w_n .
\]
阶乘比的 \(p\) 进估值至少为 \(\lfloor n/p\rfloor\)，大于 \(v_p(i!)\le(r-1)/(p-1)\)。所以全部高阶导数均被 \(p\) 整除。其余奇偶性不符的导数为零。由 Leibniz 公式，乘 \(U^j\) 后仍保持与 \(x^i U^j/i!\) 的导数同余。

这样替换得到的 \(k\) 列导数矩阵在 \(\mathbb Z_{(p)}\) 上可逆。对任意整数目标向量，解出的组合系数为 \(p\) 整的有理数，且实现的是精确导数。

## 多项式系数的代价

内层 Hermite 插值要求的泛函是 \(a!/i!\) 倍的第 \(a\) 次系数。由[部分分式估计](gamma_ein_scalar_cost_zh.md)，所有内层多项式系数的分母估值至多为
\[
 E_p=v_p(r!)+l\,v_p((l-1)!)+l\lfloor\log_p l\rfloor+v_p(l!).
\]
第一项控制 \(a!/i!\)，其余三项来自不同节点的差、展开逆幂和除以导数阶乘。因此
\[
 \sum_{p<\sqrt k} E_p\log p
 \ll\sum_{p<\sqrt k}\frac{k\log p}{p(p-1)}
 +\sum_{p<\sqrt k}\sqrt{k/p}\log k=O(k).
\]
这证明了上界。

[整格计算](verify_gamma_ein_gauss_cost.py)对 \((D,k)=(4,15),(5,21),(6,28),(7,36),(8,45)\) 比较加入 \(V\) 前后的最小倍数。这些小参数在渐近定理的范围外，仅用于探索。
