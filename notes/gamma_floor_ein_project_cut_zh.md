# 用指数函数乘截断多项式修正两处的取值

固定 \(r\in\mathbb Q\setminus\{0\}\)。令 \(m=2^k,\ k\ge2\)，
\[
 T_k(z)=e^z(r-G_k(z)),\qquad
 C_j=r-H_j+k(H_j-H_{\lfloor j/2\rfloor}),\quad
 P_L=\sum_{j=0}^L C_j m^j/j!.
\]
这些是 \(T_k(m)\) 的 Taylor 截断。确实，\(e^zF(az)\) 的第 \(j\) 阶导数在零点为
\(\int_0^a(1-(1-t)^j)dt/t\)，取 \(a=1,2\) 即得。故 \(G_k(m)+e^{-m}P_L\) 可在实数和 2 进处同时接近 \(r\)。记 \(q_L\) 为 \(P_L\) 的既约分母。

## 所有截断位置的下界

若 \(m=L^{\beta+o(1)},\ 0\le\beta<1\)，则
\[
 \tfrac12-o(1)\le\frac{\log q_L}{L\log L}\le1+o(1).
\]
上界用 \(L!\operatorname{lcm}(1,\ldots,L)\operatorname{den}(r)\) 即可。为证下界，取固定函数系
\[
 e^z,\quad e^zF(z),\quad e^zF(2z),\quad e^{-z}.
\]
连同 1 它们线性独立于 \(\mathbb C(z)\)，这一点由除以 \(e^z\) 后[固定系统的独立性](gamma_floor_ein_project_zh.md)得到。其对数微分方程仍是常数加一次矩阵乘函数列，因为
\[
 \theta_z(e^zF(az))=z e^zF(az)+e^z-e^{(1-a)z}.
\]
因此可以对 \(T_k\) 应用[两处估计](gamma_floor_ein_project_local_zh.md)（先乘 \(\operatorname{den}(r)\) 清除固定分母）。这里 \(C_j\) 的 2 进赋值至少为 \(-\log_2 j-O_r(1)\)，满足该文的局部条件。

取 \(D=\lfloor L/2\rfloor\)。两处误差分别至多
\[
 \exp(-(1-\beta+o(1))L\log L),\qquad
 \exp(-(\beta+o(1))L\log L).
\]
第一式由 \(C_j=O_r(1+k+\log(j+1))\) 与阶乘尾界得到，第二式由赋值逐项估计。因 \(\log^+|P_L|\le m+O_r(\log L)\)，对数高度和对数分母之差为 \(o(L\log L)\)。两处逼近在 \(D\log D\) 单位下恰达到两个截断指数 \(2-2\beta,2\beta\)，故高度指数至少为 1，即得结论。

## 临界尺度和更大的参数

在 \(m=L^{\beta+o(1)},\ 1\le\beta<2\) 时，仍有
\[
 \log q_L\ge (1-\beta/2-o(1))L\log L.
\]
取同样的 \(D=\lfloor L/2\rfloor\)，只用 2 进余项。把投影后的第 \(i\) 行乘清分母的阶乘 \(J!\)，其中 \(J=(1+\eta)D+O(1)\)。在实数处直接估计整数对 \((A_i,B_i)\)。由阶乘基系数估计及 \(J!/j!\le J^{J-j}\) 得
\[
 \log\max(1,|A_i|,|B_i|)\le(\beta+O_\beta(\eta)+o(1))D\log D.
\]
这一步不估计 \(e^m\)。同样
\(\log^+|P_L|\le(\beta-1+o(1))L\log L\)，由把所有项乘以 \(L!\) 后的同一估计得到。取一行使 \(I=q_L(A_i+P_L B_i)\ne0\)，其中投影系统已对固定的 \(r\) 清分母，相应地给 \(P_L\) 乘同一个固定整数。则
\[
 -\log|I|_2\ge (\kappa\beta/2+o(1))L\log L,\qquad
 \log|I|\le \log q_L+(3\beta/2-1+O_\beta(\eta)+o(1))L\log L.
\]
由乘积公式并让 \(\kappa\) 趋于 2 得证。特别地在 \(m\) 与 \(L\) 同阶时仍有半阶乘对数下界。

## 大部分截断位置

固定 \(\beta\ge0\)，在 \(X\le L\le2X\) 内保持同一 \(m=2^k=X^{\beta+o(1)}\)。对每个固定 \(\epsilon>0\)，只有 \(O_{\epsilon,r,\beta}(1)\) 个位置可能满足
\[
 \log q_L\le(1-\epsilon)L\log L.
\]
先将下标按奇偶分开。两步差 \(P_{j+1}-P_{j-1}\) 的符号为
\[
 C_j+\frac{m}{m+j+1}\frac{(-1)^j k-1}{j+1}
\]
的符号，因为 \(C_{j+1}-C_j=((-1)^jk-1)/(j+1)\)。在固定奇偶类上，\(C_{j+2}-C_j=-2/j+O((k+1)/j^2)\)，修正项的两步差为 \(O((k+1)/j^2)\)。故上式严格递减，每个奇偶类上的截断值至多先增后减，可能在顶点有一次相等。每个值在整个区间出现至多四次。令 \(J=\operatorname{den}(r)\operatorname{lcm}(1,\ldots,\lfloor2X\rfloor)\)，
\[
 g_L=JL!/q_L .
\]
每个例外位置有 \(\log g_L\ge (\epsilon/2)X\log X\)。对 \(L<L'\) 且 \(P_L\ne P_{L'}\)，两个 \(g\) 的最大公因数的奇部整除非零整数
\[
 J\sum_{j=L+1}^{L'} C_j m^{j-L-1}\frac{L'!}{j!}
\]
，因为已去掉 \(m^{L+1}\)。两个 \(g\) 的 2 进赋值均为 \(O_r(X)\)，所以
\[
 \log\gcd(g_L,g_{L'})\le (L'-L)\log\max(2X,m)+O_r(X).
\]
若同一长度为 \(\delta X\) 的小区间有 \(4s\) 个例外，\(s=\lceil10/\epsilon\rceil\)，则可取 \(s\) 个取值不同的例外。用各数之积除以所有两两公因数之积下界它们的最小公倍数。后者整除 \(J\lfloor2X\rfloor!\)，得
\[
 s\epsilon/2-\binom s2\delta\max(1,\beta)\le 2+o(1).
\]
选足够小的固定 \(\delta>0\) 得矛盾。有限个小区间即可覆盖整个范围。

这说明上述截断修正虽有两个地方的逼近精度，却通常要付出接近完整阶乘的分母代价。证明没有假设 \(\gamma\) 无理。
