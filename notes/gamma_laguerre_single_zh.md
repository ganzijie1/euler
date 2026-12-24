# 单个拉盖尔截断值的分母下界

沿用[移动截断点](gamma_laguerre_cut_zh.md)。本篇推导对 \(1\le m<N,\ m=o(N)\) 有
\[
 \log\operatorname{den}(A_{m,N})\ge (1/4-o(1))N\log N.
\]
证明利用[阶乘加权辅助行](gamma_ein_hp_all_a_zh.md)的方法。这里需要另行处理一个共振下标及一个对数解。

## 倒序系数

记 \(d=N-m,\ q_j=j!\binom Nj^2,\ \theta=z\,d/dz\)，定义
\[
 Q=\sum_{j=0}^N q_j z^j,\qquad
 T=\sum_{0\le j\le N,\ j\ne d}\frac{q_j}{j-d}z^j,\qquad
 Z=q_d z^d .
\]
则
\[
 A_{m,N}=2H_m-H_d+\frac{T(-1)}{Z(-1)}.
\]
事实上 \(x^s\) 的投影在 \(x^i\) 处的系数为
\[
 \frac{(-1)^{N-i}\Gamma(s+1)}{i!^2(N-i)!}
 \frac{\prod_{j=0}^N(s-j)}{s-i}.
\]
这由对 \(\binom sk\binom ki\) 作交错部分和得出。对 \(s=m\) 求导并加入 \(\gamma\) 倍的值，\(i=m\) 给出 \(2H_m-H_d\)，其余项令 \(j=N-i\) 即得公式。

有 \(\theta Q=z(N-\theta)^2 Q,\ \theta T=dT+Q-Z\)。先考虑舍去强迫项 \(-Z\) 的四维系统，以 \(\partial=z\theta\) 求导，列坐标为 \(1,Q,\theta Q,T\)。一般解的坐标写作 \(c,F,\theta F,G\)，满足
\[
 \theta c=0,\quad
 \theta^2F=(2N+1/z)\theta F-N^2F,\quad
 \theta G=dG+F.
\]
记对应的 \(\partial\) 矩阵为 \(M\)，它的元素是次数至多一的整系数多项式。

## 辅助行

固定 \(0<\lambda<1/4,\ 0<\delta<1/2\)，置 \(k=\lfloor\lambda N\rfloor,\ L=\lfloor(4-\delta)k\rfloor\)，故充分大时 \(L<d\)。存在非零整多项式行
\[
 p=(a,b,c_1,h)=\sum_{i=0}^k i! v_i z^i,\qquad
 \log\max_i\|v_i\|_\infty=O_{\lambda,\delta}(N)
\]
使 \(pY\) 在零点至少消失 \(L\) 阶，其中 \(Y=(1,Q,\theta Q,T)^{\mathsf T}\)。

令 \(D_*=\operatorname{lcm}(1,\ldots,N+k+1)\)。第 \(l\) 个系数方程乘 \(D_*^2/l!\) 后系数为整数，因 \(i!(l-i)!/l!=1/\binom li\)，二项式系数整除 \(D_*\)（逐素数按进位次数计算），且 \(T\) 只多一个小分母。各系数大小至多 \(\exp(O(N))\)。由 \(4(k+1)-L\ge\delta k\) 用抽屉原理可得所需行。相同整除结论对 \(pY\) 的全部系数均成立。

## 两个坐标非零

对 \(0\le l<L\)，定义
\[
 R_i(X)=\frac{(X)_{\underline i}}{\prod_{j=1}^i(N-X+j)^2},\quad
 W(X)=\sum_{i=0}^k R_i(X)\left(b_i+(X-i)c_{1,i}+\frac{h_i}{X-i-d}\right),
\]
下标指实际幂系数。由 \(q_{l-i}/q_l=R_i(l)\)（负下标按零处理），得 \(a_l+q_l W(l)=0\)。清分母后 \(W\) 的分子次数至多 \(3k+2\)。若 \(a=0\)，有 \(L\) 个根，故 \(W=0\)。在 \(X=d+i\) 处，\(h_i\) 项有单极点或三阶极点。前者对应 \(d+i\le N\)，此时其余项无极点。后者对应 \(d+i>N\)，此时其余项至多二阶。故 \(h_i=0\)。余下从最大下标 \(i\ge1\) 的 \(N+i\) 二阶极点依次消元，得全部 \(b_i,c_{1,i}\) 为零，最后一次多项式也为零，矛盾。因此 \(a\ne0\)。若 \(h=0\)，则分子次数至多 \(2k+1\)，在 \(k<l<L\) 处均为零，同样矛盾。故 \(h\ne0\)。

## 四行独立

在避开零点的小圆盘上，考虑齐次四维系统的任意解。先说明若
\[
 R F+S\theta F=P_0,\qquad R,S,P_0\in\mathbb C(z),\quad (R,S)\ne(0,0),
\]
则 \(F\) 必为 \(Q\) 的常数倍。否则
\(Q\theta F-F\theta Q=C z^{2N}e^{-1/z}\)，其中 \(C\ne0\)，由二阶方程直接得到。若 \(RQ+S\theta Q=0\)，与上式消元即与指数函数的超越性矛盾。否则解出 \(F\) 为有理函数与 \(e^{-1/z}\) 乘有理函数之和。分别代回方程，两部分均须为解。后一个非零部分写作 \(e^{-1/z}B\)，它不可能在非零有限点有极点，故 \(B\) 为 Laurent 多项式。代入方程得到
\[
 (\theta-N)^2B+z^{-1}(\theta-2N-1)B=0.
\]
最高幂须为 \(N\)，最低幂须为 \(2N+1\)，不可能。故后一个部分为零，有理解与 \(Q\) 的 Wronskian 也不可能含上述非零指数因子。

若某个解满足 \(ac+bF+c_1\theta F+hG=0\)，解出 \(G\) 后施行 \(\theta-d\)，再用二阶方程，可得上面的有理关系。这里 \(R,S\) 不能同时为零，否则代入 \(F=Q,\ c=0\) 就给出有理函数 \(G_0\) 满足 \((\theta-d)G_0=Q\)，但左边在原点的 Laurent 展开第 \(d\) 项为零，右边为 \(q_d\ne0\)。所以 \(F\) 为 \(Q\) 的常数倍，此时 \(G\) 为有理函数，仍由第 \(d\) 项比较得 \(F=0\)。于是 \(G=C'z^d\)，由 \(a,h\ne0,\ \deg a<d\) 得 \(c=C'=0\)。

令 \(p_0=p,\ p_{j+1}=\partial p_j+p_jM\)。上段证明一组基本解经 \(p\) 投影后在常数域上线性独立。由解析函数的 Wronskian 判据，前四行行列式非零。

## 在负一处取值

记前四行的行列式为 \(\Delta\)，其次数至多 \(4k+6\)。由
\[
 p_{j+1}Y=\partial(p_jY)+z(p_j)_4 Z
\]
及 \(d>L\)，所有 \(p_j Y\) 至少消失 \(L\) 阶。用 \(Y\) 作第一列的列替换，知 \(z^L\mid\Delta\)。因此 \(\Delta\) 在 \(-1\) 的消失阶至多 \(4k+6-L\)。对行列式施行 \(\partial\) 时，结果为分别将一行换成下一行后求和，再减去 \(\operatorname{tr}(M)\Delta\)。迭代即知 \(j\le4k+9-L\) 的各行在 \(-1\) 处张成四维空间。

\(D_*^2 pY\) 每项系数被对应次数的阶乘整除，且最低次数至少 \(L\)。故其全部系数被 \(L!\) 整除。因 \(L!\mid q_d\)，上面的递推给出
\[
 D_*^2 p_j(-1)Y(-1)\in L!\mathbb Z .
\]
各行在这个范围内的高度至多 \(k!\exp(O_{\lambda,\delta}(N))(C N^2)^j\)，由矩阵条目及导数逐项估计得到。

取 \(T(-1)/Z(-1)=u/v\) 为既约分数，\(v>0\)。在四维中，行 \(B=(0,0,0,v)\) 满足
\[
 B Y(-1)=uZ(-1)\in L!\mathbb Z .
\]
这一步仅需要分母 \(v\)，无需分子上界。选出三条 \(p_j(-1)\) 与 \(B\) 组成非零整数行列式。用 \(Y(-1)\) 作第一列的列替换，乘 \(D_*^2\) 后所得整数被 \(L!\) 整除。由此
\[
 \log v\ge\log L!-3\log k!-6(\delta k+10)\log N-O_{\lambda,\delta}(N).
\]
由倒序公式 \(v\mid D_*\,\operatorname{den}(A_{m,N})\)，故除以 \(N\log N\)，先令 \(N\) 增大，再令 \(\delta\downarrow0,\lambda\uparrow1/4\)，结论得证。


