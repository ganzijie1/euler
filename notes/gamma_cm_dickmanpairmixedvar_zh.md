# 多组独立权重和对数消去

令 \(b_i\) 为互异正整数，\(U\subseteq\mathbb Q^r\) 是 s 维子空间，\(1\le s\le r\)。假设任取 s 个坐标，限制到 U 后均线性独立。沿用[多组同余](gamma_cm_dickmanpairmixedmanycond_zh.md)的 \(D,A,T_i\)。固定 \(a\in\mathbb Q,\ \sigma\ge r/(r+s)\)。对于高度至多 \(D^\sigma\) 的非零整数向量 \((u,v,w)\)，满足 \(u\in U,\ v_i\equiv T_i u_i\bmod A\)，有
\[
 \left| w+\sum_i\left(e^{-b_i}v_i/b_i
       -(\operatorname{Ein}(b_i)-a)u_i\right)\right|
 \ge D^{r-(r+s)\sigma-o(1)}.
\]
例如 \(b_i=2^i,\ U=\{\sum i u_i=0\},\ s=r-1,\ r\ge2\)。若 \(\gamma\in\mathbb Q\)，可把上式中的 \(\operatorname{Ein}(b_i)-a\) 换成 \(E_1(b_i)\)，因为对数贡献之和为零。若同时要求 \(\sum u_i=0\)，则可对维数 \(r-2\) 的新空间无条件换成 \(E_1(b_i)\)，当 \(r\ge3\) 时适用。

## 插值

取固定 \(\tau>\sigma\)，\(J=\lceil\tau N\rceil,\ B=J-N\)，
\[
 K=(s+1)J+rB-\lceil N/\sqrt{\log N}\rceil .
\]
在 U 上选整系数基作为有理空间的基。对 q 取 U 值多项式，各坐标记为 \(q_i\)。次数均不超过 J，要求
\[
 p_i-q_i\widehat F_i=O(x^B),\qquad
 L_x=xt+\sum_i(e^{-b_i x}p_i/b_i-xq_i(\operatorname{Ein}(b_i x)-a))=O(x^K).
\]
按前篇求解，额外的 \(s-1\) 个多项式恰补足新增的方程数，仍得到阶乘基下高度 \(\exp(o(N\log N))\) 的非零解。q 为零的可能性按前篇由零点处连续导数排除。

## 亏秩的排除

提升算子逐项用
\[
 q_i\mapsto(\theta+1)q_i,\quad p_i\mapsto\theta p_i-b_i x(p_i-q_i),
 \quad t\mapsto(\theta+1)t-\sum q_i .
\]
记 \(s'\) 为 \(q_i\) 的常数域线性秩，\(r'\) 为 \((q_i,p_i)\ne(0,0)\) 的组数。由坐标独立性，\(r-r'\le s-s'\)。选择 \(s'\) 个独立 q 列。若 \(\sum q_i=0\) 且 t 是这些列的常系数组合，删去 t 列，记 \(h=0\)，否则保留并记 \(h=1\)。这些列间的常系数表示在逐次提升中都保持成立。

留下 \(s'+r'+h\) 列，取等量连续提升行得到非零行列式。事实上对应的标量函数包括所选 \(xq_i\)，每个活跃组的
\(e^{-b_i x}p_i-b_i x q_i E_1(b_i x)\)，以及仅在 \(h=1\) 时的 \(x(t-\log x\sum q_i)\)。这些函数按指数衰减率和多项式独立性线性无关。

替换一个活跃的 p 列为 \(L_x\)，零点消失阶至少 K，因其替换系数为 \(e^{-b_i x}/b_i\)。各 p 列作形式减列则有次数上界 \((s'+h)J+r' B+O_r(1)\)。由
\[
 (s+1)J+rB-(s'+h)J-r' B
 \ge (s-s')\min(J,2J-N)+(1-h)J
\]
及 \(\tau>1/2\) 得 \(s'=s,h=1,r'=r\)。1 处重数至多 \(o(N)\)，从而取到满秩的整数行系。

## 取值

仅保留 s 个独立 u 坐标作行列式。其余 u 坐标由它们以固定有理系数表示，乘固定分母后可对每个 v 列减列提出 A 因子，故非零整数行列式绝对值至少 \(A^r/O(1)\)。加入待测行的比较与前篇相同，构造行的实误差至多 \(D^{r-(s+r)\tau+o(1)}\)，得到所需下界。
