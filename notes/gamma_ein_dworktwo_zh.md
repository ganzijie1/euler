# 二进 Frobenius 斜率的有理截断及其实极限

固定正有理数 a，令
\[
 R_m(a)=H_m+\sum_{k=1}^m\frac{(-2a)^k m!}{k(2k)!(m-k)!}.
\]
对实绝对值有 \(R_m(a)\to-\gamma-\log(2a)\)。若 a 是二进单位，还同时有
\[
 R_m(a)\longrightarrow 2\Gamma'_2(0)-\log_2 a
\]
其中 \(\log_2\) 表示二进对数。特别 \(a=1\) 给出[指数积分联络](gamma_ein_dworkdirect_zh.md)的二进特征斜率。

## 实极限

写
\[
 F_m(u)=\sum_{k=0}^m\frac{(-1)^k m! u^{2k}}{(m-k)!(2k)!},\qquad
 R_m(a)=H_m+2\int_0^{\sqrt{2a}}\frac{F_m(u)-1}{u}\,du .
\]
比较系数有 \(F_m''-u F_m'/2+m F_m=0\)。令 \(F_m=e^{u^2/8}V_m\)，则
\[
 V_m''+(m+1/4)V_m=u^2 V_m/16,\qquad V_m(0)=1,\ V'_m(0)=0 .
\]
记 \(\lambda=\sqrt{m+1/4}\)。在每个固定有界正区间，正弦核积分方程先给出 \(V_m=O(1)\)，再给出 \(V_m(u)=\cos(\lambda u)+O(u^3/\lambda)\)。

将 \(e^{u^2/8}-1\) 所在的振荡项分部积分一次，误差 \(O_a(m^{-1/2})\)。利用
\(\int_0^x (\cos t-1)\,dt/t=-\gamma-\log x+O(1/x)\)，后者也可由 \(\operatorname{Ein}(ix)\) 的实部及振荡尾积分分部积分得到。于是
\[
 R_m(a)=H_m-2\gamma-2\log(\lambda\sqrt{2a})+O_a(m^{-1/2})
 =-\gamma-\log(2a)+O_a(m^{-1/2}).
\]

## 二进极限

令 \(c_j(a)=\sum_{k=0}^j(-2a)^k/((2k)!(j-k)!)\)。有
\[
 R_m(a)=\sum_{j=1}^m (j-1)!\,c_j(a)
\]
因为对 \(k\ge1\) 求和有 \(\sum_{j=k}^m (j-1)!/(j-k)!=m!/(k(m-k)!)\)。从生成函数
\[
 \sum_{j\ge0}c_j(a) t^j=e^t\cos(\sqrt{2at})
\]
可见 \(c_j(a)=\sum_{l=0}^j c_{j-l}(1)a^{j-l}(1-a)^l/l!\)。对二进单位 a 有 \(v_2(1-a)\ge1\)，故 \(v_2(c_j(a))\ge-j/2\)。同上一文的差商证明，\(\sum c_j(a)(x)_j\) 在零点可逐项求导，而在 \(-n\) 的值等于 \(a^n/\Gamma_2(2n)\)。由连续性，导数为 \(2\Gamma_2'(0)-\log_2 a\)，且尾和赋值至少 \(m/2-O(\log m)\)。
