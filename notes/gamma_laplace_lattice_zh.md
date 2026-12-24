# 一阶有理关系与幂零张量格的阶乘代价

沿用[拉普拉斯张量计算](gamma_laplace_tensor_zh.md)。设 \(\gamma=a/b\)，其中 \(a,b\) 是互素正整数。把 \(\Gamma(1+Z)\) 的一次对数项去掉得到
\[
 G(Z)=\exp\left(\sum_{j\ge2}(-1)^j\zeta(j)Z^j/j\right),\qquad
 G(bZ)/\Gamma(1+bZ)=e^{aZ}.
\]
以下算术差别发生在这个商的不同整格上。

## 三个格

在 \(V_m=\mathbb Q[t]/(t^{m+1})\) 上以 \(J\) 表示乘以 \(t\)。定义
\[
 P_m=\bigoplus_{j=0}^m\mathbb Z t^j,\qquad
 D_m=\bigoplus_{j=0}^m\mathbb Z t^j/j!,\qquad
 C_m=\bigoplus_{j=0}^m\mathbb Z (m-j)!\,t^j .
\]
则 \(C_m\subseteq P_m\subseteq D_m\)。在含 \(P_m\) 的格中，对全部 \(J^r/r!\) 稳定的最小格为 \(D_m\)，因为对 1 作用已产生全部基，且乘法系数是二项式。在 \(P_m\) 内对这些算子稳定的最大格为 \(C_m\)，因为对 \(\sum x_jt^j\) 作用 \(J^{m-j}/(m-j)!\) 后最高项为 \(x_j/(m-j)!\)，而 \(C_m\) 的稳定性也由二项式整性得到。故两个指数均为
\[
 [D_m:P_m]=[P_m:C_m]=\prod_{j=1}^m j!,\qquad
 \log\prod_{j=1}^m j!=\tfrac12m^2\log m+O(m^2).
\]

## 从秩二对象实际得到什么

令 \(U=\mathbb Z e_0+\mathbb Z e_1,\ Ne_0=e_1,\ Ne_1=0\)。在 \(U^{\otimes m}\) 中令 \(J=\sum_{i=1}^m N_i\)，下标表示作用位置。则
\[
 J^r/r!=\sum_{|I|=r}\prod_{i\in I}N_i
\]
为整数算子。在对称群不变量中，以 \(v_j\) 记恰有 \(j\) 个位置为 \(e_1\) 的全部基张量之和。计算得 \(Jv_j=(j+1)v_{j+1}\)，故该格对应 \(D_m\)。在对称群余不变量中相应基 \(w_j\) 满足 \(Jw_j=(m-j)w_{j+1}\)，故对应 \(C_m\)。任意对 \(J\) 稳定的饱和子格也对 \(J^r/r!\) 稳定，因为可在有理张成中除以 \(r!\) 再与原格相交。无挠商同样继承整性。

在这两个格上 \(e^{aJ}=(I+aN)^{\otimes m}\) 的诱导算子始终整可逆。对 \(P_m\)，每个不整除 \(a\) 的素数 \(p\le m\) 均给出障碍，因 \(e^{aJ}1\) 的 \(t^p\) 系数为 \(a^p/p!\)。清分母最小正整数 \(Q_m\) 恰为
\[
 Q_m=\prod_{p\nmid a}p^{v_p(m!)},\qquad \log Q_m=m\log m+O_a(m).
\]
对 \(p\mid a\) 用 \(v_p(r!)\le r\) 即可。

因此如果能从有理性独立推出这个商在 \(P_m\) 上的清分母对数沿某个无界子序列小于 \((1-\epsilon)m\log m\)，即可排除有理性。秩二关系及其整数张量幂都与任意 \(a\) 相容，无法自动推出这项估计。

