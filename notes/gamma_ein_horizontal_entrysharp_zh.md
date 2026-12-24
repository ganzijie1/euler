# 矩阵指数首项误差的等价式

在[首项逼近](gamma_ein_horizontal_entry_zh.md)中令 \(C=\binom{2n}n,\ L=\log n\)。有
\[
 \frac{(e^{B_n})_{00}}{ne^\gamma}-1
 =\frac{1+O(1/L)}{2nLC}.
\]
以下全部矩阵使用未加权基。记 \(t=1-z,\ 0\le z\le1\)。

## 左行估计

令 \(b_i(t)=g_t(n)(-1)^i(t)_i/i!\)，即将 \(\binom{x-n}i\) 作用以 \(f(x)\mapsto g_t(x)f(x-t)\) 后在 n 的值。该算子族的生成元为 \(\psi(x+1)+\gamma-\partial_x\)。对前 n 项构成的行 b 有
\[
 b'=bM+d,\qquad
 d_i=\sum_{k\ge n} b_k M_{ki},
\]
其中 M 的下三角公式延伸到任意 \(k>i\)。可直接对 \(f(x)=\binom{x-n}i\) 验证。把 \((\psi(x+1)+\gamma)f(x)\) 用 Newton 展开后代入 \(x=n-t\)，系数为前文下三角各项。该展开来自
\(\int_0^1(1-y^x)/(1-y)dy\)，先提出 \(\binom{x-n}i\)，再把 \(y^{x-n-i}\) 按 \(1-y\) 展开，其余因子 \(y^{n+i}\) 使积分绝对收敛。

有 \(|b_k|\ll n^t k^{t-1}\) 对 \(k\ge n\) 一致成立。下三角乘积在 i 到 n 之间的每步至多 \(1/2\)，超过 n 后由前文的幂衰减估计或相邻比求和控制。具体地，\(P_k=1/\binom{n+k}k\) 满足 \(\sum_{k\ge n} P_k/P_n=2n/(n-1)\)，用 Beta 积分即可验证。故
\[
 |d_i|\ll n^{2t-1} 2^{-(n-i)}.
\]
取行范数 \(\sum_{i<n}|v_i|(3/2)^{n-1-i}\)。右乘 \(M-LI\) 的算子范数一致有界，上三角步长 s 得因子 \((2/3)^s\)，下三角得 \((3/4)^s\)。由常数变易公式，
\[
 \|e_0^\top e^{tM}-b(t)\|\ll n^{2t-1}.
\]

## 积分的主项

用前文的 r 写出相对误差
\[
 -\int_0^1 (e_0^\top e^{tM})r(z)\,\frac{dz}{ne^\gamma}.
\]
对 \(k=n+j,\ 0<z<1\) 写
\[
 a_k(z)=(-1)^{k-1} e^{\gamma z}z
 \frac{\Gamma(n+1)\Gamma(k-z)}
 {\Gamma(1-z)\Gamma(n+1-z+k)}.
\]
故 \(a_k\) 的绝对值与 \(a_n\) 的绝对值之比为
\(p_j=(n-z)_j/(2n+1-z)_j\)。由 Beta 积分
\(\sum p_j=(2n-z)/n\)，\(\sum j p_j=O(1)\) 一致成立。又
\[
 |a_n|=\frac{e^{\gamma z}z2^z}{n C\Gamma(1-z)}(1+O(1/n)).
\]
代回 r 后，\(|r_i|\le 2|a_n|/(n-i)\)。所以用 b 替换指数左行的相对误差贡献绝对值至多
\[
 O\left(C^{-1}n^{-1}\int_0^1 z n^{-2z}\,dz\right)
 =O(1/(nCL^2)).
\]

在 \(-b r\) 中全部项同号为正。对 \(0\le z\le1/2\) 有
\[
 \sum_{i<n}\frac{(1-z)_i}{i!(n+j-i)}
 =\frac{n^{-z}}{\Gamma(1-z)}
 (L+O(1+j)).
\]
确实，\(i<n/2\) 的和为 \(O(n^{-z})\)，其余指标用
\((1-z)_i/i!=n^{-z}(1+O((n-i)/n))/\Gamma(1-z)\)，再求调和和。当 \(1/2\le z\le1\) 时由单调性用 \(z=1/2\) 的上界即可。用 \(g_t(n)=e^{\gamma t} n^t(1+O(1/n))\)，后一段贡献为 \(O(L/(n^2 C))\)，前一段主项为
\[
 \frac1{n C}\int_0^{1/2}
 z e^{-2Lz}\frac{2^z}{\Gamma(1-z)^2}
 (2L+O(1))\,dz.
\]
在 0 处光滑因子为 1，积分为 \(1/(2L)+O(L^{-2})\)，得到结论。

[区间核验](check_gamma_ein_horizontal_entry.py)对 n 为 4、8、16、32、64、96 计算了相对误差。全部为正，n 为 96 时落在 \((2.764236,2.764238)\times10^{-60}\) 内。
