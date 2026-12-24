# 正多项式逼近可同时指定有限处的导数

在[两族逼近](gamma_period_positive_limit_zh.md)中，固定正整数 \(d\)。对每个素数 \(p\)、整数 \(j\ge0,\ 1\le l\le d\)，预先指定 \(c_{p,j,l}\in\mathbb Z_p\)。采用 \(\log_p(p)=0\) 的对数分支，在各整数点用它解释 \(T^s\) 的导数。仍可保持前文全部结论并同时满足
\[
 F_{T,p}^{(l)}(j)\equiv c_{p,j,l}\pmod{p^{\lfloor\log_p T\rfloor}}
 \quad(p\le T,\quad 0\le j\le M,\quad1\le l\le d).
\]
下标 \(p\) 指在该整数附近取局部展开 \(T^j\exp((s-j)\log_p T)\)。本节推导待复核。

## 一个公共的插值基

置 \(N=(d+1)(M+1)\)，\(D(s)=\prod_{i=1}^N(s+i)\)。对 \(j=0,\ldots,M,\ 1\le l\le d\)，选有理多项式 \(V_{jl}\)，次数小于 \(N\)，使
\[
 R_{jl}=V_{jl}/D,\qquad
 R_{jl}^{(a)}(b)=\mathbf1_{(a,b)=(l,j)}
 \quad(0\le a\le d,\ 0\le b\le M).
\]
可取 \(V_{jl}\) 等于
\[
 L_j(s)(s-j)^l
 \left[\frac{D(s)}{l!L_j(s)}\right]_{\le d-l,\ j},\qquad
 L_j(s)=\prod_{b\ne j}\left(\frac{s-b}{j-b}\right)^{d+1}.
\]
截断记号指在 \(j\) 处的 Taylor 展开。所有分式在负整数处的留数作系数给出多项式 \(U_{jl}(x)\)，使 \(\int_0^1x^s U_{jl}(x)\,dx=R_{jl}(s)\)。

系数分母同时整除
\((M!)^{d+1}(M!)^d d!(N-1)!\)。
第一项来自 \(L_j\)，第二项控制至多 \(d\) 次展开中的差值倒数，最后一项控制 \(D'(-i)\)。由 \(N=O_d(T/\log T)\)，这个整数以及所有留数绝对值都是 \(e^{O_d(T)}\)，后者直接用每个乘积因子 \(O_d(N)\) 和展开项数估计。

## 局部目标与实数大小

令 \(R(s)=\int_0^1 x^s P_T(x)\,dx\) 用前文的原多项式定义，令 \(c_{p,j,0}=j!\)。对 \(l\ge1\)，目标改变量为
\[
 u_{p,j,l}=T^{-j}\sum_{a=0}^l\binom la(-\log_p T)^{l-a}c_{p,j,a}
       -R^{(l)}(j).
\]
因 \(T^jR(j)=j!\)，零阶无需改动。存在 \(A\le e^{O_d(T)}\) 使全部 \(Au_{p,j,l}\in\mathbb Z_p\)。取 \(T^M\) 乘原系数公共分母，再乘 \(\operatorname{lcm}(1,\ldots,\deg P_T+M+1)^{d+1}\) 即可。

记 \(L=\operatorname{lcm}(1,\ldots,T)\)，取 \(B\equiv1\bmod L\)，大小为 \(e^{C_dT+o(T)}\)，其中 \(C_d\) 充分大。对每对 \(j,l\)，用中国剩余定理取
\[
 z_{jl}\equiv ABu_{p,j,l}\pmod{p^{v_p(AL)}}\quad(p\le T)
\]
且 \(|z_{jl}|\le AL\)。于是 \(z_{jl}/(AB)\) 与 \(u_{p,j,l}\) 之差满足指定精度，实绝对值至多 \(L/B\)。

把
\[
 \sum_{j,l}\frac{z_{jl}}{AB}\,U_{jl}(x)
\]
加到 \(P_T(x)\) 上。因各 \(U_{jl}\) 的系数上界，选取足够大的 \(C_d\) 后修正项在 \([0,1]\) 上小于 \(e^{-3T}\)。故严格正性、整数矩及复域逼近全部保留。新公共分母仍为 \(e^{O_d(T)}\)。由乘积微分公式以及 \(T^j\) 和 \(\log_p T\) 的局部整性，各处目标同时达到。

因此即使两族在所有这些有限处趋向同一组预先指定的值，实对数平移后的极限依旧不同。这里并未要求所有级别来自同一个固定的上同调对象，也没有对全部素数同时施加同一个比较同构。
