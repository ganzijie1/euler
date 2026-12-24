# 牛顿系数的分母与三进收敛

对[共同牛顿系数](gamma_quantum_bessel_newton_zh.md) \(a_n\)，写
\[
 A_r(n)=\frac{3^{n-1}(n-1)!}{\prod_{j=0}^{n-1}(3j+r)},\quad
 |a_n|=A_1(n)+A_2(n),\qquad L_n=\operatorname{den}(a_n).
\]
有一致估计
\[
 \frac{\pi}{\sqrt3}\le\liminf_n\frac{\log L_n}n
 \le\limsup_n\frac{\log L_n}n
 \le C=\sum_{k\ge0}\left(\frac1{k+1/3}-\frac1{k+1}\right)
 =\frac32\log3+\frac{\pi}{2\sqrt3}.
\]
并且 \(\log\operatorname{lcm}(L_n,L_{n+1})\sim Cn\)。

## 两个交错的余数

从差分公式知 \(L_n\mid\operatorname{lcm}(1,\ldots,3n)\)。小于 \(\sqrt{3(n+1)}\) 的素数总共对对数贡献 \(O(\sqrt n\log n)\)。对更大的素数 \(p\ne3\)，令 \(\alpha_r\in[0,p-1]\) 满足 \(3\alpha_r+r\equiv0\bmod p\)，两数按大小为 \(\alpha=p/3+O(1),\ \beta=2p/3+O(1)\)。写 \(n=kp+h,\ 0\le h<p\)。当 \(h>0\)，
\[
 v_p(A_r(n))=-\mathbf1_{\alpha_r<h}.
\]
当 \(h=0\) 两项赋值均为 \(-1\)，此类素数只贡献 \(O(\log n)\)。因此 \(\alpha<h\le\beta\) 时 \(p\mid L_n\)，而 \(h\le\alpha,\ h>0\) 时分母没有 \(p\)。

当 \(h>\beta\) 且 \(h<p-1\)，两个分母同时含 \(p\)。若在 \(n\) 处相消，由
\[
 A_r(n+1)=A_r(n)\frac{3n}{3n+r}
\]
可知在 \(n+1\) 处不会相消，因为两个比值是不同的单位。边界 \(h=p-1\) 只涉及 \(n+1\) 的素因子。

## 求和

固定 \(k\) 时，必出现的区间对应
\[
 \frac n{k+2/3}+O(1)<p<\frac n{k+1/3}+O(1),
\]
全部可能的区间则把左端换成 \(n/(k+1)\)。相邻两项的公分母覆盖后一区间至多差掉端点附近固定个数的素数。先对 \(k<K\) 用素数定理，余项由 \(p\le(n+1)/K\) 控制，总对数 \(O(n/K)\)。再取 \(K\to\infty\)，用部分分式或 digamma 反射、三倍公式即得常数。

## 三进端

对奇数 \(n\)，\(3j+1\) 与 \(3j+2\) 的两组乘积模 3 互为相反数，因此此时可能多出消去。对偶数 \(n\) 则
\[
 v_3(a_n)=n-1+v_3((n-1)!),\qquad
 \lim_{2\mid n,\ n\to\infty}\frac{v_3(a_n)\log3}{n}=\frac32\log3 .
\]
因为 \(\pi/\sqrt3>\frac32\log3\)，即使只考虑无法相消的素数，分母的对数增速也已超过偶数项的三进赋值贡献。这里比较的是单个牛顿系数，线性组合另需估计。

奇数项的精确公式为
\[
 v_3(a_n)=n-1+v_3((n-1)!)+1+2v_3(n).
\]
令 \(s=v_3(n)\)，反转第二个乘积有
\[
 \prod_{j=0}^{n-1}\frac{3j+2}{3j+1}
 =-\prod_{j=0}^{n-1}\left(1-\frac{3n}{3j+1}\right).
\]
记 \(B=\sum_{0\le j<n}1/(3j+1)\)。因为 \(B-n=-3\sum_j j/(3j+1)\)，且映射 \(j\mapsto j/(3j+1)\) 在模 \(3^s\) 的剩余类上为置换，后一和被 \(3^s\) 整除。故 \(v_3(B)=s\)。乘积展开的一阶项赋值恰为 \(1+2s\)，高阶至少为 \(2+2s\)，得到所述公式。因而全部下标的净差满足
\[
 \liminf_n\frac{\log L_n-v_3(a_n)\log3}{n}
 \ \ge\ \frac{\pi}{\sqrt3}-\frac32\log3>0.
\]

## 单项的密度一估计

对任意 \(\epsilon>0\)，满足 \(|\log L_n/n-C|>\epsilon\) 的整数在 \([X,2X]\) 中至多有 \(O_\epsilon(X^{2/3})\) 个，以下只考虑充分大 \(X\)。

对 \(p>\sqrt{6X+3}\)，在 \(h>\beta\) 的一段内部，若 \(n,n+d\) 两次相消，则
\[
 \prod_{j=0}^{d-1}(3n+3j+1)=
 \prod_{j=0}^{d-1}(3n+3j+2)\pmod p.
\]
这是比较 \(A_1/A_2\) 在相隔 \(d\) 步后的值。对于 \(d<p\) 两边之差次数为 \(d-1\)，首项系数为 \(-d3^{d-1}\)，故该段至多有 \(d-1\) 个这样的起点。按相邻两次相消的距离计数，距离不超过 \(H\) 的至多 \(O(H^2)\) 个，更远的至多 \(p/H\) 个。取 \(H=\lfloor p^{1/3}\rfloor\) 得每段相消次数 \(O(p^{2/3})\)。

于是区间内因相消损失的对数总和至多
\[
 O\left(\sum_{p\le6X+3}(X/p+1)p^{2/3}\log p\right)=O(X^{5/3}).
\]
这里用素数的 Chebyshev 上界并按二进区间求和。其余边界和小素数对单个 \(n\) 贡献为 \(o(n)\)。全部可能的区间总权重为 \(Cn+o(n)\)，故损失超过 \(\epsilon X/2\) 的项数满足所述估计。
