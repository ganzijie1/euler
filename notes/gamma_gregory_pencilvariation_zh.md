# 二次逼近在局部的一阶变化

沿用[二次式](gamma_gregory_pencil_zh.md)的 \(F_n,H,b\)，取 \(n=p^a,\ p\ge5,\ a\ge2\)。置 \(w=H^{-1}b\)。则 \(w/n\) 逐系数 p 整，且
\[
 \frac{w_i}n\equiv
 \mathbf1_{1\le i<p}(1-Y)-\tfrac12 Y\mathbf1_{i=1}\pmod p.
\]

## 计算

沿用原有矩阵路径展开，将最左端 d 换为仅第 i 处有 \(\lambda^i\) 的向量，即得到 \(w_i/n\) 的展开。此前赋值估计仍成立。只需保留 h 与 s 之和等于 1 的项。用 \(u=p-1,\ k=(n-1)/u,\ c=p^k g_n\)，得
\[
 \frac{w_i}n\equiv
 -\frac{p^k}c\sum_{l=1}^{n-1-i} a_l
 -\frac{Yp^{2k}}{c^2}\sum_{\substack{n-i\le l\le 2n-1-i\\l\ne n}} a_l \pmod p .
\]
第一部分有贡献的下标及 \(p^k a_l/c\) 分别为
\[
 n-1\mapsto1,\qquad n-p\mapsto-1 .
\]
第二部分有贡献的下标及 \(p^{2k}a_l/c^2\) 分别为
\[
 2n-1\mapsto-3/2,\qquad 2n-2\mapsto1/2,\qquad 2n-p\mapsto1 .
\]
为看出列表完整，写 \(l=bn-d,\ b=1,2\)，则 \(v_p(l)=v_p(d)\)（排除 \(l=n\)）。保留项必须满足 \(v_p(d)\ge\lceil(d-b)/u\rceil\)，只有 \(d\le b\) 或 \(d=p\) 成立。利用 \(p^j g_{ju}\equiv(-1)^{j+1}\) 和 \(p^j g_{ju+1}\equiv(-1)^j(j+1)/2\) 得所列各值，第二式由倒数级数得到。代回即得。[模运算检验](verify_gamma_gregory_pencillimit.py)逐坐标核对了 \(n=25,125,625,49,343\)。

## 一阶偏移

把 \(a_l\) 换成 \(a_l+\delta_l\)，其中 \(\delta_l\in\mathbb Z_p\)。记 \(d_i=\sum_{l=1}^i\delta_l,\ E_{ij}=\delta_{i+j+1}\)。保持左上角质量 1 不变，则
\[
 \frac{\widetilde F_n-F_n}n\equiv
 2(1-Y)\sum_{i=1}^{p-1}d_i-Y\delta_1\pmod p .
\]
确实 \(H^{-1}\) 的各项均属于 \(n\mathbb Z_p\)，由缩放与 C 可逆得到。更强地 \((H^{-1})_{ij}/n\equiv0\bmod p\)，因为按缩放公式除以 n 后剩 \(\lambda^{i+j}(C^{-1})_{ij}\)，而 C 的模极大理想约化为反对角阵。故 \(H^{-1}\) 各项属于 \(np\mathbb Z_p\)。代入 \(\widetilde b=b-d,\ \widetilde H=H+E\)，用
\[
 \widetilde F_n-F_n=2d^\top w+w^\top E w-(d+Ew)^\top(H+E)^{-1}(d+Ew)
\]
即得。该恒等式可用展开二次型核实。于是保持这一阶同余等价于 \(\delta_1\equiv0\) 且 \(\sum_{l=1}^{p-1}l\delta_l\equiv0\bmod p\)。

## 一阶极限的单位根公式

对固定 p，存在仅依赖原始序列与 p 的一次以内多项式 \(A_\zeta(Y)\)，系数在 \(\mathbb Q_p(\mu_p)\) 中，满足
\[
 \lim_{a\to\infty}\frac{\widetilde F_n-F_n}n
 =2\sum_{\zeta\in\mu_p\setminus\{1\}}A_\zeta(Y)
 \int_0^{1-\zeta}\frac{\Delta(z)}{(1-z)^2}\,dz,\qquad
 \Delta(z)=\sum_{l\ge1}\delta_lz^l.
\]
右侧的积分是原点幂级数逐项取原函数并代入端点。这里仍设 \(\delta_l\in\mathbb Z_p\)。

### 只保留一次项

把 \(w_i/n\) 在 \(i\ge n\) 处补零。由[路径极限](gamma_gregory_pencillimit_zh.md)的同一估计，模任意固定精度，除有界多个 i 以外的项都消失，因为左端余量为 i，故 \(G\ge i\)。另外 \(H^{-1}/n\) 的全部元素一致趋零。其展开相当于将左右两个 d 分别换为第 i 与第 j 坐标的单向量乘 \(\rho^i,\rho^j\)，此时 \(G=i+j\)，且无需公式外的 \(1/n\)。所以由此前的整性估计，这些元素至少含 n 因子。于是 \((H+E)^{-1}/n\) 也一致趋零，上一节恒等式中仅 \(2d^\top w/n\) 能有贡献。

### 分离一端的余量

在 \(w_i/n\) 的展开中令另一端余量为 j，故 \(G=i+j\)。对每条极限路径，除了一个下标 \(l_*=\tau_* n-(i+j+1)\) 外，其余下标均为固定的 \(\tau n\)。取 \(\rho^{p-1}=-p\)。由首层极点公式，合并所有余量幂及 \(1/n\) 后，对 i,j 的依赖均可归入
\[
 \rho^{i+j}\frac{b_{l_*}}{l_*}\ \longrightarrow\
 -\sum_\zeta \frac{\zeta\epsilon_\zeta^{\tau_*}}{\rho}
 \frac{(1-\zeta)^{i+j+1}}{i+j+1},
\]
其中 \(b_l=\rho^l g_l,\ \epsilon_\zeta\) 如前文。若该下标属于 D 还要乘与 i,j 无关的 \(1/\rho\)。

固定路径中各 \(\tau\) 及特殊位置后，其最终可行性也与 i,j 无关。具体地，自左向右每经过一对 JD，位置增加 \(l-n\)。特殊下标之前的位置均为 \(cn+i\)，故要求 \(0\le c<1\)。经过特殊下标后位置均为 \(cn-1-j\)，故要求 \(0<c\le1\)。特殊下标若在右端部分和中，则所有内部位置均属于第一种。特殊下标在 D 中且 \(\tau_*=1\) 时，实际下标小于 n，依旧允许。其余上下限及末端匹配亦由总和条件与上述位置决定。

将与 i,j 无关的系数按 \(\zeta\) 汇总，记为 \(A_\zeta\)。这些和收敛，因为除特殊位置外每个普通下标至少带来 \(1-1/(p-1)\) 的赋值，且约分后 \(\tau\) 的分母为 \(p^e\) 时至少带来 \(e-1/(p-1)\)。特殊位置只需固定次数的 \(\rho\) 分母。于是
\[
 \lim_{a\to\infty} w_i/n
 =\sum_\zeta A_\zeta(Y)\sum_{j\ge0}
 \frac{(1-\zeta)^{i+j+1}}{i+j+1}.
\]
对 i 乘 \(d_i\) 求和，再用 \(\sum_i d_i z^i=\Delta(z)/(1-z)\) 即得结论。
