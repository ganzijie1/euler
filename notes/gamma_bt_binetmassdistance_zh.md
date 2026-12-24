# 连续整数节点可以容纳指数大的欧拉常数系数

沿用[实距离比较](gamma_bt_binetdistance_zh.md)，把质量条件改为 \(\sum w_i=b\)，对应最小绝对积分记为 \(F_N(b,y)\)。存在固定正数 \(c,c_0,c_1,C\)，使充分大偶数 \(N\) 时，对
\[
 b\in\mathbb Z,\quad |b|\le e^{cN},\qquad y\in J_N^{-1}\mathbb Z,\quad |b\gamma-y|\le 1
\]
一致有
\[
 |b\gamma-y|\le F_N(b,y)\le
 (1+e^{-c\sqrt N})|b\gamma-y|+e^{-c\sqrt N\log N}.
\]
这里 \(J_N=\operatorname{lcm}(1,\ldots,N-1)\)，整数权重支撑在 \([c_1N,N]\)，高度 \(\sum|w_i|\le e^{CN}\)，对数和为零，前 \(d=2\lfloor c_0\sqrt N/2\rfloor\) 阶倒数矩为零，且 \(A(w)=\sum_iw_i(H_i-1/(2i))=y\)。

## 初始列及伸缩

由[二次区间构造](gamma_bt_binetjetsquare_zh.md)取 \(\epsilon=1/8,\ \beta=7/4\)，得到质量一的整数列 \(v\)，对数和及前 \(d\) 阶倒数矩全零，\(\log\|v\|_1=o(N)\)。取 \(c_0\) 充分小使其支撑在 \([M,16M]\subset[1,N/4]\)，其中 \(M=\lceil C_\epsilon d^2\rceil\asymp N\)。

令 \(S\) 把下标加倍，允许临时使用无穷远节点，其倒数为零，核为零。取
\[
 \mu=b\sum_{l=0}^{N-1}(S^lv-\delta_\infty).
\]
它的质量与前 \(d\) 阶倒数矩均为零，且 \(bv+(S-1)\mu=bS^Nv\)。右端的绝对积分至多 \(O(|b|\|v\|_1 4^{-N}/M^2)\)。无穷远节点只参与插值，未对它取对数。

## 把虚拟节点移到有限区间

令 \(a=\lceil M/4\rceil,\ L=\lfloor M/8\rfloor\)。在变量 \(u=1/n\) 上，取节点 \(u_i=1/i,\ a\le i<a+L\)，相应 Lagrange 基为 \(\ell_i\)。将 \(\mu\) 中每个节点替换成权重 \(\ell_i(u)\) 得实列 \(x\)。因 \(L>d\)，质量和前 \(d\) 阶倒数矩仍全零。于是 \((S-1)x\) 的对数和也为零。由 \(0\le u\le1/M\)，
\[
 |\ell_i(u)|\le\prod_{j\ne i}\frac{i}{|j-i|}
 =\frac{i^{L-1}}{(i-a)!(a+L-1-i)!}\le e^{O(N)}.
\]
对 \(f_t(u)=(1-\mathrm i tu)^{-1}\)，直接通分得
\[
 f_t(u)-\sum_i\ell_i(u)f_t(u_i)
 =\frac{1}{1-\mathrm i tu}
 \prod_i\frac{\mathrm i t(u-u_i)}{1-\mathrm i tu_i}.
\]
模至多 \((t/a)^L\)。Binet 核为 \(1-\Re f_t\)，加倍下标对应 \(t\mapsto t/2\)。所以替换给绝对积分带来的增量至多
\[
 2N|b|(\|v\|_1+1)a^{-L}
 \frac{2(L-1)!\zeta(L)}{(2\pi)^L}.
\]
因 \(L/a\to1/2\)，缩小 \(c\) 后两项误差之和为 \(e^{-\Omega(N)}\)。

## 与质量大小无关的取整代价

对 \(P(X)=\sum_i x_i i^{-d}X^i\)，在 1 处的前 \(d\) 阶导数及函数值均为零。由[端点取整](gamma_bt_binetjetheight_zh.md)取步长 1，得同支撑区间、同零点重数下界的整系数 \(G\)。记 \(R=G-P\)，则
\[
 \|R\|_{[0,1]}\le e^{O(d)}(d^2/N^2)^d,\qquad
 \sum_i|[X^i]R|\le e^{O(N)}.
\]
取 \(x'_i=i^d[X^i]G\)，其质量和前 \(d\) 阶倒数矩仍为零。写 \(r_i=[X^i]R\)。将 \(i^d/(i-\mathrm i t)\) 作多项式除法，次数至多 \(d-1\) 的项因零矩消失，故
\[
 \left|\sum_i i^d r_i\frac{t^2}{i^2+t^2}\right|
 \le t^{d+1}\left|\int_0^1 R(s)s^{-\mathrm i t}\frac{ds}{s}\right|.
\]
由 \(R(0)=0\) 和 Markov 不等式，右端至多 \(O(N^2)t^{d+1}\|R\|_{[0,1]}\)。伸缩项同理。积分后取整代价为
\[
 e^{O(d)}(d^3/N^2)^d=e^{-\Omega(\sqrt N\log N)}.
\]
由此 \(w^0=bv+(S-1)x'\) 满足除指定输出外的条件，高度至多 \(e^{O(N)}\)。其支撑上限为 \(N/4\)，故 \(A(w^0)\in J_N^{-1}\mathbb Z\)。最后对 \(y-A(w^0)\) 应用[有理修正](gamma_bt_binetrepairphase_zh.md)的 \(\delta=0\) 情形。下界由 Binet 公式直接得到。

## 对整数输出的后果

取 \(B=\lfloor e^{cN}\rfloor\)，由抽屉原理有 \(1\le b\le B\) 和整数 \(p\) 满足 \(|b\gamma-p|\le1/B\)。故可同时指定整数输出、非零质量，并达到 \(F_N(b,p)\le e^{-c'\sqrt N\log N}\)。该推论允许有符号积分恰好为零。若 \(\gamma=u/v\)，则全部足够小的整数输出解都投影到直线 \((b,p)=k(v,u)\)，而本构造会实现这条直线上范围内的每个点。
