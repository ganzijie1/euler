# 从变号点到 Binet 积分密度的指数值

设 \(x_j>0>y_j\) 为[变号点二次式](gamma_mixed_root_zh.md)的两个根，均按原变量 \(x\) 计。以下采用[平方类分离草稿](gamma_mixed_all_fields_zh.md)，并以 [OpenAI 预印本中的 Schanuel 结论](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 为前提。对每个固定 \(h\)，所有充分靠后的长度 \(h\) 的区间中，以下 \(2h\) 个数在 \(\mathbb Q(\gamma,\pi,e^\pi)\) 上代数独立：
\[
 \frac{1}{\exp(2\pi\sqrt{x_j})-1},\qquad
 \frac{1}{\exp(2\pi i\sqrt{-y_j})-1}.
\]
这里第二种密度取复平方根的正虚支。

## 输入的线性秩

在一个平方类独立的下标集中，对任意指定的 \(j\)，存在固定 \(\mathbb Q(\gamma)\) 的自同构交换 \(x_j,y_j\)，固定其余各对根。将其延至代数闭包。若实数 \(1,\sqrt{x_j}\)（下标遍历所选集合）有一个有理线性关系，指定下标对应的平方根被送到纯虚数，其余仍为实数。故这一项的系数为零。同理可处理 \(1,\sqrt{-y_j}\)。因此 \(i\pi,\pi,2\pi\sqrt{x_j},2\pi i\sqrt{-y_j}\) 的有理线性秩为 \(2h+2\)。

## 超越次数

令 \(E=\mathbb Q(\gamma,\pi,e^\pi)\)。所有输入均在 \(E\) 上代数，前两个指数为 \(-1,e^\pi\)。由 Schanuel，密度值在 \(E\) 上的超越次数至少为
\(2h+2-\operatorname{trdeg}_{\mathbb Q}E\)。若 \(\gamma\) 代数，这已给出结论。

若 \(\gamma\) 超越，平方类证明对某个起点之后的任意有限下标集同时有效。因此在整条尾部上，任何有限组完整根对的超越次数亏损至多为 1。若存在一组有限下标给出亏损 1，则删去该组后，任何剩余有限组都不能再有亏损，否则并集至少亏损 2。由此得到结论。

## 与原问题的距离

这个独立性在 \(\gamma\) 有理时同样成立。积分 \(I_0=0\) 只说明变号点两边的正负贡献相抵，未给出这些密度点值之间的代数关系。要用上述独立性否定有理性，需要一条由有理性额外强制的点值关系。

## 用两个对数精确区分有理性

记 \(\mathcal L=\operatorname{span}_{\mathbb Q}\{\log p:p\text{ 为素数}\}\)，\(E_0=\overline{\mathbb Q}(\log p:p\text{ 为素数})\)，并令
\[
 A_k=-x_ky_k,\quad u_k=\log x_k,\quad v_k=\log(-y_k).
\]
对充分大的 \(k\)，在上述 Schanuel 前提下，
\[
 \operatorname{trdeg}_{E_0} E_0(u_k,v_k)
 =\dim_{\mathbb Q}\langle u_k,v_k\rangle\bmod\mathcal L
 =\begin{cases}1&\gamma\in\mathbb Q,\\2&\gamma\notin\mathbb Q.\end{cases}
\]
中间的维数等式分情况证明，右侧的线性秩判别本身不需要 Schanuel。

由单次交换根的自同构，若 \(x_k^a(-y_k)^b\in\mathbb Q_{>0}\) 且 \(a,b\) 是整数，则比较交换前后的绝对值得 \(a=b\)，因为两根模长不同。故只需判断 \(A_k\) 的非零整数次幂是否为有理数。令
\[
 D=g_n-2g_{2n}+g_{4n},\qquad
 q_k=(1+k)g_n-kg_{2n}-(16+12k)D/9.
\]
由根的乘积
\[
 A_k=-36n^4(\gamma-q_k)/D .
\]
若 \(\gamma\) 有理则 \(A_k\) 有理。若 \(\gamma\) 是代数无理数，选一个与它不同的共轭 \(\gamma'\)，因 \(q_k\to\gamma\)，有 \(|(\gamma'-q_k)/(\gamma-q_k)|\to\infty\)，故 \(A_k\) 的任何非零整数次幂都不是有理数。超越情形显然。对代数的 \(\gamma\)，两根代数，用 Schanuel 处理这些对数和任意有限多个素数对数即得超越次数。

若 \(\gamma\) 超越，\(q_k\) 最终两两不同。事实上变号点展开给出
\(\gamma-q_k\sim k/(512n^4)\)。而任意有限个充分大下标都可以单独交换根。故任何整数幂的乘积若有理，则每对根的指数必须相同，进而得到若干互异一次式 \(\gamma-q_k\) 的幂积为有理数，这只允许全零指数。对这样的 \(d\) 对根，连同任意有限多个素数对数应用 Schanuel，指数值在 \(\mathbb Q(\gamma)\) 上代数，故在 \(E_0\) 上的超越次数至少为 \(2d-1\)。两对不同下标若各自均亏损 1，则合在一起亏损至少 2，矛盾。故充分大下标逐对满秩。

困难仍在证明两对数之和不属于 \(\mathcal L\)。单独交换两个根会固定这个和。

## 有理性下的对数支撑

若 \(\gamma\) 有理，\(u_k+v_k=\log A_k\) 对素数对数的有理系数就是整数 \(v_p(A_k)\)。[变号点参数](gamma_mixed_root_zh.md)的分母下界和 \(A_k=-n^4(64+48k+36t_*)\) 给出
\[
 (2-o(1))n\le\log\operatorname{den} A_k\le(4+o(1))n.
\]
乘 \(36n^4\) 及加整数只损失对数高度 \(O(k)\)。又 \(A_k\sim(3/2)kn^2\)，故
\(\sum_p |v_p(A_k)|\log p\ge(4-o(1))n\)。

但对任意固定 \(0<\delta<1\)，充分大时所有 \(\delta n<p<4n\) 的素数处系数均为零。事实上取
\(a=H_{\lfloor n/p\rfloor},b=H_{\lfloor2n/p\rfloor},c=H_{\lfloor4n/p\rfloor}\)，
则 \(a-2b+c\ne0\)。若 \(\lfloor2n/p\rfloor=2r,\ r=\lfloor n/p\rfloor\)，且 \(r>0\)，则由 \(H_{2r}-H_r\) 严格递增，\(c-b>b-a\)。若 \(\lfloor2n/p\rfloor=2r+1\)，则由 \(H_{2r+1}-H_r\) 严格递减，有 \(c-b<b-a\)。余下的 \(a=b=0\) 时 \(c=1\)。
因此 \(64+48k+36t_*\) 模 \(p\) 等于
\[
 64+48k+36\frac{k(b-a)-a}{a-2b+c}.
\]
其中 \(k\) 的系数非零，因为 \(4(c-b)>b-a\)，用到 \(c-b\ge1/2,\ b-a\le1\)。只有有限多种 \(a,b,c\)，故分子和分母最终都不被 \(p\) 整除。以上没有排除系数全部集中在较小素数和超过 \(4n\) 的素数上。

## 缩小素数范围和二进赋值

前述零系数区间可扩展到
\[
 8n/\log n<p<4n .
\]
此时 \(a,b,c\) 的公共分母可取 \(\operatorname{lcm}(1,\ldots,\lfloor(\log n)/2\rfloor)=n^{1/2+o(1)}\)。分母乘上 \(a-2b+c\) 及
\((64+48k)(a-2b+c)+36(k(b-a)-a)\) 后的两个整数绝对值至多 \(n^{1/2+o(1)}\)，都小于 \(p\)。后一个数非零，因为 \(k\) 的系数为 \(12[4(c-b)-(b-a)]\ge12\)，而常数项为 \(O(1+\log\log n)\)。

若 \(\gamma\) 有理，则对充分大 \(k\) 还精确有
\[
 v_2(A_k)=4k+3+v_2(10+3k).
\]
确实 \(U_j=2^{j+1}g_{2^j}\) 是二进单位，\(U_{j+1}-U_j\) 被 \(2^{j+2}\) 整除，由调和数按奇偶拆分即得。故 \(8nD=4U_k-4U_{k+1}+U_{k+2}\) 为单位。又
\[
 (64+48k+36t_*)D
 =(28+12k)g_n-(128+60k)g_{2n}+(64+48k)g_{4n}+36\gamma .
\]
右边乘 \(8n\) 后与 \(-8(10+3k)U_k\) 的差有赋值至少 \(k-O_\gamma(1)\)，大于主项的 \(O(\log k)\)。这就确定了二进赋值。
