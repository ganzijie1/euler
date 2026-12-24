# 用固定的 \(\log2\) 检查奇素数对数式

用[奇数节点](gamma_bernoulli_oddclear_zh.md)的 \(S_m=4^mD_{0,m}\)，令 \(X_m=-\sum b_{m,p}\log p\)。于是
\[
 \|X_m-S_m\gamma\|\le e^{-1.9m}
\]
对充分大阶数成立。令 \(H_m=\lfloor e^{0.6m}\rfloor\)。这里 \(H_m\) 表示高度，双竖线为到整数距离。检查是否存在
\[
 1\le |u|,|v|\le H_m,\qquad
 \|uX_m+v\log2\|\le H_m^{-2}.
\]
采用 [OpenAI 的曲线周期逼近定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean) 中的 irrationality_exponent，\(\gamma\) 无理当且仅当检验在无穷多个阶数成立。

## 两个方向

\(\log2=\int_1^2dt/t\) 为无理实曲线周期，故其无理性指数为 2。因此对每个固定正整数 \(b\)，当 \(m\) 足够大时，\(1\le|v|\le H_m\) 给出 \(\|bv\log2\|\ge H_m^{-3/2}\)。若 \(\gamma=a/b\)，检验成立会推出 \(\|bv\log2\|\le b(H_m^{-2}+H_me^{-1.9m})\)，矛盾。

反过来，对 \(\{iX_m+j\log2:0\le i,j\le H_m\}\) 的小数部分作圆周间距计数，得到允许单个坐标为零的解。由上述下界 \(u\ne0\)。若检验最终总失败，就只能有 \(v=0\)。于是每阶有
\[
 |u_m S_m\gamma-a_m|\le 2H_m^{-2},\qquad 1\le u_m\le H_m.
\]
相邻两阶相减消去 \(\gamma\)，整数 \(a_m u_{m+1}S_{m+1}-a_{m+1}u_m S_m\) 被 \(4^m\) 整除，但绝对值至多 \(4^m e^{-0.6m+o(m)}\)，故最终为零。相邻有理数固定，极限即 \(\gamma\)。

## 尚缺一步

计数只给出非零向量。若所有短向量都在 \(v=0\) 上，现有论证不能推出矛盾。曲线周期的逼近结果在此只施用于固定的 \(\log2\)，没有给出随 \(m\) 变化的 \(X_m\) 所需的统一估计。

## 更长的间隔

若 \(\gamma\) 无理，则存在任意大的 \(M\)，使 \((M,1.25M]\) 中每阶都通过检验。否则，对充分大时相邻两个没有通过的阶数 \(m<n\)，有 \(n\le1.25m\)。上面的行列式除以 \(4^m\) 后，第一项的绝对值不超过
\[
 \exp\big((0.25\log4+1.25\cdot0.6-1.2)m+o(m)\big),
\]
仍然趋零，第二项也趋零。沿着这些阶数可再次推出 \(\gamma\) 为有理数。若未通过的阶数有限，结论直接成立。

## 有限检验的范围

[区间检验](verify_gamma_bernoulli_log2test.py)对 \(16\le m\le512\) 的 \(S_m\gamma\) 与 \(\log2\) 各自检查了
\[
 \min_{1\le q\le H_m}\|q x\|>2H_m^{-2}.
\]
这些是未扰动的两个坐标轴。计算使用区间确定 \(\lfloor 2^{4m}x\rfloor\)，再用连分数最小剩余并扣除 \(H_m2^{-4m}\)。它没有直接计算各阶的 \(X_m\)。若相应阶数另有 \(\|X_m-S_m\gamma\|<H_m^{-3}\)，则扰动后仍排除两个坐标轴。

可以改用显式起点 \(a=100m+1\) 和 \(X'_m=D_{0,m}(A_m(a)-\sum C_i\log(a+2i))\)，这里允许常数项为有理数。由正积分，
\[
 |X'_m-S_m\gamma|\le \frac{S_m(m!)^2}{(100m+1)^{2m+2}\pi^2}.
\]
确实，归一化后的分子至多 \(\sinh(\pi\sqrt t)/(\pi\sqrt t)\)，与 \(w(t)\) 的乘积积分为 \(1/\pi^2\)。脚本还逐阶用整数不等式确认去掉分母中的 \(\pi^2\) 后仍小于 \(H_m^{-3}\)。故显式有理常数版本在上述有限范围内通过检验。
