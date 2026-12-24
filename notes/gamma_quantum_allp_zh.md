# 各个素数处的超几何比较

固定素数 \(p\ge5\)。对每个 \(1\le a<p\)，记
\[
 F_a(z)={}_2F_1(a/p,1-a/p;1;p^2z).
\]
令 \(U_a\) 为归一化的对数解与正则解之比的指数，即
\[
 U_a=z+O(z^2),\quad \theta\log U_a=((1-p^2 z)F_a^2)^{-1}.
\]
对每个 a，存在唯一 \(c_a\in\mathbb Z_p^\times\) 使 \(Z(c_a U_a(z))/c_a\) 过收敛。虽然两个被复合的级数单独看收敛半径均小于一，复合后可以跨过单位圆。

## 构造

取 \(f_a(t)=(1+pt/a)(1+pt/(p-a))\)。将[解析乘子](gamma_quantum_canonical_zh.md)中的 f 换成 \(f_a\)，60 换成 \(a(p-a)\)，定义
\[
 H_a(t)=\sum_{j\ge1}[x^j]\log f_a(x)\, S_j(t),\qquad
 P_a(t)=\exp(H_a(t)-tH'_a(0)),\qquad
 c_a=a(p-a)\exp H'_a(0).
\]
这里 \(S_j(t)\) 仍为整数幂和的多项式。级数各项赋值至少 \(j-v_p(j)-\lfloor\log_p(j+1)\rfloor\)，对 \(p\ge5\) 恒正，且随 j 至少线性增长。故 \(P_a-1\) 的系数都是 p 的倍数并且过收敛。

由相邻项比值可知 \(F_a=P_a(\theta)I(c_a z)\)，一阶对数变形也成立。前文的算子变为坐标的论证只需修改一处。由于 \(c_a\) 是单位，在略大于 1 的半径 R 上，表示 \(\theta^i\) 的两个多项式范数上界改为 \(R^i\)。让 R 小于 \(P_a\) 的收敛半径。压缩映射中的阶乘项估计变成 \(R^i r^{i-1}/|i!|_p\)，先固定 \(1/p<r<p^{-1/(p-1)}\)，再令 R 充分接近一即可。于是
\[
 G_*(z)=Z(c_aU_a(z))/c_a=ze^{T(z)}
\]
过收敛，且 \(G_*\equiv z\bmod p\)，其复合逆也过收敛。

## 缩放的唯一性

对给定单位 u，令 \(V_u(z)=Z(uW(z))/u\)。因
\(Z(uc_aU_a)/ (uc_a)=V_u(c_aG_*)/c_a\)，只须排除 \(u\ne1\) 时 \(V_u\) 过收敛的可能。若它过收敛且系数不整，复合后也有相同问题，故直接用反向复合：若右端过收敛，候选级数与 \(G_*^{-1}\) 复合，在略大于一的圆盘上仍收敛，这只要求作为内层的 \(G_*^{-1}\) 整且过收敛。

若 \(u\equiv1\bmod p,\ u\ne1\)，令 \(t=\log_p u\ne0\) 且 \(\pi^{p-1}=-p\)。令 \(C(z)=I(\pi^2 z)^2,\ D=zC(z)d/dz\)。与[主单位流](gamma_quantum_unique_zh.md)相同，
\[
 Z(uW(\pi^2z))/\pi^2=\sum_{l\ge0}t^lD^l z/l!.
\]
\(C-1\) 的每个系数赋值至少 \(2/(p-1)\)，在 \(p^k\) 次系数处取等号。故 \(V_u\) 的半径恰为 \(p^{-2/(p-1)}\)。

若 \(u\not\equiv1\bmod p\)，令
\(\lambda=(3+1/(p-1))/p,\ v_p(\rho)=\lambda\)。写
\[
 E(z)=V_u(\rho z)/(\rho z)
 =\exp\big(g(u\rho z E(z))-g(\rho z)\big).
\]
由[带权系数界](gamma_quantum_mirror_zh.md)，\(g(\rho z)\) 的正阶系数赋值至少 \(1/(p-1)\)，仅第 p 项取等号。按 z 次数递推，\(E-1\) 的系数也都至少具有这个赋值。因此指数内只有第 p 项达到最小赋值，因 \(u^p-1\) 是单位。与前文指数展开相同，E 在所有 \(p^k,\ k\ge1\) 的系数处达到最小赋值。故 \(V_u\) 半径为 \(p^{-\lambda}\)，得证。

## 取平均

对数的均值给出
\[
 \frac1{p-1}\sum_{a=1}^{p-1}\log_p c_a
 =\frac{2p}{p-1}\Gamma_p'(0).
\]
事实上 \(p^{-k}\sum_{i=0}^{p^k-1}\log_p((pi+a)(pi+p-a))\) 的极限就是 \(\log_p c_a\)，求和后为模 \(p^{k+1}\) 的全体单位对数和的两倍再除以 \(p^k\)。

实数处取
\[
 c_{a,\infty}=p^2\exp(\psi(a/p)+\psi(1-a/p)).
\]
它对应实 Gamma 乘子导数为零。由乘法公式，
\[
 \frac1{p-1}\sum_{a=1}^{p-1}\log c_{a,\infty}
 =-2\gamma-\frac{2\log p}{p-1}.
\]
两处平均值均与[量子联络系数的极限](gamma_quantum_twosides_zh.md)一致。这里两边都是逐个素数建立的比较，尚无从实数关系到有限处关系的传递定理。
