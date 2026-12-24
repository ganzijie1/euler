# 三个二次幂下标的纯有理数判据

令 \(N=2^a\)，对任意整数 \(1\le b\le N,0\le l\le b\) 记 \(F_i=bh_{2^i}-l\)。
则 \(\gamma\) 无理当且仅当无穷多个 \(a\) 能使某组 \(b,l\) 满足
\[
 \max\left\{\frac{|(a+2)F_a-a F_{a+2}|}{2a+2},
 \frac{|(a+4)F_{a+2}-(a+2)F_{a+4}|}{2a+6}\right\}
 >
 \frac{|(a+4)F_a-a F_{a+4}|}{2a+4}.
\]
这相当于在 \(\min_c\max_i|F_i+ic|\) 中加入中点 \(i=a+2\) 后严格提高最小值。因为给定容差时，三个允许 \(c\) 的区间两两相交等价于有公共点。

若 \(\gamma=p/q\)，当 \(b\gamma-l\le0\) 时，[端点证明](gamma_tree_rotation_powers_zh.md)的递增性直接适用（将 12 换成 16）。若 \(b\gamma-l>0\)，则至少为 \(1/q\)，端点平衡后的对数斜率为负，绝对值 \(\gg_q1/\log N\)，导数中 \(b/N^2\le1/N\) 的影响可忽略。故充分大时不可能严格提高。

若 \(\gamma\) 无理，取从下方的收敛分数 \(l/b\)。令
\[
 \eta_a=\frac{12N^2(\gamma-l/b)}{\log N}.
\]
从 \(a=\lceil\log_2 b\rceil\) 开始，此值为 \(O(1/\log b)\)，以后每步乘 \(4a/(a+1)\)。首次达到 \(1/16\) 时落入 \([1/16,1/4]\)。对三点 \(s=0,\log4,\log16\)，乘以 \(12N^2/b\) 后的端点平衡残差等于公共常数减去 \(e^{-2s}+\eta_a s+o(1)\)。在整个指定参数区间内中点函数值比两端都小一个固定的正量，因为
\[
 1-1/16-(\log4)/4>0,\qquad
 1/256-1/16+(\log4)/16>0 .
\]
于是中点严格增加最佳误差。

## 等价的开区间

写 \(X=h_N,\ Y=h_{4N},\ Z=h_{16N}\)，\(S=(X+Z)/2\)。判据中的严格不等式等价于
\[
 L_a=S-\frac{a+2}{2}(Y-X)<\frac lb<
 S-\frac{a+2}{2}(Z-Y)=U_a .
\]
事实上 \(Y-X>Z-Y\)，因为 \(h_{2j}-h_j\) 严格递减。端点平衡时中间残差大于两个端点残差的平均值。故要严格提高最优绝对误差，恰需中间残差同时大于两个端点。将唯一平衡参数 \(c=(l-bS)/(a+2)\) 代入即得。用 Binet 公式有
\[
 \gamma-L_a=\frac{(15/16)a+O(1)}{24\cdot4^a},\qquad
 \gamma-U_a=\frac{(15/256)a+O(1)}{24\cdot4^a}.
\]
特别地相邻开区间最终有交集，且其两端都从下方趋向 \(\gamma\)。

## 最小分母

令 \(d_a\) 为开区间 \((L_a,U_a)\) 中最小正分母，令 \(h_a=\gamma-L_a\)。则
\[
 \lim h_a d_a=\begin{cases}1/q&\gamma=p/q\text{ 既约},\\0&\gamma\text{ 无理}.\end{cases}
\]
有理情形直接用正整数 \(pb-ql\ge1\) 给出下界。在满足 \(pb\equiv1\bmod q\) 的分母中选严格超过 \(1/(qh_a)\) 的最小值，距离该阈值最多为 \(q\)，相应分数 \((pb-1)/(qb)\) 最终落在区间中。

无理时给定 \(\epsilon>0\)，取 \(D_a=\lfloor\epsilon/h_a\rfloor\)。若开区间无分母至多 \(D_a\) 的分数，则它落在阶 \(D_a\) 的某一对相邻 Farey 分数之间。两分母 \(b,d\) 满足 \(b+d>D_a\) 和 \(1/(bd)\ge U_a-L_a\sim15h_a/16\)。故至少有一个分母为 \(O(1/\epsilon)\)。而最大 Farey 间隙至多 \(1/D_a\)，所以若无穷多次发生，某个固定有理数等于极限 \(\gamma\)，矛盾。

## 外部证明核查

[公开 Lean 文件第 90–92、109–115、134–139 行](https://github.com/AEjonanonymous/Euler-Mascheroni/blob/main/Proof_Of_Euler-Mascheroni_Constant_Irrationality.lean#L134)的自定义谓词在 \(N=0\) 已要求 \(0<p/q<1/q\)。因为此时部分和为 \(0/1\)，上界只使用了下一项的分子 1。这个谓词本身矛盾。由它推出否定命题仍缺少从实际 \(\gamma=p/q\) 到该谓词的证明。
