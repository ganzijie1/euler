# 三尺度线性形式的确定符号与阶乘级误差

固定 \(b>0\)，写
\[
 \alpha_b=-\int_0^\infty\frac{e^{-bu}}{(1+u)^2}\,du,\qquad
 R_d=Q_d-\alpha_b P_d .
\]
[三尺度构造](gamma_cm_dickmanpairmixedtriple_zh.md)中的分部积分也给出实公式
\[
 R_d=d\int_0^\infty e^{-bu}\frac{u^{d-1}}{(1+u)^{d+1}}\,du .
\]
其中 \(P_d=V_d/b\)。把[指数密度差商](gamma_cm_dickmanpairmixedrate_zh.md)在 b 处分成两段，有
\[
 E_d=A_d+(\gamma+\log b)V_d=e^{-b}R_d+B_d,\qquad
 0<B_d\le \frac{d b^{d+1}}{d!}.
\]

事实上大于 b 的部分除以 \(d!\) 后为
\[
 \frac d{d!}\int_1^\infty \frac{(s-1)^{d-1}}{s^{d+1}}
 \int_{bs}^\infty e^{-x}(x-bs)^d\,dx\,ds=e^{-b}R_d .
\]
小于 b 的部分则为
\[
 B_d=\frac d{d!}\int_0^1 \frac{(1-s)^{d-1}}{s^{d+1}}
 \int_0^{bs} e^{-x}(bs-x)^d\,dx\,ds .
\]
用 \(e^{-x}\le1\) 积掉两层甚至给出 \(B_d\le b^{d+1}/(d+1)!\)。

## 可指定符号

在三尺度构造中取 \(n=2a,\ M=8a+1\)，任意固定 \(0<\tau<1\)。记 \(\eta_a=a^{-\tau a}\)。保持 \(T=16\cdot2^{\lfloor\log_2 M\rfloor}\) 及原来的 h，改选实目标
\[
 z=0,\qquad
 Y_i=\alpha_{b_i}h_iT/b_i+\mathbf1_{i=1}\,\sigma\eta_a,\quad \sigma=\pm1 .
\]
它在第 a 和 \(a+1\) 行基下仍有 \(O(a)\) 的系数。事实上对 \((X,\alpha_b X)\)，这两项是 \(X R_{a+1},-X R_a\)，且 \(0<R_d\le1\) 由积分直接可得。扰动只另加 \(e^{O(\sqrt a)}\eta_a\)。按原法两次舍入，得到整数权重 \(O(a)\)，以及有理数 \(U_\sigma=\sum w_{id}A_d(b_i)\) 满足
\[
 U_\sigma+\gamma T
 =\sum_i e^{-b_i}(Y_i-\alpha_{b_i}X_i)+\sum_{i,d}w_{id} B_d(b_i)
 =\sigma e^{-4}a^{-\tau a}+\exp(-a\log a+O(a))\cdot O(1).
\]
等号中间的坐标取舍入后的实际值。故两边都能严格逼近，符号无须预知 \(\gamma\) 的数值。目标积分也可用有理数近似到 \(e^{-2a\log a}\) 精度而保持结论。

## 分母差距

若 \(\gamma=p/q\)，则因误差非零，有
\[
 \operatorname{den} U_\sigma\ge (e^4+o(1))\,a^{\tau a}/q.
\]
无条件地，两个分母之积至少为 \((e^4/2+o(1))a^{\tau a}\)，因为两有理数不等。由定义得到的通用上界为
\((M-1)!\operatorname{lcm}(1,\ldots,M)\)，其对数主项是 \(8a\log a\)。还需控制分母才能推得无理性。

