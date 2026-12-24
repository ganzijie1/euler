# 子空间定理给出的二进判据及其逆向

设 \(T=N\log\log N/\log N,\ q=2^{\lfloor T\rfloor}\)。取常数
\[
 0\le \rho<\sigma/2,\qquad 0<\sigma<\epsilon<(\log 2)/16,
 \qquad h=\lfloor\epsilon N/\log N\rfloor .
\]
令 \(B_h\) 如[双阶正积分](gamma_sondow_optimalorder_zh.md)。使用 OpenAI 的曲线周期整数子空间定理，可以证明以下条件等价。

1. 欧拉常数无理。
2. 对无穷多个 \(N\)，存在双次数至多 \(N\)、严格正于开正方形的整系数分子，对应积分为
\[
 0<I=l B_h\gamma+q\log 2-a/d\le e^{-\sigma T},
 \qquad l\in\mathbb Z_{>0},\quad a\in\mathbb Z,\quad 1\le d\le e^{\rho T}.
\]

实际上在第一条假设下可以取 \(d=1,\ l\le e^{\alpha N}\)，其中 \(0<\alpha<(\log 2)/16-\epsilon\)。

## 从第二条到第一条

若 \(\gamma=u/v\) 有理，令 \(x=dq,\ y=va-dl B_hu\)，则
\[
 |vx\log2-y|\le vd e^{-\sigma T},\qquad |x|_2\le q^{-1}.
\]
无穷处用 \(X,vX\log2-Y\)，二进处用 \(X,Y\)。两处系数矩阵可逆，有限处系数为有理数，\(\log2=\int_1^2dt/t\) 是曲线周期。四个绝对值的乘积至多
\[
 v d^2 e^{-\sigma T}\le v e^{-(\sigma-2\rho)T}.
\]
因高度 \(\max(|x|,|y|)=e^{O(T)}\)，且 \(x\ge q\to\infty\)，这给出了高度的固定负幂节省。由 [OpenAI 的 integer_subspace，第 172–184 行](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)，必有某条有理直线包含无穷多个解。于是 \(y/x\) 沿该子列为常有理数，极限却为 \(v\log2\)，矛盾。若 \(d\) 为二进幂，以上乘积可改用 \(v d e^{-\sigma T}\) 作上界，允许 \(\rho<\sigma\)。

## 从第一条到第二条

使用[放大后舍入](gamma_sondow_uniformmass_zh.md)的 \(X,L,V_N\)，以及互素的 \(p,r\) 满足 \(1\le r\le L,\ |rX-p|\le 1/L\)。若 \(\gamma\) 无理，无穷多个次数有 \(r\ge1/V_N\)，否则前文的整数行列式使 \(\gamma\) 有理。

每个这样的次数，取[指定对数积分](gamma_sondow_logtwo_zh.md)给出的 \(0<q\log2-A\le e^{-0.05N}=o(V_N)\)。集合
\[
 \{lp/r+A\bmod 1:1\le l\le r\}
\]
是间距至多 \(V_N\) 的等距网格，故可以选 \(l\) 和整数 \(a\) 使 \(lp/r+A-a\in[4V_N,5V_N]\)。由
\[
 |lB_h\gamma-lp/r|\le L|B_h\gamma-X|+1/L=o(V_N)
\]
得 \(lB_h\gamma+q\log2-a\in[3V_N,6V_N]\)。相加两种正分子得到的原积分至多 \(V_N+e^{-0.05N}\)，与目标相差一个至少为 \(V_N\) 的 \(D_N^{-1}\mathbb Z\) 元素，可用[纯对角正修正](gamma_sondow_diagonalsmall_zh.md)实现。最后 \(6V_N\le e^{-\sigma T}\)。

## 缺口

这给出定理适用的精确范围。无条件的对角修正法需要 \(d\) 约为 \(e^{\sigma T}\) 才能保证在目标区间中找到网格点。一般分母还差指数上的一倍。限制为二进幂可以节省一个因子，但 \(D_N\) 中最大的二进幂仅为 \(O(N)\)。当前没有无条件构造满足第 2 条的无穷序列。
