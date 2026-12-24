# 一阶零矩给出的双侧夹逼

沿用[边界矩](gamma_hp_square_moments_zh.md)，定义
\[
 A_n=n!\sum_{j=1}^n j p_j/j!,\qquad B_n=n!\sum_{j=1}^n j q_j/j!.
\]
则对所有 \(n\ge3\) 有
\[
 A_n/B_n<\gamma<p_n/q_n .
\]
从 \(n=3\) 开始左边严格递增，右边严格递减。两侧绝对误差均渐近于 \(2\pi e^{-4\sqrt n}\)。

## 证明

由[行列式极限](gamma_ein_integral_height_zh.md)，\(J_n/(n!)^2\) 单调减至 \(1/e\)，且
\[
 p_{n-1}/q_{n-1}-p_n/q_n=(J_n-q_n)/(n^2q_{n-1}q_n).
\]
从 \(n=4\) 时 \(q_4=209<576/e\) 出发，用 \(q_{n+1}\le2(n+1)q_n\) 得 \(n\ge4\) 时 \(q_n<(n!)^2/e\)。故右侧逼近从第 3 项起严格递减至 \(\gamma\)。由 \(M_1=0\) 得
\[
 B_n\gamma-A_n=n!\sum_{j>n}j U_j/j!>0.
\]
下一项是本项与 \(p_{n+1}/q_{n+1}\) 的正加权平均，因此左侧严格递增。由[已有渐近式](https://arxiv.org/pdf/1010.1420#page=12)，
\(U_j/j!\sim\sqrt{\pi/e}\,j^{-1/4}e^{-2\sqrt j}\)，
\(q_j/j!\sim j^{-1/4}e^{2\sqrt j}/(2\sqrt{\pi e})\)。用积分比较，
\[
 \sum_{j>n}j^{3/4}e^{-2\sqrt j}\sim n^{5/4}e^{-2\sqrt n},\qquad
 \sum_{j\le n}j^{3/4}e^{2\sqrt j}\sim n^{5/4}e^{2\sqrt n}.
\]
取比得到结论。

## 端点递推与分母

由递推或归纳
\[
 A_n=(n+1)(n p_n-n^2p_{n-1}-1)+1,\qquad
 B_n=(n+1)(n q_n-n^2q_{n-1}).
\]
在[五维向量](gamma_ein_hp_uniform_zh.md)上，
\(n^2p_{n-1}+1=(\theta P)(1)+Q(1)\)，
\(n^2q_{n-1}=(\theta Q)(1)\)。
因此若 \(A_n/B_n=a_n/b_n\) 既约，则
\[
 \big(b_n,-(n+1)(b_n+na_n),(n+1)a_n,
 n(n+1)b_n,-(n+1)b_n\big)Y(1)=0.
\]
该非零关系高度为 \(O(n^2b_n)\)，由五维下界得到
\(\log b_n\ge(1/4-o(1))n\log n\)。因此即使约分，左侧整数线性形式也趋于无穷。

[整数递推及区间检验](verify_gamma_hp_bracket.py)核对前 400 项，\(n=400\) 时左侧既约分母有 1057 位，左右误差绝对值之比约为 1.07787363。
