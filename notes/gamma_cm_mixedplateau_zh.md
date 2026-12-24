# 混合阶数的 Sondow 积分与 Gregory 截断

记 \(H_j=\sum_{k=1}^j1/k,\ C_n=\binom{2n}n\)，并设
\[
 F_n(X)=\sum_{k=0}^n\binom nk^2 X^k,\quad
 b_{n,k}=2\binom nk^2(H_{n-k}-H_k),\quad
 W_{n,j}=\sum_{k<j}b_{n,k},\quad D_n(X)=\sum_{j=1}^n W_{n,j}X^{j-1}.
\]
对非负整数 \(a\) 考虑 [Sondow 积分](https://arxiv.org/abs/math/0209070) 的平移
\[
 I_{n,a}=\int_{[0,1]^2}\frac{(xy)^a(1-x)^n(1-y)^n}{(1-xy)(-\log(xy))}\,dx\,dy
 =C_n\gamma-\sum_k\binom nk^2H_{a+k}+\sum_jW_{n,j}\log(a+j).
\]
[原笔记](euler-mascheroni-exponential-period.md#exact-log-elimination-in-short-shifted-sondow-combinations) 的部分分式证明从 \(a+1\) 开始求和即得，包括 \(a<n\)。

## 截断精度

直接展开积分，或取 Mellin 变换后作部分分式分解，得
\[
 \int_X^1(1-u)^n(1-X/u)^n\frac{du}u
 =(-\log X)F_n(X)-(1-X)D_n(X).
\]
左端在 \(X=1\) 有 \(2n+1\) 阶零点。于是对 \(B(z)=z/(-\log(1-z))\)
有 \(B(z)D_n(1-z)=F_n(1-z)+O(z^{2n})\)，特别地 \(D_n(1)=C_n\)。
若 \(0\le a<n\)，取 [Gregory 公式](gamma_cm_gregorysmall_zh.md) 中的多项式为 \(X^aD_n(X)\)，任何 \(n+a<N\le2n\) 都有
\[
 S_N=\sum_{i=1}^{N-1}\frac{[z^i]((1-z)^aF_n(1-z))}{i}
 =-\sum_k\binom nk^2H_{a+k}.
\]
末式用 \(\int_0^1 ((1-z)^m-1)dz/z=-H_m\)。分母整除 \(\mathrm{lcm}(1,\ldots,n+a)\)。

## 跨阶同余

固定整数 \(l\ge1,\ 0\le i<l\)。对充分大素数 \(p\)，令 \(m=lp,\ n=m+h,\ 0\le h<p\)。存在与 h 无关的 p 进单位 \(u\)，使
\[
 p W_{n,j}\equiv u C_n\pmod {p^e},\qquad
 ip+h<j\le(i+1)p,\qquad e=2+\mathbf1_{2i+1=l}.
\]
即使 \(2h>p\) 也成立。区间内相邻差为 \(p b_{n,k}\)，其中二项式含 p，中心区间内两调和数的极部还相消。故只需证明最后一个下标 \(J=(i+1)p\) 的结果。取 \(u=pW_{m,J}/C_m\)，模 p 等于 \(W_{l,i+1}/C_l\)，由 Lucas 公式和 \(pH_k\equiv H_{\lfloor k/p\rfloor}\) 得到。由于 \(b_{l,k}\) 反对称且前半部为正，该比值非零。

对 \(s\ge1\) 有
\[
 (s+1)D_{s+1}=(2s+1)(1+X)D_s-s(1-X)^2D_{s-1}.
\]
事实上 F 满足同一递推，可从生成函数
\((1-2(1+X)t+(1-X)^2t^2)^{-1/2}\) 比较系数得到。代入上节积分恒等式，右侧与左侧的 D 多项式之差在 1 至少有 \(2s\) 阶零点，次数至多 s，故恒为零。

从 \(s=m\) 到 \(m+p-2\) 取 \(X^{J-1}\) 系数再乘 p。第一项的两个权重同余。若 \(s>m\)，末项的三个权重也同余。若 \(s=m\)，末项已有因子 p，且 \(p b_{m-1,k}\) 对同一块 \(ip\le k<(i+1)p\) 模 p 恒定，因为 \(\binom{p-1}r^2\equiv1\)。中心块还满足 \(p b_{m-1,k}\equiv0\bmod p^2\)，因为两调和数的整块数相同，余项满足 \(H_{p-1-r}\equiv H_r\bmod p\)。故末项消失。剩下的递推恰为
\((s+1)C_{s+1}=2(2s+1)C_s\)，且 \(s+1\) 是单位，归纳即得。
## 后果

令 \(n=N+o(N),\ a=rN+o(N)\) 一致成立，\(r\ge0\) 固定。若整数权重 \(\lambda_{n,a}\) 消掉全部对数项，且 \(M=\sum\lambda_{n,a}C_n\ne0\)，则
\[
 \liminf\frac{\log |M|}N\ge3+\log 2,\qquad
 \liminf\frac{\log\sum|\lambda_{n,a}|}N\ge3-\log2.
\]
这里取沿着有此种关系的任意无穷子列的下极限。

对固定 l，在 \(N/(l+1)<p<N/l\) 内先从两端各去掉 \(\epsilon N\)。取 \(i=\lfloor l/2\rfloor\)。区间
\((a+ip+n-lp,a+(i+1)p]\) 的共同部分长度至少为常数倍 N，其中心至少为 \(rN+N/2+o(N)\)。故其中可选素数 \(q>\max(n+a)/2\)，即使 \(r=0\) 也可取上半段。对数中 q 的倍数只出现 q，故
\(\sum\lambda_{n,a} W_{n,q-a}=0\)。上节推出 \(p^e\mid M\)。另外 \(N+\epsilon N<p<2N-\epsilon N\) 中各素数都整除每个 \(C_n\)。对有限多段先用素数定理，再让 \(\epsilon\) 趋零和段数趋于无穷，得到
\[
 1+\sum_{l\ge1}(2+\mathbf1_{l\ {\rm odd}})(1/l-1/(l+1))=3+\log2.
\]
最后用 \(C_n\le4^n\)。这个下界对单阶重现旧结果，并允许阶数变化。它排除了这一范围内用次指数大小的整数权重保留非零的 \(\gamma\) 系数。它没有控制大权重的符号抵消或约分。

[精确核查](verify_gamma_cm_mixedplateau.py) 覆盖 187653 个同余及 \(1\le n\le50\) 的截断系数。
## 同号情形直接控制积分

令 \(t=xy,\ u=(1-x)(1-y)\)，若 \(P(t,u)=\sum\lambda_{n,a}t^au^n\) 在该像集上同号，则在前述条件下
\[
 \liminf N^{-1}\log\left|\sum\lambda_{n,a}I_{n,a}\right|
 \ge 3-\log2-2[(1+r)\log(1+r)-r\log r].
\]
仍要求 \(M\ne0\)，约定 \(0\log0=0\)。

写 \(P=t^{a_0}u^{n_0}Q\)，其中下标是各自最小值，Q 的两个次数均为 \(o(N)\)。任给正 \(\epsilon\)，函数 \(t^r u\) 在 \(x=y=r/(1+r)\) 处达到上确界。取靠近该点且 \(0<x<y<1\) 的一点，此处变换的雅可比非零。可取固定小闭矩形 J 在像的内部，使 \(\log(t^r u)\) 与上确界的对数相差小于 \(\epsilon\)。在此矩形积分，变换后的密度有固定正下界。

对矩形上一元 d 次多项式，将区间等分为 d+1 段，在每段中间一半选绝对值不超过该段平均绝对值两倍的点。插值节点间距至少为区间长度除以 \(2(d+1)\)，拉格朗日基多项式的分母绝对值至少为该间距的 d 次方乘 \(j!(d-j)!\)。分子各系数至多指数增长。于是任一系数至多为绝对值积分的 \(\exp(O_J(d+1))\) 倍。对两个变量依次应用，得 \(\int_J|Q|\ge e^{-o(N)}\sum|\lambda_{n,a}|\)。同号保证矩形外不抵消。令 \(\epsilon\to0\) 即得。

所以乘以 \(\mathrm{lcm}(1,\ldots,\max(n+a))\) 后下指数至少为
\(4-\log2+r-2[(1+r)\log(1+r)-r\log r]\)。
它在 \(r=1/(\sqrt e-1)\) 取得最小值
\(4-\log2+2\log(1-e^{-1/2})>1.44\)。结论不涉及约分后的形式。
## 固定调和数上界，阶数相差正比例

固定 \(1<c<2\)，取 \(B=N+\lfloor cN\rfloor\)，考虑
\[
 J=\sum_{N\le n\le cN}\lambda_n I_{n,B-n},\quad
 f(v)=\sum_n\lambda_n v^n,\quad M=\sum_n\lambda_n C_n .
\]
设权重为整数且全部对数项相消。定义
\[
 E(c)=2-c+\sum_{l\ge1}(2+\mathbf1_{l\ {\rm odd}})(1/l-c/(l+1))_+ .
\]
和式只有有限个非零项。若 \(M\ne0\)，则
\(\liminf N^{-1}\log|M|\ge E(c)\)。

事实上 \(cN<p<2N\) 的素数都整除各中心二项式。再取
\(cN/(l+1)<p<N/l\)，离左端至少 \(\epsilon N\)。此时每个 n 都有同一个商 l。令 \(i=\lfloor l/2\rfloor\)。若素数 q 满足
\[
 B-(l-i)p<q\le B-\lfloor cN\rfloor+(i+1)p,
\]
则 \(j=q-B+n\) 总在跨阶同余的适用区间。可选区间长度至少 \((l+1)\epsilon N\)。其右端大于 \(B/2\) 至少一个固定正比例的 N，因为 \((i+1)/(l+1)\ge1/2\)。由素数定理可选 \(q>B/2\)，其对数行直接迫使 \(p^{2+\mathbf1_{l\ {\rm odd}}}\mid M\)。令 \(\epsilon\) 趋零即得。

若 f 在正半轴非负且不恒零，则
\[
 M=\int_0^4 f(v)\frac{dv}{\pi\sqrt{v(4-v)}}>0.
\]
代入 \(v=2+2\cos\theta\) 取常数项即可验证。此时有
\[
 \liminf N^{-1}\log(\mathrm{lcm}(1,\ldots,B)J)
 \ge E(c)-(1+c)(\log9-1).
\]
变换 \(x=1/(1+s),\ y=1/(1+v/s)\)，写 \(t=xy\)，则 \(dx\,dy=t^2ds\,dv/s\)，被积式的分子为 \(t^B f(v)\)。对 \(0<v<4\)，取 \(\sqrt v\le s\le (1+1/B)\sqrt v\)。有 \(1/t=1+v+s+v/s\le9+2/B^2\)。分母 \((1-t)(-\log t)\) 有固定上界，故
\[
 J\gg B^{-1}9^{-B}\int_0^4 f(v)\,dv.
\]
设 \(U=\max_{[0,4]} f\)。由 Markov 多项式不等式，\(|f'|\le B^2 U/2\)，于是积分至少 \(U/(2B^2)\)，且 \(U\ge M\)。结合素数定理得证。非正情形可整体反号。

例如 \(c=11/10\) 时 \(E=2.8456746\ldots\)，清分母后下指数大于 0.331。即使放弃同号，\(c=13/10\) 时仍有 \(E(c)-c\log4>0.106\)，故次指数大小的整数权重必使 M 消失。




