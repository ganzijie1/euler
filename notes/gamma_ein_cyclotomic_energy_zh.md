# 圆分重数的加权求和及首个非零 Taylor 系数

设 \(A\in\mathbb Z[Z]\) 非零，次数不超过 \(s\)，\(m=\operatorname{ord}_1 A\)。固定 \(0<a\le1/2\)，假设
\[
 m=s^{1-a+o(1)},\qquad D=\log((s+1)H(A))\le s^{1-2a+o(1)} .
\]
则以下推导给出
\[
 \log |A^{(m)}(1)/m!|=(a+o(1))m\log s .
\]
在[实指数模型](gamma_ein_rate_root_zh.md)的必要重数及抽屉原理高度下，取 \(a=0.49\)。此处将[仅用素数的下界](gamma_ein_division_zh.md)提高到与上界一致。

## 相邻圆分因子的贡献

令 \(k_n\) 为 \(\Phi_n\) 在 \(A\) 中的重数，\(k_1=m\)。固定 \(0<\delta<b<a\)，取顶点集合为所有不超过 \(s^b\)、素因子均不小于 \(s^\delta\) 的平方自由数，含 1。若 \(p\) 为素数且 \(n,np\) 都在集合中，就连一条边。写
\[
 x_p=\log p/\log s,\qquad f_n=\varphi(n)k_n/m,\quad \mu_n=1/\varphi(n).
\]
在顶点 \(n\)，对 \(A^{(k_n)}(\zeta_n)/k_n!\) 取范数，\(\zeta_n\) 为本原 \(n\) 次单位根。对每个共轭取对数再平均，上界是
\(D+k_n\log(es/k_n)\)，约定零次项为 0。下界由下列各项相加得到。
* 本身的导数因子给出 \(k_n(\log n-\sum_{p\mid n}\log p/(p-1))\)。
* 每个父点 \(n/p\) 给出 \(k_{n/p}\log p/(p-1)\)。
* 每个子点 \(np\) 给出 \(k_{np}\log p\)。

这些公式可从 \(\Phi_{np}(Z)=\Phi_n(Z^p)/\Phi_n(Z)\)（\(p\nmid n\)）直接得到。取 \(Z=\zeta_n\) 后用导数比，范数绝对值为 \(p^{\varphi(n)}\)。交换两多项式不改变结式的绝对值。对自身导数，用 \(\Phi_n(Z)=\prod_{d\mid n}(Z^{n/d}-1)^{\mu_{\rm Mob}(d)}\)，其中 \(d=1\) 的因子求导，\(d>1\) 时 \(1-\zeta_d\) 的范数由 \(\Phi_d(1)\) 给出，平方自由的合数 \(d\) 对应值为 1。剩余因子的非零整数范数均至少为 1。

乘以 \(\varphi(n)/(m\log s)\)，在 \(f_n\le1\) 时得到一致估计
\[
 \sum_{p\mid n} x_p f_{n/p}+
 \sum_{np\text{ 为子点}}\frac{x_p}{p-1}f_{np}
 \le a f_n+o(1).
\]
这里 \(\varphi(n)D/m=o(1)\)，\(\log\varphi(n)-\log n=o(1)\)，且 \(f_n\log(1/f_n)\) 有界。所有小量先固定 \(\delta,b\) 让 \(s\to\infty\)。
## 估计平方差

置 \(g_n=(1-f_n)_+\)，从而 \(g_1=0\)。给每条边赋权
\(c_{n,np}=\mu_n x_p/(p-1)=\mu_{np} x_p\)。
记 \(d_n=\sum_{l\sim n}c_{nl}/\mu_n\)，由素数定理
\[
 b-\delta-o(1)\le d_n\le b+o(1)
\]
一致成立。事实上父点总贡献为 \(\log n/\log s\)，子点总贡献为 \((b-\log n/\log s-\delta)_++o(1)\)，去掉已整除 \(n\) 的素数只损失 \(o(1)\)。用 \(\min(f_l,1)\) 替换邻点的 \(f_l\) 只会减小上节不等式的左边。于是当 \(g_n>0\) 时
\[
 \sum_{l\sim n}c_{nl}(g_n-g_l)\le \mu_n(a-b+\delta+o(1)).
\]

令 \(v_n\) 是 \(n\) 的最小素因子对应的 \(x_p\)，令 \(v_1=b\)。取
\(\chi_n=\log(v_n/\delta)/J,\ J=\log(b/\delta)\)。
将不等式乘 \(\chi_n^2 g_n\) 后求和。由
\[
 (u-v)(x^2u-y^2v)=(xu-yv)^2-uv(x-y)^2
\]
得到
\[
 \sum_{\{n,l\}}c_{nl}(\chi_n g_n-\chi_l g_l)^2
 \le(a-b+\delta+o(1))\sum_n\mu_n\chi_n^2
 +\sum_{\{n,l\}}c_{nl}(\chi_n-\chi_l)^2.
\]

对 \(\delta\le v\le b\)，有
\[
 \sum_{v_n\ge v}\mu_n\le
 \prod_{s^v\le p\le s^b}(1+1/(p-1))\ll b/v.
\]
这是素数倒数和的估计，固定 \(\delta,b\) 令 \(s\) 充分大时隐常数可取绝对常数。按 \(v_n\in[2^j\delta,2^{j+1}\delta)\) 分组得
\(\sum\mu_n\chi_n^2\ll b/(\delta J^2)\)，且 \(\sum\mu_n v_n\ll b(1+J)\)。对固定父点 \(n\)，只在 \(x_p<v_n\) 时截断函数改变。按素数定理，此处相应边的平方差之和至多
\[
 \frac{\mu_n}{J^2}\left(\int_\delta^{v_n}\log^2(v_n/t)\,dt+o(1)\right)
 \le\frac{\mu_n}{J^2}(2v_n+o(1)).
\]
误差在 \(v_n\in[\delta,b]\) 一致，由分部求和即可。取 \(b=a-\delta\)，先让 \(s\to\infty\)，上面总平方差的上极限为 \(O_a(1/J)\)。

## 回到 1 处

只保留连接 1 的边便有
\[
 \sum_{s^\delta\le p\le s^b}\frac{x_p}{p-1}\chi_p^2g_p^2
 \ll_a J^{-1}+o(1).
\]
固定 \(0<\epsilon<a/2\)，限制到 \(\epsilon\le x_p\le a-\epsilon\) 后，让 \(\delta\) 充分小就有 \(\chi_p\ge1/2\)。先取 \(s\) 的上极限再令 \(\delta\downarrow0\)，由 Cauchy–Schwarz 得到该段上
\(\sum x_p g_p/(p-1)=o(1)\)。
因此
\[
 \frac{\log|A^{(m)}(1)/m!|}{m\log s}
 \ge \sum_{\epsilon\le x_p\le a-\epsilon}\frac{x_p f_p}{p-1}
 \ge a-2\epsilon-o(1).
\]
第一步用到去掉 \((Z-1)^m\) 后仍有全部 \(\Phi_p^{k_p}\) 的整除性。令 \(\epsilon\downarrow0\)，上界由 \(D+\log\binom sm\) 得到。证毕。

这项推导只涉及整数多项式的重数与高度，尚未独立复核。它没有给出 \(\gamma\) 无理性。
