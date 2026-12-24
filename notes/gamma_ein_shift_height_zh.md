# 联立对数展开系数给出的指数高度下界

沿用[首项](gamma_ein_shift_first_zh.md)的记号。若 \(N=O(m^2), B\ne0,\ E\le e^{-\lambda m}\)，其中 \(\lambda>0\) 固定，则
\[
 \liminf_{m\to\infty}\frac{\log H}{m}\ \ge\ \min(1,\lambda/8).
\]
F 为非零常数时[截断点消失条件](gamma_ein_shift_cut_zh.md)已排除此情形。以下证明非恒定情形。

## 局部联立

设 \(p^2>m\)，\(h=\lfloor(\lfloor(D-1)/(p-1)\rfloor+1)/2\rfloor\ge1\)，\(K=k\bmod p\) 取最小非负代表。若 \(K\ge2h-1\)，则
\[
 p^h\mid c_k.
\]
在 m 次截断以内，令 \(L=Y+Y^p/p\)。代换 \(Z=1-\exp(-L)\) 为 p 整系数。为自足起见，形式恒等式
\[
 \exp\left(\sum_{j\ge0}Y^{p^j}/p^j\right)
 =\prod_{p\nmid n}(1-Y^n)^{-\mu(n)/n}
\]
由取对数后 Möbius 反演得到。右侧指数为 p 整数，二项式系数由非负整数逼近即为 p 整数，取倒数再截断即可。由 \(F(-\log(1-Z))\) 的整性，\(F(L)\) 在 m 次以内 p 整。

令 \(r=h,\ldots,2h-1\)，提取 \(Y^{k+r(p-1)}\) 再乘 \(p^r\)，得
\[
 \sum_{i=0}^{h-1}\binom{k+i(p-1)}{r-i}p^i c_{k+i(p-1)}
 \equiv0\pmod{p^h}.
\]
模 p 系数矩阵（未知量取 \(p^i c_{k+i(p-1)}\)）等于
\[
 \frac{(K-i)!}{(K-r)!\,r!}r^{\underline i}.
\]
提出列因子与行因子后是连续 h 个节点上的首一多项式求值矩阵，行列式为 Vandermonde 乘积，在 p 处可逆。局部结论得证。

## 累加

若有子列上 \(\log H/m\le1-\epsilon\)，则由首项整除与素数定理，\(k\gg_\epsilon m\)。由截断点消失，\(D\ge(\lambda/2-o(1))m/\log m\)。固定 \(0<\delta<1/4\)，只取
\(m^{1/2+\delta}<p<m^{1-\delta}\)。
在此区间 h 一致为 \(D/(2p)+O(1)\)。例外素数均整除某个 \(k-j\)，其中 \(0\le j\le 3m^{1/2-\delta}\)。这些正整数的乘积对数为 \(O(m^{1/2-\delta}\log m)\)，每个例外素数的 h 至多 \(O(m^{1/2-\delta})\)。故删去的总贡献为 \(O(m^{1-2\delta}\log m)=o(m)\)。由素数对数加权求和，
\[
 \log H\ge\sum_{\rm good}h\log p
 \ge (1/4-\delta+o(1))D\log m-o(m).
\]
令 \(\delta\) 趋零即得所述下界。该结果约束的是普通幂系数，仍允许更高系数的构造。

## 局部指数恰好可达

在只要求 \(F\in\mathbb Z_p[t]\)、截断复合整性与 \(c_1=\cdots=c_{k-1}=0\) 的格中，上述好素数的最小 \(v_p(c_k)\) 恰为 h。[直接使用第一类 Stirling 数的整数格核验](check_gamma_ein_shift_height.py)在 \(p\le19,\ m\le\min(160,p^2-1)\) 的 29130 组适用参数上全部取等。

记 \(R=\lfloor(m-k)/(p-1)\rfloor\in\{2h-1,2h\}\)，\(l=R-h\)。只在 \(k+i(p-1)\) 处取系数 \(p^{h-i}x_i\)，\(0\le i\le l,\ x_0=1\)。由于代换 Z 的线性项为 1，逆代换也 p 整。故只需保证
\[
 A_r=\sum_{i=0}^l\binom{k+i(p-1)}{r-i}x_i
 \equiv0\bmod p^{r-h}\quad(h<r\le R).
\]
对 \(r\le h\) 自动成立，其他剩余类没有贡献。若 \(K\ge R\)，列 \(i=1,\ldots,l\) 在这些行上模 p 可逆，由前述公式提出额外的行因子 r 后即为 Vandermonde。可解 \(A_r=0\)。

剩下 \(R=2h,\ K=R-1\)。写 \(k=qp+R-1\)，由 \(m\ge(q+R)p-1\) 有 \(q+R\le p\)。末行每个系数均被 p 整除。若 \(h=1\)，无需额外条件。否则令
\[
 U(z)=\sum_{i=0}^h(K-i)!\,x_i z^{\underline i}.
\]
前面各行模 p 相当于 \(U(h+1)=\cdots=U(R-1)=0\)。末行除 p 后模 p 等于
\[
 \frac{(q+R)U(R)-R U(R-1)}{R!}.
\]
这是因为二项式分子最后一个因子为 \((q+i)p\)，且 \(i z^{\underline i}=z(z^{\underline i}-(z-1)^{\underline i})\)。若 \(q+R<p\)，加入末行后仍可逆。若 \(q+R=p\)，则 \(m=p^2-1\)。此时末行除 p 的模 p 条件冗余，但更高次整除需另证。

在最后这种情况下直接利用
\[
 \binom{k+i(p-1)}{R-i}=\binom{p^2-1-(R-i)(p-1)}{R-i}.
\]
由相邻二项式系数之比，有
\[
 \frac{A_R+pA_{R-1}}{p^2}
 =\sum_{i=0}^h \binom{k+i(p-1)}{R-1-i}\frac{x_i}{R-i}.
\]
此处 \(R\le p\)，若 \(R=p\) 则 p 为偶数，与 \(h>1\) 矛盾。故分母都是单位。右侧模 p 正好是 \(U(R)/R!\)，因为
\((R-1)^{\underline i}/(R-i)=R^{\underline i}/R\)。
以此式替换末行，就恢复了可逆性，解出全部 \(A_r=0\)。这补全了边界情形。
