# 无穷缩放逼近的邻近两分母不能同时很小

记 \(D_n=\operatorname{den}(Z_n)\)，这里仅指[单个有理和](gamma_moment_infinite_zh.md)的最简分母。存在绝对常数 \(\delta,c>0\)，使充分大 \(n\) 和 \(n<n'\le n+\delta\sqrt n\) 满足
\[
 \log\operatorname{lcm}(D_n,D_{n'})\ge c n^{3/2}.
\]

## 每个乘法阶给出的同余

沿用[整段公分母](gamma_moment_infinite_lcm_zh.md)中的 \(Q_k,A_k,U_k\)。取
\(n-\delta\sqrt n\le r\le n\)。记 \(V_r\) 为 \(4^r-1\) 中所有满足 \(\operatorname{ord}_p4=r\) 的素数的完整幂次之积。这些素数均大于 \(r\)。对 \(m=n,n'\)，置 \(y=m-r\)，写
\[
 a_{m,j}=[t^{2(r+j)}]P_{2m},\qquad
 T_j=4^{j(j+1)/2}/Q_j,
\]
\[
 B_m=\sum_{j=0}^{y}a_{m,j}T_j r^{\overline j},\quad
 C_m=\sum_{j=0}^{y}a_{m,j}T_j r^{\overline j}
              2^j\prod_{i=0}^{j-1}(2r+2i+1)\, A_{r+j}.
\]
令 \(D=\operatorname{lcm}(D_n,D_{n'})\)。则
\[
 D(B_m+U_r C_m)\equiv0\bmod V_r.
\]
确实，将 \(D P_{2m}(0)(Z_m+2)\) 乘 \(Q_r/4^{r(r+1)/2}\)，所有 \(k<r\) 项模 \(V_r\) 消失。其余项用 \(4^r\equiv1\)，分母 \(Q_j\) 均为单位，且 \(m_{r+j}/(r-1)!=r^{\overline j}(1+A_{r+j}U_{r+j})\)。消去公共的 \((r-1)!\) 得式。两行消去 \(U_r\)，得到
\[
 V_r\mid D J_r,\qquad J_r=Q_{n'-r}^{\,2}(B_n C_{n'}-B_{n'} C_n)\in\mathbb Z .
\]

## 行列式严格非零

用 \(M_l\) 记 \(2m\) 个顶点的路径上含 \(l\) 条边的匹配权重总和，每条边权为序号平方。三项递推给出 \(a_{m,j}=(-1)^{y-j}M_{y-j}\)。按删去一条边计数，
\[
 M_{l-1}/M_l=\frac{3l}{8m^3}(1+O((l+1)/m)).
\]
事实上每个 \(l-1\) 匹配可加边的总权介于 \(\sum_{i<2m}i^2-O(lm^2)\) 与该平方和之间。上式对 \(1\le l\le y\) 一致。

因为 \(T_j\) 一致有界，且 \(A_r=8r^2+4r-2\)，代入并单列 \(j=1\) 得
\[
 \frac{B_m}{a_{m,0}}=1+O(y/r^2),\qquad
 \frac{C_m}{a_{m,0} A_r}=1-\frac{2y}{r}+O((y+1)^2/r^2).
\]
其中第二式 \(j\ge2\) 的总相对贡献至多为 \(\sum_{j\ge2} (C y/r)^j\)，第一式用 \(C y/r^2\)。取 \(\delta\) 足够小，则两处 \(C_m/(A_r B_m)\) 的误差和小于 \(1/r\)，主项差至少 \(2/r\)，故 \(J_r\ne0\)。

## 合并各阶

由匹配计数 \(M_l\le(8m^3)^l\)，各整数因子的大小给出
\[
 \log|J_r|\le 2(n'-r)(n'-r+1)\log2+O((n'-r+1)\log n).
\]
又 \(\log V_r=\varphi(r)\log4+O(\log r)\)。由 Möbius 反演，\(\log\Phi_r(4)=\varphi(r)\log4+O(1)\)，这里 \(\Phi_r\) 为分圆多项式。非本原素因子 \(p\) 只在 \(r=\operatorname{ord}_p(4)p^a,\ a\ge1\) 时出现，且只出现一次，由奇素数提升指数公式直接得出，合计对数不超过 \(\log r\)。

各 \(V_r\) 两两互素。由 \(\sum_{r\le x}\varphi(r)=3x^2/\pi^2+O(x\log x)\)，所用区间内的 \(\sum\log V_r\sim(6\log4/\pi^2)\delta n^{3/2}\)，而 \(\sum\log|J_r|\le O(\delta^3 n^{3/2})+O_\delta(n\log n)\)。缩小 \(\delta\) 即得结论。

[精确核验](verify_gamma_moment_pair.py)在 \(10\le r\le49,\ r\le n<n'\le r+5\) 的 600 组参数上检查了行列式非零、整性和分圆因子整除关系。
