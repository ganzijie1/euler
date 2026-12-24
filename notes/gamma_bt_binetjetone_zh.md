# 质量一与端点降次

固定 \(\alpha>2,\ 1<\beta\le\alpha\)，取 \(0<\epsilon<\min(\alpha-2,\beta-1,1/4)\)。设 \(d\) 充分大且为偶数，\(N=\lceil d^\alpha\rceil,\ T=\lceil d^\beta\rceil\)。则存在支撑在 \([N,16N]\) 的整数权重，满足
\[
 \sum w_i=1,\qquad \sum w_i\log i=0,\qquad
 \sum w_i i^{-j}=0\quad(1\le j\le d),
\]
\[
 \log\sum|w_i|=O_{\alpha,\epsilon}(T),\qquad
 0<\left|\gamma-\sum w_i h_i\right|
 \le d^{(3-\alpha-\beta+\epsilon)d}e^{O_{\alpha,\epsilon}(d)} .
\]
这里 \(h_i=H_i-1/(2i)\)。下面只需要 \(\alpha+\beta>3+\epsilon\) 的情形，这在上述参数下自动满足。

## 限制小乘数后的整数可解性

沿用[质量一的整数权重](gamma_inverse_one_zh.md)的单点列与差列 \(e_{ax}-e_{b'x}\)，把乘数上界改为 \(H=\lfloor d^\epsilon\rfloor\)。原证明在此处用到的区间长度均为 \(\gg N/H\)，大于任意固定常数乘 \(d^2\)。

固定素数 \(p\)。对偶判据给出
\[
 \lambda_s+\sum_{j=1}^d v_j(a^{-j}-b'^{-j})x^{-j}\in\mathbb Z_p
\]
对每个允许的 \(x\) 成立。由原文倒数节点引理，全部 \(\lambda_s\) 及各个乘积系数均在 \(p\) 处整。当 \(p\le H\)，用 \((p,p-1)\) 即可得全部 \(v_j\) 整。

若 \(p>H\)，记 \(r\) 为 \(1,\ldots,H\) 在模 \(p\) 的乘法群中生成的子群阶。由[小乘数计数](gamma_inverse_mass_zh.md)，存在只依赖 \(\epsilon\) 的 \(c>0\)，使 \(r>d\) 或 \(r\ge cp\)。具体地，在 \(Y=\min(p-1,Cd)\) 以下取固定个数的不同素数的积 \(V\)，素数来自 \([Y^{(1-\epsilon/3)/l},Y^{1/l}]\)，其中固定整数 \(l>6/\epsilon\)。再乘 \(1\le t\le Y/V\)。所有因子均不大于 \(H\)。由素数倒数和估计 \(\sum_V1/V\gg_\epsilon1\)，且每个结果的重数有界，故得到 \(\gg_\epsilon Y\) 个剩余类，取 \(C\) 足够大即可。若 \(r\nmid j\)，沿相邻整数比求差即可得到 \(v_j\) 整。

只剩 \(r\mid j\) 且 \(cp\le r\le d\)。下面用更少的单位节点。取 \(u=\lfloor cp/3\rfloor\)，必要时先缩小 \(c\) 至小于 1。第 \(t\) 层选 \(up^t\) 个 \(x=p^t y\)，其中 \(y\) 从该区间起点起取连续的单位，到 \(d+1\) 个节点时停止。所用层有 \(p^t\ll_\epsilon d\)，故空间足够。每个 Lagrange 基多项式
\[
 L_x(Z)=\prod_{x'\ne x}\frac{x(1-x'Z)}{x-x'}
\]
的常数项均整，因为同层损失至多
\[
 \sum_{\nu\ge1}\left\lfloor\frac{up^t-1}{(p-1)p^{\nu-1}}\right\rfloor
 =\frac u{p-1}\sum_{i=1}^t(p^i-1)
 =\sum_{i<t}(t-i)up^i,
\]
正好由低层抵消。最多 \(u\) 个节点为单位，故 \([Z^j]L_x\) 赋值至少 \(j-u\)。取比例 \((2,1)\) 插值，得 \(v_p(v_j(2^{-j}-1))\ge j-u\)。而 \(v_p(2^j-1)\le j\log2/\log p<j-u\)，这就证明 \(v_j\) 整。

现在原文中用于检测质量的单点列仍有效，奇素数用 2 幂，二进用 3 幂。故有质量一整数解。原证明的核张成只用到固定对 \((2,1)\) 与其他对的交换，所需区间长度仍足够。

## 取整误差

用原文的小实解，其权重绝对值和为 \(e^{O_\alpha(d)}\)，绝对积分至多 \(e^{O_\alpha(d)}(d/N)^d\)。先把实际像为零的两类关系的系数取整。对每个比例块，剩下的变量是整数向量 \(z_i\) 加一个有 0 到 \(d\) 阶倒数矩全零的实向量 \(y_i\)。

取 \(F=\sum y_i i^{-d}x^i\)，则其在 1 处的 0 到 \(d\) 阶 Taylor 系数全为零。按[限高度取整](gamma_bt_binetjetheight_zh.md)取同一支撑区间内的整系数 \(G\)，保持这些零点。用 \(z_i+i^d[x^i]G\) 作新整数变量。对于比例块 \(s=(a,b')\)，记 \(g=\max(a,b')\)。其区间长度 \(\gg N/g\)。令 \(s_0=\lceil N/T\rceil\)，则 \(G-F\) 的系数绝对值和至多 \(e^{O(T)}\)，一致范数至多
\[
 e^{O_\alpha(d)}(s_0g^2d^2/N^2)^d .
\]
在总多项式 \(\sum w_i i^{-d}x^i\) 上，它引起的改变量为
\[
 a^{-d}(G-F)(x^a)-b'^{-d}(G-F)(x^{b'}).
\]
两倍率均至多 \((3/g)^d\)。用核积分估计并求和，误差至多
\[
 e^{O_{\alpha,\epsilon}(d)}(H d^3/(NT))^d .
\]
原实解的误差也被此式控制，因为 \(\beta\le\alpha\) 但若 \(\beta>2\)，需改用下面的降次实解。

## 大高度时的实解

当 \(\beta>2\)，取[实解降次](gamma_bt_binetbandjet_zh.md)中的 \(b=1\)，\(Y\asymp NT/d\)，按限高度证明的步长降次。单点 \(M\) 系数 \(M^{-d}\) 对应实际质量 1。原多项式块 \(F(x^2)-2^d F(x)\) 对应这里的实际变量 \(2^d i^d[x^i]F\)，它的形式对数及质量完全一致。降次后，实解总多项式的一致范数至多 \(e^{O_\alpha(d)}(d/(NT))^d\)，实际权重和至多 \(e^{O_\alpha(T)}\)。故所需绝对积分界仍成立。此实解也可用于全部 \(\beta\)。

最后加或不加前篇的单素数扰动，阶数取 \(\lfloor T/2\rfloor\)，保证至少一个误差非零。尚未证明相应调和值的最简分母足够小。
