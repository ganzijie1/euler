# 两列最小高度的相邻项判据

令 \(D_n,\delta_n,a_n,d_n\) 如[两列高度](gamma_bt_twoheight_zh.md)，取
\[
 Z_n=\delta_n D_n,\qquad E_n=\gamma-S(n),\qquad \eta_n=E_{2n}/\delta_n.
\]
则 \(\gamma\) 无理当且仅当 \(Z_{n+1}<Z_n\) 对无穷多个 \(n\) 成立。这里每个 \(Z_n\) 均可用纯有理运算给出。

若 \(\gamma\) 无理，正数 \(Z_n\) 趋零，结论成立。反之设 \(\gamma=a/b\) 既约。对任意输出有
\[
 B\gamma-A=(\delta_n+E_{2n})u+E_{2n}v.
\]
两组无关整数输出至少有一组左端绝对值不小于 \(1/b\)，故
\[
 Z_n\ge \frac1{b(1+2\eta_n)}.
\]
取 \(aB-bA=1\) 的解，其中 \(B\) 是对应剩余类中不超过 \(2/[b(\delta_n+2E_{2n})]\) 的最大整数。若暂允许实数 \(B\) 达到这个端点，则 \(u=v=1/[b(\delta_n+2E_{2n})]\)。将 \(B\) 减少 \(s\in[0,b)\) 后，\(u\) 增加 \(\eta_ns\)，而 \(v\) 减少 \((1+\eta_n)s\)。充分大时二者仍为正。另取固定整数对 \((b,a)\)，其高度为 \(O_b(1)\)。故
\[
 0\le Z_n-\frac1{b(1+2\eta_n)}\le b E_{2n}.
\]
由[精确误差](gamma_bt_prefactor_zh.md)，\(\eta_n\sim 2^{-1/2}e^{-\lambda n}\)。因此
\[
 Z_{n+1}-Z_n\sim\frac{\sqrt2}{b}(1-e^{-\lambda})e^{-\lambda n}>0.
\]
这排除了有理假设下的无穷多次下降。证明还说明有理假设会强迫相邻差之比趋于 \(e^{-\lambda}\)。目前没有证明实际有理序列会违反这一限制。

## 固定比例下降

还可将下降条件加强为 \(5Z_{n+1}< 2Z_n\) 无穷多次。事实上若 \(\gamma\) 无理，则由两列高度二分，
\[
 \liminf_n n^{-1}\log Z_n=-\lambda/2,\qquad
 \liminf_n Z_{n+1}/Z_n\le e^{-\lambda/2}<0.22 .
\]
第二式由连乘及取对数得到。因此任取 \(e^{-\lambda/2}<c<1\)，不等式 \(Z_{n+1}<cZ_n\) 无穷多次成立都与无理性等价。特别地，检验中无需判定极小的正负差。

还有一个频率下界。设 \(c=e^{-\sigma}\)，\(0<\sigma<\lambda/2\)。对每个输出，\(\delta_n H_n=\max(|d_n B-A|,|a_n B-A|)\)。以第 \(n+1\) 层两端点线性外推第 \(n\) 层两端点，得到
\[
 Z_n\le \left(1+2(a_{n+1}-a_n)/\delta_{n+1}\right) Z_{n+1}
 =(2e^\lambda-1+o(1))Z_{n+1}.
\]
因此若 \(\gamma\) 无理，上述严格下降的下标集上密度至少为
\[
 \frac{\lambda/2-\sigma}{\log(2e^\lambda-1)-\sigma}.
\]
这是将下降步与其余步分别按对数损失 \(\log(2e^\lambda-1)+o(1)\) 和 \(\sigma\) 计数，再取达到下极限的子列所得。

对 \(2\le n\le40\) 的精确比较中，有 31 次满足 \(5Z_{n+1}<2Z_n\)。仅 \(n=24,31\) 两次严格上升。

## 有限下标分母证书

由[正积分上界](gamma_cm_dickmanrecipbinet_zh.md)，对 \(k\ge2\) 取 \(L=1+\lfloor\log_2 k\rfloor\)，\(M=2^L\)，将分母乘积用 \((k!)^2\) 从下界住。利用 \(\pi>3,\ \zeta(2k)<2\)，有
\[
 I_k=\frac{2(2k-1)!\zeta(2k)}{(2\pi)^{2k}(k!)^2}
 \le\frac{2}{k9^k},\qquad
 E_k\le(L+4k/3)I_k+\frac{4(k+1)^2}{3M^2}I_{k+1}<8\cdot9^{-k}.
\]
故假设 \(\gamma=a/b\) 时
\[
 b\ge\frac1{Z_n+16 D_n 9^{-2n}}.
\]
在 \(n=64\) 时[精确程序](verify_gamma_bt_twoheight.py)用有理运算得到 \(b\ge1118064905798741869482266265403103740478942\)。该有限检验弱于[已有数值证书](gamma_five_million_bound_zh.md)，只用于验证这条推导。
