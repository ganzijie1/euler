# 错排展开全部截断阶的分母下界

取[三阶递推](gamma_derangement_den_zh.md)中的 \(X_n,Y_n,D_n=n!(n+1)!\)。不删除任何例外下标，有
\[
 \log\operatorname{den}(X_n/D_n)\ge(2/3-o(1))n\log n .
\]

## 分母联动

写 \(S_{2n}=\sum_{j=0}^{2n}(-1)^j j!\)，\(L=\operatorname{lcm}(1,\ldots,n+1)\)。用[Gompertz 同余](gamma_gompertz_congruence_zh.md)有
\(P_j-Q_j S_{2n}\equiv0\bmod(j!)^2\) 对 \(0\le j\le n\) 成立。故
\[
 L(Y_n-S_{2n}X_n)/D_n\in\mathbb Z .
\]
若 \(d=\operatorname{den}(X_n/D_n)\)，则 \(b=Ld\) 可清除两个有理数的分母。记 \(r=-bX_n/D_n,\ s=-bY_n/D_n\)，由[两列极限](gamma_derangement_laguerre_zh.md)以及 \(Q_j,P_j=O(j!\exp(O(\sqrt j)))\) 得
\[
 |b/e-r|+|b\operatorname{Ein}(1)-s|
 \le b\exp(-n\log n+O(n)).
\]

## 同时逼近

沿用[三个固定数值的线性形式下界](gamma_ein_hp_window_zh.md)，除以 \(e\) 后，对任意固定 \(\epsilon>0\)，
\[
 |a+c/e+f\operatorname{Ein}(1)|\gg_\epsilon
 \max(|a|,|c|,|f|)^{-2-\epsilon}
\]
对所有非零整数三元组成立。取 \(0\le i,j\le\lfloor\sqrt b\rfloor\) 的 \(ir+js\bmod b\)，由抽屉原理得不全为零且绝对值至多 \(\sqrt b\) 的 \(c,f\) 使 \(a=-(cr+fs)/b\) 为整数，且 \(a=O(\sqrt b)\)。所以
\[
 b^{-1-\epsilon/2}\ll_\epsilon\sqrt b\,\exp(-n\log n+O(n)).
\]
由 \(\log L=O(n)\) 并令 \(\epsilon\) 任意小即得结论。

[精确运算](verify_gamma_derangement_den.py)在 \(1\le n\le512\) 核对两条递推对应的行列式以及清分母同余。在 \(n=512\) 时，既约分母对数除以 \(n\log n\) 约为 1.68338。
