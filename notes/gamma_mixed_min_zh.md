# 用奇偶性确定移动参数的唯一极小点

设 \(k,n\ge1\) 为整数，\(X=2^k,\ g_j=H_j-1/(2j)\)。将[移动参数](gamma_mixed_moving_zh.md)的范围扩大到所有正整数 \(n\)。令
\[
 B_n=2g_{2n}-g_n-g_{4n},\quad R_n=g_X-k(g_{2n}-g_n),\quad
 a_n=\frac43+\frac2{24n^2+24n+3},\quad F_n=R_n+ka_n B_n.
\]
下面的判据只需比较两个整数。写 \(m=2n+1\)，则
\[
 F_n<\gamma\quad\Longleftrightarrow\quad
 160m^4+280m^2-1005>60k4^k+6k.
\]
反向严格不等式也成立。令 \(j\) 为第一次满足右侧条件的下标。则 \((\gamma-R_n)/B_n\) 在 \(j\) 唯一取到最小值。

## 差分

令 \(b_x=\log x+\gamma-g_x,\ s_n=b_n-b_{2n}\)，则 \(B_n=s_n-s_{2n}\)。直接相减得
\[
 u_n=s_n-s_{n+1}=\frac1{4n(n+1)(2n+1)},\quad
 \delta_n=B_n-B_{n+1}=u_n-u_{2n}-u_{2n+1}=u_n/a_n.
\]
各尾项趋于零，故 \(B_n>0\)。令 \(E_n=a_nB_n-s_n\)，则
\[
 E_n=\sum_{l\ge n}(a_n-a_l)\delta_l>0,\quad
 F_n-\gamma=kE_n-b_X,\quad F_n-F_{n+1}=k(a_n-a_{n+1})B_{n+1}>0.
\]
又有
\[
 \frac{\gamma-R_{n+1}}{B_{n+1}}-\frac{\gamma-R_n}{B_n}
 =\frac{\delta_n(\gamma-F_n)}{B_n B_{n+1}}.
\]

## 余项证书

记 \(P(n)=(160m^4+280m^2-1005)/60\)。对 \(n\ge64,\ X\ge2\) 有
\[
 \left|\frac1{12E_n}-P(n)\right|<\frac1{120},\qquad
 \left|\frac1{12b_X}-X^2-\frac1{10}\right|<X^{-2}.
\]
验证方法见[精确有理数脚本](check_gamma_mixed_min.py)。由 Binet 积分
\(b_x=2\int_0^\infty t/((t^2+x^2)(e^{2\pi t}-1))\,dt\)
展开有限几何级数，\(b_x\) 的截断和 \(\sum_{i=1}^h B_{2i}^{\rm Bern}/(2i x^{2i})\) 在奇数阶给上界，偶数阶给下界。
在 \(E_n=(a_n-1)b_n-(2a_n-1)b_{2n}+a_nb_{4n}\) 中按符号代入五、六阶界。交叉相乘后平移到 \(n-64\)，各分子分母系数非负且常数项正。第二式同理用二、三阶界。

对 \(k\ge14\)，有 \(k/X^2<1/120\)。由于 \(60P(n)\) 为奇数，\(60kX^2+6k\) 为偶数，两侧除以 60 后的间距至少为 \(1/60\)，严格大于总误差。比较 \(1/(12E_n)\) 与 \(k/(12b_X)\) 即得结论。此时 \(j>64\)，小下标由单调性覆盖。对 \(1\le k\le13\)，脚本用 \(g_{16}-4\log2+b_{16}\) 夹住 \(\gamma\)，以 \(\log2=2\operatorname{arctanh}(1/3)\) 的前 26 项和几何尾界逐一检验 \(j\) 及存在时的 \(j-1\)。

## 对无理性问题的限制

有 \(j\sim(3k/128)^{1/4}\sqrt X\)。当 \(j>1\)，得到 \(F_j<\gamma<F_{j-1}\)，区间长
\[
 k(a_{j-1}-a_j)B_j\sim k/(128j^5).
\]
对 \(n=j,j-1\)，上述奇偶间距及趋零的误差还给出
\[
 |\gamma-F_n|=12b_X E_n\left|\frac1{12E_n}-\frac{k}{12b_X}\right|
 \gg (kX^4)^{-1}.
\]
对充分大的 \(k\)，每个 \(X/2<p<X\) 的素数均在 \(g_X\) 的分母中出现一次，且 \(4j<X/2\)。除去整除 \(a_n\) 分母的素数所损失的对数和为 \(O(\log X)\)。因此 \(\log\operatorname{den}(F_n)\ge(1/2-o(1))X\)。清分母后误差趋于无穷，不能由这两个端点直接推出无理性。

## 全部节点的一致估计

实际上令 \(M=\max(X,4n)\)，当 \(M\to\infty\) 时有
\[
 \log\operatorname{den}F_n=(1+o(1))M,\qquad
 \log\left(\operatorname{den}F_n\,|\gamma-F_n|\right)=(1+o(1))M.
\]
这里允许 \(k\) 固定而 \(n\) 增大。

上界来自分母整除 \(2(24n^2+24n+3)\operatorname{lcm}(1,\ldots,M)\)。下界固定 \(0<\epsilon<1\) 并取 \(\epsilon M<p\le M\)。剔除整除 \(4n(24n^2+24n+3)\) 的素数，写 \(w=\lfloor X/p\rfloor,\ v=\lfloor4n/p\rfloor\)，且 \(H_0=0\)。置
\[
 d=H_{\lfloor v/2\rfloor}-H_{\lfloor v/4\rfloor},\quad
 e=H_v-H_{\lfloor v/2\rfloor}.
\]
则 \(pF_n\equiv H_w-k[a_ne-(a_n-1)d]\pmod p\)。右边只有有限种 \((w,v)\)。当 \(v=0\) 有 \(w\ge1\)。当 \(v\ge1\) 时 \(4e>d\)，因为 \(e\ge1/2,\ d\le1\)，且 \(n\ge\epsilon M/4\)。所以括号趋向严格正数。若 \(w>0\)，则 \(X\ge\epsilon M\)，故 \(k\to\infty\)，若 \(w=0\) 则直接可判其非零。各个实际出现的有理数均非零且分子绝对值至多 \(O_\epsilon(M^2\log M)\)。剔除这些分子的素因子仅损失 \(O_\epsilon(\log M)\) 的对数和。余下素数均在分母中出现。由素数定理再令 \(\epsilon\downarrow0\) 即得第一式。

对固定 \(k\)，由严格单调性及不等于 \(\gamma\)，误差绝对值在首次跨越处的相邻下标之一最小，若 \(j=1\) 则在首项最小。前节下界于是给出所有 \(k,n\) 上 \(|\gamma-F_n|\gg 1/(kX^4)\)，上界为 \(O(k)\)。这就证明第二式。即使每次都自由挑选 \(n\)，清分母后的误差仍按同一个指数率增长。

也可把分母的估计加强为
\[
 \log\operatorname{den}F_n=\psi(M)+O(M^{2/3}),\qquad
 \psi(M)=\log\operatorname{lcm}(1,\ldots,M).
\]
取 \(p>M^{2/3}\)。随 \(p\) 递减，两个整数商 \(w,v\) 同时单调不减，故至多出现 \(2M^{1/3}+1\) 组。若 \(v\ge1\)，则 \(n>M^{2/3}/4\)，括号至少为 \(1-a_n/2=1/3-o(1)\)。若同时 \(w\ge1\)，则 \(w\le X^{1/3}\) 且 \(H_w/k\le1/k+(\log 2)/3<1/3-o(1)\) 对充分大的 \(M\) 成立。其余两种情形与前面相同。每组清分母后整数的绝对值对数为 \(O(M^{1/3}+\log M)\)，故例外素数对数和为 \(O(M^{2/3})\)。小素数及高次素数幂合计也在该界内。
