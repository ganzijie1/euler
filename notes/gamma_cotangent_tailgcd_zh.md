# 二项式尾和的公因子与错位截断的超指数代价

设 \(S(n,a)=\sum_{i=a}^n\binom ni\)，其中 \(1\le a\le n\)。以下估计只涉及整数，适用于[两个 Euler 截断](gamma_cotangent_split_zh.md)。

## 公因子估计

当 \(n\to\infty\)，一致地有
\[
 \log\gcd(S(n,a),\binom na)=o(n).
\]
取任意固定 \(\epsilon>0\)。大于 \(\epsilon n\) 的素数 \(p\)，写 \(n=mp+r,\ a=jp+s\)，余数在 \([0,p)\)。若 \(p\mid\binom na\)，则 \(s>r\)，由二项式分块
\[
 S(n,a)\equiv 2^r\sum_{\ell=j+1}^m\binom m\ell\pmod p .
\]
因 \(j<m\) 且 \(m\le1/\epsilon\)，右边充分大时非零。小素数对公因子对数的贡献至多 \(\pi(\epsilon n)\log n\)，因为每个 \(p\) 的二项式赋值至多 \(\lfloor\log_p n\rfloor\)。令 \(\epsilon\to0\) 即得。

进一步，若 \(1\le k=o(n)\)，下标合法，则
\[
 \log\gcd(S(n,a),S(n,a+k))=o(n),\qquad
 \log\gcd(S(n,a),S(n-k,a))=o(n).
\]
第一式用两尾和之差，除以 \(\binom na\) 得
\[
 \sum_{j=0}^{k-1}\frac{\binom{n-a}j}{\binom{a+j}j}.
\]
第二式将 \(S(n,a)-2^k S(n-k,a)\) 除以同一个二项式，由 Pascal 递推得
\[
 \sum_{j=1}^k 2^{j-1}\frac{a}{j}
 \frac{\binom{n-a}{j-1}}{\binom nj}.
\]
两式均为正，且约分后分子至多 \(\exp(o(n))\)。确实，令 \(M_k=\operatorname{lcm}(1,\ldots,k)\)，两式分别可用 \(\binom{a+k}k M_k\) 和 \(\binom nk M_k^2\) 作公分母。由
\(\binom nk\binom kj=\binom nj\binom{n-j}{k-j}\)
及
\(\binom{a+k}k\binom kj=\binom{a+j}j\binom{a+k}{k-j}\)
和 \(\binom kj\mid M_k\) 得此断言。再用 \(\log M_k=O(k)\) 及 \(\log\binom nj=O(k\log(en/k))\) 即可。将差乘公分母，再用首个公因子估计，得证。

## 两截断相差一项也有代价

令 \(L=2D,\ (1+\delta)D\le H<L\)，固定 \(\delta>0\)。若[错位截断](gamma_cotangent_split_zh.md)消去全部对数，\(P\) 为整数值多项式，\(A\ne0\)，则
\[
 \frac{\log|2A|}{D}\longrightarrow+\infty .
\]
此处甚至不要求 \(2A\) 为整数。它是分母为二的幂的有理数，由 \(\mathcal E(P)=E_{D+1}[P]\) 知 \(2^D(2A)\) 为整数。

取子列 \(H/D\to h\in[1+\delta,2]\)，固定 \(1<x<h\)，取任意固定个数 \(m\) 的相异素数 \(q_i=xD+o(D)\)，由素数定理可取。每个素数只在本身出现，于是
\[
 P(q_i)=(2A)\frac{2^{L-H} S(H,q_i)}{S(L,q_i)} .
\]
记右边分式约分后的分母为 \(N_i\)，则 \(N_i\mid2^D(2A)\)。各 \(N_i\) 的两两公因子对数为 \(o(D)\)，由第一种短差估计可知。

若 \(h<2\)，写 \(F(y)=y\log y-x\log x-(y-x)\log(y-x)\)。因 \(q_i>L/2\)，各尾和夹在首项与首项的 \(L+1\) 倍之间，故
\[
 \log N_i\ge D(F(2)-F(h)-(2-h)\log2+o(1)).
\]
括号内的极限严格为正，因为 \(F'(y)=\log(y/(y-x))>\log2\)。若 \(h=2\)，由第二种短差估计及 \(1\le L-H=o(D)\)，得 \(\log N_i=(F(2)+o(1))D\)。

因此存在与 \(m\) 无关的 \(c>0\)，使
\[
 \log|2A|+D\log2\ge\log\operatorname{lcm}_i N_i
 \ge\sum_i\log N_i-\sum_{i<j}\log\gcd(N_i,N_j)
 \ge (mc+o(1))D.
\]
令 \(m\) 任意大即得结论。这个结论排除了主系数只有指数大小的构造，仍未限制所有带符号误差的相消。

## 定量加强

同样条件下，实际上
\[
 \log|2A|\gg_\delta D^{3/2}/\log D.
\]
只需在上面每条收敛子列上得到正的下界常数，若原断言不成立，沿归一化比值趋于零的子列取收敛子列便矛盾。取 \(x\) 附近的小固定区间，前文单个分母的估计由连续性在该区间一致成立。由素数定理并分成长度 \(\sqrt D\) 的小区间，其中必有一个含有 \(\gg\sqrt D/\log D\) 个素数。取其中 \(m=\lfloor c_0\sqrt D/\log D\rfloor\) 个。

先对每个分母改取
\[
 N'_i=N_i/\gcd(N_i,\binom L{q_i}).
\]
每项只损失 \(o(D)\) 的对数。对任一素数 \(p\)，选 \(v_p(N_i)\le v_p(N_j)\) 的一端作为差式基准。则 \(p^{v_p(N_i)}\) 整除两尾和之差。因此 \(p^{v_p(N'_i)}\) 整除以 \(\binom L{q_i}\) 为基准的差式约分后分子。若 \(q_i>q_j\)，反向求和的比值为
\(\binom{L}{q_i-j'}/\binom{L}{q_i}=\binom{q_i}{j'}/\binom{L-q_i+j'}{j'}\)，
同样适用短差界。因此 \(\gcd(N'_i,N'_j)\) 整除正反两种差式约分后分子之积。每对公因子的对数至多 \(O(\sqrt D\log D)\)。将 \(N'_i\) 代入最小公倍数下界，取 \(c_0\) 充分小即得结论。

[整数检验](../check_gamma_cotangent_tailgcd.py)验证 10660 组三元组的两个短差恒等式和公分母。对 \(D=800\)，\(H=1000,1200,1599,1600\)，全部 \(D<q\le H\) 对应的 \(N_q\) 的最小公倍数取二进制对数下整，依次为 45134、84748、127985、0。
