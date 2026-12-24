# 加法边界上的素数投影

记 \(D=-t^2\partial_t-u\partial_u\)，其中 \(t=1/x,\ u=e^{-x}\)。固定奇素数 p，取 \(N=(p-1)p^r\)。在 \(\mathbb Z_p[[t,u]]\) 上
\[
 D^N\sum_{j\ge0}u^j A_j(t)
 \longrightarrow\sum_{p\nmid j} u^j A_j(t).
\]
收敛在全体系数的上确界范数下成立，且 \(r\ge1\) 时模 \(p^r\) 已相等。

证明是在 \(u^j\) 块上展开 \((-j-t^2\partial_t)^N\)。常数项由 Euler 定理处理。对于 \(k\ge1\)，\((t^2\partial_t)^k\) 的系数被 \(k!\) 整除，故连同二项式系数后被 \(N(N-1)\cdots(N-k+1)\) 整除，包含因子 N。

因此对 \(p\nmid j\)，[边界展开](gamma_cm_dickmanvertical_zh.md)
\[
 L_j=\log Y_j=-\gamma-u^j H(t/j)
\]
若将常数换成任意 p 进整数 C，则 \((1-D^N)L_j\) 模 \(p^r\) 恰为 C。任何 C 都能通过此检验。这里没有从实常数到局部常数的预设映射。

## 同一算子在实端

正实轴上的 \(D\) 是对 x 求导。对任意正整数 j，偶数 N，
\[
 D^N L_j=-\int_j^\infty e^{-xv}v^{N-1}\,dv.
\]
因而固定 x 时
\[
 (1-D^N)L_j
 =L_j+\frac{(N-1)!}{x^N}-\int_0^j e^{-xv}v^{N-1}\,dv .
\]
对于 \(j=1\)，减去显式的阶乘项只得到原值 \(L_1(x)\)。若让 \(x=cN,\ c>1\)，则 \(j=1\) 时
\[
 0\le (1-D^N)L_1+\gamma
 =\int_1^\infty e^{-cNv}(v^N-1)\frac{dv}v
 \le\frac{e^{-cN}}{(c-1)N}.
\]
这使用 \(\log v\le v-1\)。此时 \(1/x\) 在 p 处未必整，故不能直接把前一节逐系数同余代入。
## 消去指定尺度需要几阶导数

设 \(M>1\)，给定有限非空正整数集 S，各元素均与 M 互素。要求 \(P\in\mathbb Z[X],\ P(0)=1\)，且对所有 \(j\in S\)
\[
 P(D)(u^jH(t/j))\equiv0\pmod M .
\]
逐个素数在 \(p\mid M\) 的局部环中读此式。令 \(d_p=\min\{d:v_p(d!)\ge v_p(M)\}\)，则最小次数恰为
\[
 \max_{p\mid M} d_p\#(S\bmod p).
\]

事实上 \(H(t/j)\) 的首项是 \(t/j\)。写 \(T=t^2\partial_t\)，则 \(T^k/k!\) 保持整系数，并把 \(t/j\) 送到 \(t^{k+1}/j\)。展开 \(P(-j-T)\)，按次数递增归纳，上式等价于每个 \(P^{(k)}(-j)\) 被 M 整除。因 \(k<d_p\) 时 \(k!\) 未含足够的 p 因子，所有这些 Taylor 系数模 p 消失，故每个不同的 \(-j\bmod p\) 至少是 \(d_p\) 重根。常数项为 1 保证不是零多项式。

对每个 p，给每个剩余类 j 取一个整数 c 满足 \(cj\equiv1\bmod p\)，取所有 \((1+cX)^{d_p}\) 的乘积。在对应的 \(-j\) 处，单个因子的 k 阶导数赋值至少
\[
 v_p(d_p!)-v_p((d_p-k)!)+d_p-k\ \ge\ v_p(M)
\]
对 \(k\le d_p\) 成立，更高导数为零。乘积满足相同条件。最后按系数应用中国剩余定理，常数项取 1，得到所需的最小次数。

特别对 \(S=\{1\}, M=n!\)，\((1+X)^n\) 可用。在实端
\[
 (1+D)^nL_1=-\gamma-(-1)^n e^{-x}
 \int_0^\infty\frac{e^{-xv}v^n}{1+v}dv .
\]
同一算子使所有素数处的形式尾项含 \(n!\)，实端误差至多 \(e^{-x}n!/x^{n+1}\)。在实数端选择大的整数 x 会同时引入 x 的素因子处的代入问题。
## 固定有理点的精确步长

对单一尺度 1，固定既约 \(x=a/b>0\)，令 \(d!\) 被 M 整除。写
\[
 S_k(x)=\sum_{i=0}^{k-1}(-1)^ii!/x^{i+1},\qquad S_0=0.
\]
所有满足前述消去条件且次数不超过 d 的整数 P，在
\(P(D)L_1=L_1+e^{-x}R_P(x)\)
中给出的有理数恰为
\[
 R_P(x)\in S_d(x)+\lambda\mathbb Z,\qquad
 v_p(\lambda)=\min_{0\le k<d}
 \big(\max(v_p(M),v_p(k!))+(k+1)(v_p(b)-v_p(a))\big).
\]
事实上写 \(P=\sum c_k(1+X)^k\)，条件即 \(\sum c_k=1,\ M\mid k!c_k\)。故 \(R_P=\sum c_k S_k\)，并且 \(c_k\) 对 \(k<d\) 独立取 \(M/\gcd(M,k!)\) 的倍数。由这些倍乘数逐项整除前项，\(S_k-S_d\) 可等价换成 \(S_k-S_{k+1}\)，给出步长公式。

当 \(p\nmid a\)，最小值在零下标达到。固定 \(a,b,M\) 后对 \(p\mid a\) 用 Legendre 公式得
\[
 \log\lambda=-d\sum_{p\mid a}\left(v_p(a)-\frac1{p-1}\right)\log p+O_{a,b,M}(\log d).
\]
因此若 \(a>2\)，最终呈指数细分。若 \(a=1\) 则步长恒为 \(bM\)。若 \(a=2\) 且 d 充分大，则
\[
 \lambda=\frac{b M_{\rm odd}}{2^{1+\lfloor\log_2 d\rfloor}},
\]
因为 \(v_2(k!)-(k+1)=-1-s_2(k)\)，在 \(0\le k<d\) 的最小值可由 \(k=2^{\lfloor\log_2 d\rfloor}-1\) 达到，此时 \(k!\) 包含 M 的全部二进因子。

即使取 \(a>2\) 得到指数细分，也须注意 \(p\mid a\) 处的代入。局部 \(t=1/x\) 并不整，形式尾项的同余不直接传递到这些素数上的数值。
## 同一算子下的多点逼近

取 m 个固定而不同的正有理点 \(x_i=a_i/b_i\)，均既约。让 \(d\ge m\)，\(M\mid d!\)。记单点步长为 \(\lambda_i\)。在同时评价的差格中，只改变第 i 个坐标的最小正步长 \(\mu_i\) 满足
\[
 \lambda_i\mid\mu_i,\qquad
 \frac{\mu_i}{\lambda_i}\ \mid\ (m-1)!\prod_{j\ne i}|a_j b_i-b_j a_i|.
\]
符号 \(\mid\) 表示商为整数。故多点同时舍入只损失一个与 d 和 M 无关的因子。

证明写 \(Y=1/x,\ L_k=\mathrm{lcm}(M,k!)\)。由相邻差分，允许的改变量恰是
\(\sum_{k=0}^{d-1}L_k z_kY^{k+1}\)，其中 \(z_k\) 为任意整数。令 \(h=m-1\)，取
\[
 L_{k+h}Y^{k+1}\prod_{j\ne i}(a_jY-b_j),\qquad 0\le k<d-h.
\]
各项均满足整除条件，且只在目标点可能非零。担任公因子的乘积在该点的值为 \(\prod_{j\ne i}(a_j b_i-b_j a_i)/a_i^h\)。余下的步长为所有 \(L_{k+h}(b_i/a_i)^{k+1}\) 的有理最大公因子。

若 \(p\nmid a_i\)，取 \(k=0\) 得其赋值不高于 \(v_p(\lambda_i)+v_p(h!)\)。若 \(p\mid a_i\)，取使原步长赋值最小的下标 l。当 \(l\ge h\) 时令 \(k=l-h\) 即得上界 \(v_p(\lambda_i)+hv_p(a_i)\)。若 \(l<h\)，改取 \(k=0\)，上界再加 \(v_p(h!)\) 仍成立。代回乘积并逐素数合并即证。
[整数格核验](verify_gamma_cm_dickmanproject.py) 用原始差分列取 Hermite 标准形，检查了 7128 个坐标的整除界。





