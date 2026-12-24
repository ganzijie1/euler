# 三整数输出的权重门槛和换向条件

沿用[三个整数输出](gamma_laguerre_trace_three_zh.md)。取 \(D_0=N!,\ M=\lceil(\log D_0)^2\rceil\)，令 \(C_N\) 为实现整数输出 \((B,D,A)\)、\(B\ne0\) 的整数权重一范数最小值。它仅由有理数据定义。则
\[
 C_N\le \exp((2/3+o(1))\sqrt N).
\]
若 \(\gamma\) 有理，则 \(C_N\ll_\gamma M^4\)。因此若能证明 \(C_N/M^4\) 无界，即可证明 \(\gamma\) 无理。

## 无条件上界

记 \(F=F_M,\ U=R_N,\ V=1/((N+1)^2N!)\)。则
\[
 F=D_0^2 N^{O(1)},\quad U=\exp(-2\sqrt N+O(\log N)),\quad
 FUV/D_0=\exp(-2\sqrt N+O(\log N)).
\]
在 \((B,E,L)\) 坐标，同余格的余体积为 \(D_0\)，因为由 \((B,D,A)\) 到这些坐标的线性变换行列式绝对值为一。取 \(H=2(D_0/(FUV))^{1/3}\)，则盒子
\[
 |B|\le HF,\qquad |E|\le HU,\qquad |L|\le HV
\]
按 Minkowski 定理含非零格点。若 \(B=0\)，两小量约束依次推出 \(D=A=0\)，不可能。用前文实解和取整的上界得到结论。

## 假定有理

若 \(\gamma=u/v\)，取 \(B=vb,\ A=ub,\ D=BS+D_0k\)，则 \(L=E/e\)。对 \(v(G-S)/D_0\) 用狄利克雷逼近，取 \(1\le b\le\lceil D_0/V\rceil\) 使 \(|E|\le V\)。于是 \(|B|\ll_v(N+1)^2D_0^2\)。由 \(F\ge\binom M{\lfloor\sqrt M\rfloor}/\lfloor\sqrt M\rfloor!\gg D_0^2/\sqrt M\)，得 \(C_N\ll_v M^4\)。

## 三维数值检验

令 \(X=D_0^2,\ s=2^{\lfloor2\sqrt N/\log2\rfloor}\)。对同余格上非零三元组取
\[
 \lambda_N=\min\|(B/X,sE,D_0L)\|_2 .
\]
若 \(\gamma=u/v\) 为既约分数，则 \(\lambda_N\le 3\sqrt v\) 对充分大的 \(N\) 成立。事实上对 \(v(G-S)/D_0\) 取狄利克雷逼近，选 \(1\le b\le \lceil X/\sqrt v\rceil\)，得 \(B=vb,\ A=ub,\ |E|\le\sqrt v/D_0\)。若 \(v\le X^2\) 且 \(s\le D_0\)，即有该界。

[区间计算](../check_gamma_trace_minimum.py)取同余式中的 \(S=S_{N-1}\)，以整数坐标 \(B,k,A\) 代入 \(D=BS+D_0k\)。在 \(T=XD_0^3\) 倍的矩阵中把非整数项用球算术取最近整数。若原向量长度为 \(l\)，有 \(|B|\le Xl,\ |k|\le 3Xl\)，来自前两坐标与 \(|S|\le D_0,\ |G|\le1\)。故取整误差在除回 \(T\) 后至多 \(4Xl/T\)，小于 \(l\)。取整格更换整数基后核验变基行列式为单位。按最后一个非零系数作投影，最短非零向量长度至少为各正交分量长度的最小值。后者由整数 Gram 顺序主子式的比值计算。除以 \(2T\) 并向下取整即给保守下界。

所取 \(N=100,400,1600,6400\) 时相应下界为 \(233,\ 84142,\ 64994766290,\ 53330485276427962664657\)。这些有限计算尚未证明 \(\lambda_N\) 无界。

## 相邻层换向

若 \(\gamma=u/v\) 既约，以上最短长度还满足
\[
 \limsup_{N\to\infty}N\,\lambda_N\ge\sqrt{v/e} .
\]
事实上对充分大 \(N\)，最短向量必有 \(B\ne0\)，且
\(|B\gamma-A|\le\lambda_N(1/D_0+1/(es))<1/v\)，故 \(B\gamma=A\)，从而 \(v\mid B,\ |E|\le e\lambda_N/D_0\)。

对每层任选一个最短向量。相邻层 \(D/B\) 不同必出现无穷次，否则固定的比例在实数端必等于 \(G\)。在本节假设下，\(G\) 无理，因为 \(1,\operatorname{Ein}(1),e^{-1}\) 线性无关，而 \(\operatorname{Ein}(1)=\gamma+G/e\)。

对相邻两层用撇号标记后一层。若比例不同，则 \(BD'-B'D\) 非零且被 \(vN!\) 整除，因两层适用同一个模 \(N!\) 条件且两个 \(B\) 都被 \(v\) 整除。故
\[
 vN!\le |B'E-BE'|\le eN!\lambda_N\lambda_{N+1}\big((N+1)^2+1/(N+1)\big).
\]
取上极限得所列界。这里必须保留相邻层尺度比的平方。
