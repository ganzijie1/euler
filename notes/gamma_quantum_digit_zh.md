# 半阶处的精确同余与实端逼近

沿用[重节点插值](gamma_quantum_hermite_zh.md)的权重与记号。取素数 \(p\ge5\)，令 \(D=(p-1)/2,\ M=p^{p-1}\)，并写 \(a_p=2p\Gamma_p'(0)/(p-1)\)，其中 \(\Gamma_p\) 为 Morita 函数。

**命题**　对每个 \(0\le r<p\)，有
\[
 R_{pD+r}-a_p\equiv 2p^{p-2}\pmod M .
\]
所以该差的赋值恰为 \(p-2\)。取系数和为 1 的任意 \(p\) 整线性组合，这一偏差均保留。这里的 \(D\) 比前文大 1。

## 有限插值

对 \(X\in\mathbb Z_p\) 写
\[
b(X)=-2\log_p(-(p-1)!)+
\sum_{m\ge1}b_mX^m,\qquad
b_m=\frac{2(-1)^mp^m}{m}\sum_{i=1}^{p-1}i^{-m}.
\]
这是 \(-2\sum_{i=1}^{p-1}\log_p(pX+i)\) 的展开。取 \(b_*\) 保留至 \(m=p-2\)，令 \(f(0)=0,\ f(X+1)-f(X)=b_*(X)\)。由有限域幂和，\(v_p(b_m)\ge m+1\) 对 \(1\le m\le p-2\) 成立。故 \(f\) 的 \(j\) 次系数被 \(p^j\) 整除。其余 \(m\ge p-1\) 满足 \(m-v_p(m)\ge p-1\)，对整数点取值和一阶导数均可模 \(M\) 舍去。

模 \(M\) 构造
\[
 F_r(X)=\exp(f(X))\prod_{i=1}^r(pX+i)^{-2}.
\]
因 \(f\) 各系数均在 \(p\mathbb Z_p\) 中，指数展开自外层第 \(p-1\) 次起可舍去，理由是 \(j-v_p(j!)\ge p-1\) 对 \(j\ge p-1\) 成立。故 \(F_r\) 可取次数至多 \(p-2\)。由差分及其求导，
\[
 F_r(k)\equiv U(pk+r)^{-2},\quad
 F_r'(k)\equiv F_r(k)(f'(0)-2pL_{pk+r})\pmod M,
\]
其中 \(U(n),L_n\) 分别为 \(1\) 至 \(n\) 中不被 \(p\) 整除的整数的积、倒数和。

对 \(\deg P\le2D\) 有
\[
\sum_{k=0}^D\binom Dk^2(P'(k)-2(H_k-H_{D-k})P(k))=0
\]
（将 \(P(X)/\prod_{k=0}^D(X-k)^2\) 在无穷远展开）。代入 \(F_r\)，用 \(pH_{pk+r}=H_k+pL_{pk+r}\) 和权和模 \(p\) 为 \(\binom{p-1}D\ne0\)，得到
\[
 R_{pD+r}\equiv -f'(0)/(p-1)\pmod M .
\]

## 平均时恢复的一位

令 \(K=p^s\)，则
\[
\lim_{s\to\infty}\frac1K\sum_{k=0}^{K-1}b(k)
=\lim_{s\to\infty}\frac{-2\log_p\Gamma_p(pK)}K
=-2p\Gamma_p'(0).
\]
截断多项式的平均为 \(f(K)/K\)，极限是 \(f'(0)\)。为处理尾项，将 \(X^m\) 展成 \(\sum_{j=0}^m S(m,j)j!\binom Xj\)，其中 \(S(m,j)\) 为第二类 Stirling 数。各项平均为
\[
 S(m,j)\frac{j!}{j+1}\binom{K-1}j.
\]
对 \(j\ge0\)，\(v_p(j!/(j+1))\ge-1\)。事实上若 \(p^e\mid j+1\)，则 \(j\ge p^e-1\)，故 \(v_p(j!)\ge e-1\)。这给出一致的尾估计，并允许交换极限及求和。

当 \(m\ge p+1\) 时 \(m-v_p(m)\ge p\)，故这些项平均后模 \(M\) 为零。\(m=p\) 的倒数幂和模 \(p\) 为零，也可舍去。仅 \(m=p-1\) 留下贡献，且
\[
 b_{p-1}\equiv 2p^{p-1}\pmod{p^p},\qquad
 p\,\frac1K\sum_{k=0}^{K-1}k^{p-1}\equiv-1\pmod p\quad(s\ge1).
\]
后一式来自 \(j=p-1\) 项与 Wilson 同余。于是
\[
-2p\Gamma_p'(0)\equiv f'(0)-2p^{p-2}\pmod M.
\]
与有限插值相减即得命题。对前文 \(1\le d\le(p-3)/2\)，同一计算只保证 \(R_{pd+r}\equiv a_p\bmod p^{2d+1}\)，因为插值只能消去到次数 \(2d\)。

[验证程序](verify_gamma_quantum_digit.py)用 Bernoulli 数计算幂平均的极限并独立展开各个有理斜率。

## 以新的有理数保留两端近似

写 \(h=\lfloor\log_2(p-1)\rfloor\)，令
\[
 T_r=-2(pH_r-H_D)/(p-1),\quad X=T_{2^h}-h(T_{2D}-T_D),\quad Y=T_0.
\]
由上一节可从任一半阶系数读出 \(u\in[0,M)\)，即把 \(R_{pD+r}-2p^{p-2}\) 模 \(M\) 化为整数代表。设 \(q=pM-1\)，对 \(Z=X,Y\) 取
\[
 N(Z)=-u+M\left\lfloor(qZ+u)/M+1/2\right\rfloor,\qquad C(Z)=N(Z)/q .
\]
则 \(C(Z)\equiv a_p\bmod M\)，且 \(|C(Z)-Z|\le M/(2q)\)。由调和数展开
\[
 C(X)+2\gamma=\left(2-\frac1{\log 2}\right)\frac{\log p}p+O(1/p),
\quad C(Y)=2\frac{\log p}p+O(1/p).
\]
这里 \(H_{2D}-H_D=\log 2-1/(4D)+O(D^{-2})\)，取整误差不改变首项。这两个有理数仅保留指定精度的同余与实端主项，未证明它们本身来自原联络的系数。

两数最小公分母 \(Q\) 满足 \(M/2<Q\le pM-1\)（充分大的 \(p\)）。下界来自非零整数 \(Q(C(X)-C(Y))\) 是 \(M\) 的倍数且绝对值小于 \(2Q\)。因此共同分母的对数为 \(p\log p+O(\log p)\)。原始分母 \(q\) 下，
\[
 \frac{|N(X)+2q\gamma|}{M}\sim (2-1/\log 2)\log p .
\]
这个比较只度量大小。若 \(-2\gamma=b/c\) 为非零最简有理数，则对充分大素数 \(p\)，\(cN(X)-bq\equiv b\bmod p\)，甚至无法除掉单个 \(p\)。不能将局部斜率的同余直接用作实端线性形式的整除性。

## 固定次数的张量检验

设 \(\alpha=-2\gamma\)。在反证假设 \(\alpha\in\mathbb Q\) 下，取任意固定非零 \(P\in\mathbb Q[U,V]\)，次数为 \(e\ge1\)。令 \(k\) 为在 \((\alpha,0)\) 的消失阶，允许 \(k=0\)，\(P_k\) 为平移后的最低次齐次项。则
\[
 \frac{q^e}{M^e}P(C(X),C(Y))
 \sim P_k(2-1/\log2,2)\ p^{e-k}(\log p)^k .
\]
事实上 \(P_k\) 的系数在这一假设下为有理数。由 Hermite--Lindemann，\(\log2\) 超越，故 \(2-1/\log2\) 超越。非零齐次多项式 \(P_k(Z,2)\) 是非零一元多项式，因而首项常数非零。将两条实端展开代入 Taylor 公式并用 \(q/M\sim p\) 即得。右侧绝对值总是趋于无穷。

由此，使用原分母 \(q^e\) 清分母，即使允许每次张量积获得一个完整的模数因子 \(M\)，固定多项式也无法让该量趋零。此结论只涉及这对新有理数和指定归一化。它没有排除系数随 \(p\) 变化的辅助多项式、额外约分或别的周期坐标。尤其不能由此推断反证假设为假。
