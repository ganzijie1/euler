# 双向整数插值的平方根指数收敛

用[整数样本](gamma_ein_shift_samples_zh.md)在 \(p=2\) 的函数
\[
 Q(z)=2^{-z}\Gamma(1-z)/\Gamma(1-2z)
 =2^z\sqrt\pi/\Gamma(1/2-z).
\]
在整数 \(-m,\ldots,b\) 上插值，取零点导数
\[
 T_{m,b}=H_m-H_b+
 \sum_{\substack{-m\le j\le b\\j\ne0}}
 \frac{(-1)^{j+1}}j
 \frac{\binom{m+b}{b-j}}{\binom{m+b}b}Q(j).
\]
均为有理数。记 \(R=\sqrt{m/2}\)，取 \(b=\lfloor R\rfloor\)。则
\[
 |T_{m,b}+\gamma+\log2|\le \exp(-R+O(\log m)),\quad
 v_2(T_{m,b}-2\Gamma_2'(0))\ge (m+b)/2-O(\log m).
\]

## 实处

先把 \(Q(j)\) 换成 \(w^j\)，得到 Laurent 多项式 P。由二项式展开
\[
 w(P-\log w)'=\frac{(-1)^{b+1}}{\binom{m+b}b}w^b(1-1/w)^{m+b},
 \qquad P(1)=0 .
\]
由倒 Gamma 的 Hankel 公式，实误差为
\[
 \frac{\sqrt\pi}{2\pi i}\int_{\mathcal H}e^t t^{-1/2}
 (P(2t)-\log(2t))dt ,
\]
其中取半径 R 的圆和从该圆延伸至负无穷的两条射线，各自沿连续对数支。

在内层原函数中从 \(t=1/2\) 沿正轴走到 R，再沿圆弧从角度 0 到 \(\theta\)，如有需要再沿负实轴走到 \(-x,\ x\ge R\)。暂去掉二项式分母。正轴部分至多
\((2R)^b e^{-R}\log(2R)\)。圆弧上
\[
 (m+b)\log|1-1/(2Re^{i\phi})|=-R\cos\phi+O(1).
\]
因为 \(\cos\phi\ge\cos\theta\)，外层因子 \(e^{R\cos\theta}\) 抵消增长。射线上内积分的新增部分至多为
\[
 \int_R^x (2s)^b\exp((m+b)/(2s))\,ds/s.
\]
乘外层 \(e^{-x}x^{-1/2}\) 后交换积分，利用 \(s\ge R\ge b\)，\(e^{-s}s^b\) 单调不增，且 \((m+b)/(2s)\le R+O(1)\)，得到 \(O((2R)^b)\)。综上误差至多为
\(m^{O(1)}(2R)^b/\binom{m+b}b\)。由 \(\binom{m+b}b\ge m^b/b!\) 及 Stirling 公式，得到实界。

## 二进处

用[二进 Newton 展开](gamma_ein_dworktwo_zh.md)的 \(1/\Gamma_2(-2z)\)。第 k 项是 \(c_k(1)(z)_k\)，其中 \(v_2(c_k(1))\ge-k/2\)。在整数上第 k 项的赋值至少 \(v_2(k!)-k/2\)，在原点导数赋值至少 \(v_2((k-1)!)-k/2\)。前 \(m+b\) 次插值精确。其余项在各节点的值经过上式的线性泛函，至多损失 \(O(\log m)\) 个二进位，因为二项式系数的二进赋值至多为其上标的位长。合并即得结论。

## 对数修正与分母下界

取[对数修正](gamma_ein_dworktwolog_zh.md)的 \(L_m\)，令 \(U_m=T_{m,b}+L_m\)，则 \(U_m\) 同时趋于 \(-\gamma,2\Gamma'_2(0)\)，上述两地误差界仍成立。若 \(D_m\) 为 \(U_m\) 的最简分母，则
\[
 (3/8-o(1))m\log m\le\log D_m\le m\log m+O(m).
\]
对 \(T_{m,b}\) 也成立。上界来自 \((2m-1)!!\operatorname{lcm}(1,\ldots,m)\binom{m+b}b\)。

令 \(m=qp+r,\ 0\le r<p\)，\(p\) 为奇素数。沿用[单向截断分母](gamma_ein_dworktwoden_zh.md)的论证，保留
\(m^{1/4+\epsilon}<p<m^{1/2-\epsilon}\) 和
\(m^{1/2+\epsilon}<p<m^{1-\epsilon}\) 的区间。取 \(r<p/2\)，并要求 \(p\nmid q,\ v_p(q-i)<i\) 对 \(1\le i<q\) 成立，且 \(p\nmid\binom{m+b}{qp}\)。则将 \(U_m\) 乘以 \((2m-1)!!\binom{m+b}b\) 后，只有 \(j=-qp\) 的赋值为 \(-1\)，其他负下标由同一逐项估计均为整，正下标、调和项和修正项也整。故 \(v_p(D_m)\ge v_p((2m-1)!!)+1\)。

在大素数段中 \(q<p,\ r+b<p\)，二项式为单位。小素数段中令 \(s=\lfloor(r+b)/p\rfloor=o(p)\)，只要 \(q\bmod p\) 远离 0 和 p，就有 \((q\bmod p)+s<p\)，加法无进位。由[素数上的余数估计](gamma_gregory_primephase_zh.md)，\(\{m/p^2\}\) 在此段各二倍区间均匀分布，因此可令例外比例趋零，且 \(v_p(q-i)<i\) 的条件也同时保证。再用 \(\{m/p\}\) 均匀分布，在两段各取得比例 \(1/2+o(1)\)。加权求和并令 \(\epsilon\to0\) 得下界。

[插值计算](check_gamma_ein_shift_twosided.py)在 \(m=1600,b=28\) 得到 \(T_{m,b}+\gamma+\log2\) 约为 \(2.043832\cdot10^{-13}\)，最简分母有 17872 个二进位。
