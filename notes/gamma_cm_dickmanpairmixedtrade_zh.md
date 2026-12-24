# 三个坐标的精度与实线性形式的精度

固定 \(3<\lambda<4,\ \beta=\lambda-3,\ 0\le\eta<\beta/3\)，取 [四维格](gamma_cm_dickmanpairmixedcvp_zh.md) 的符号。对满足该页整数同余的点令 \(Z=(z,1,w_1,w_2,w_3)=(u_{\rm lat}/B,1,v_1/B,v_2/B,v_3/B)\)，另要求
\[
 \max(|z|,|w_2|,|w_3|)\le D^{-\eta},\qquad D=\exp(a\log a).
\]
对[六列形式](gamma_cm_dickmanpairmixedsix_zh.md)中的每个固定有理数 \(\rho\)，有
\[
 \min_Z|\ell_\rho(Z)|=D^{-(\beta-3\eta)+o(1)}.
\]
上界对任意固定实数 \(\rho\) 成立。当 \(\eta\ge\beta/4\) 时，可把目标改写为单独逼近 \(e(\operatorname{Ein}(1)-\rho)\)，但在等号处须保留另三个坐标的误差。

## 构造上界

记 \(\sigma=\beta-3\eta\)。若 \(\eta<\beta/4\)，取 \(m=\lceil a/(\log a)^{1/4}\rceil,\ J=M-1-\lceil\eta a\rceil-m,\ n=M-1+a-J\)。按[四行构造](gamma_cm_dickmanpairmixedfourcut_zh.md)，\(J-3n\sim(\beta-4\eta)a\)。乘 \(\binom{M-1+a}J\) 清除同余的二项式损失，四个齐次行除以 \(B\) 后的坐标均为 \(o(D^{-\eta})\)，其中抽屉与行操作的对数损失为 \(O(a\sqrt{\log a})=o(m\log a)\)。实线性形式在每行上的大小至多 \(D^{-\sigma+o(1)}\)。对 \(z=w_2=w_3=0,\ w_1=e(\operatorname{Ein}(1)-\rho)\) 作实舍入即可。

若 \(\eta\ge\beta/4\)，改取 \(J=M-1-\lfloor\sigma a\rfloor+6m,\ n=M-1+a-J\)。按[三列消失构造](gamma_cm_dickmanpairmixedcvplower_zh.md)，\(l=\lfloor(J-3n-L)/3\rfloor\)，\(L=\lceil a/\sqrt{\log a}\rceil\)。此时
\[
 l=(\eta-\sigma)a+8m-O(L).
\]
故三个坐标的误差至多 \(J!\exp O(a\sqrt{\log a})/(l!B)=o(D^{-\eta})\)，另一个坐标的误差至多 \(D^{-\sigma+o(1)}\)。取相同实目标得上界。

## 对偶行的两个消失阶

沿用六列证明中的 \(A,B\) 两个余项（本节 \(B\) 表示余项）及行操作。取充分小的固定 \(\delta>0\)，令 \(h=a+u,\ r=M-u,\ k=u+\lfloor\delta a\rfloor\)。两组无穷远条件完全不变。将原点条件分为
\[
 (P_*,P_1,Q)=H(\Lambda_*,\Lambda_1,x)+O(x^k),
 \quad (P_0,P_2,P_3)=H(\Lambda_0,\Lambda_2,\Lambda_3)+O(x^j),
 \quad x^l\mid H ,
\]
其中 \(H=e^xP_1\)，\(j\le k\)。这些条件共 \(2k+3j+l\) 条，行操作保持它们，因为第二组只会用到第一组的更高精度项。参数分两种取法。

* 若 \(\eta<\beta/4\)，取 \(u=M-3a-3\lfloor\eta a\rfloor+5\lfloor\delta a\rfloor+L,\ j=k-\lfloor\eta a\rfloor,\ l=0\)。
* 若 \(\eta\ge\beta/4\)，取 \(u=\lceil\eta a\rceil+\lfloor\delta a\rfloor,\ j=0,\ l=3h+2u-r-2k-L\)。于是 \(l/a=4\eta-\beta+2\delta+o(1)\)，\(u-l\sim(\sigma-\delta)a\)。在此情形须令 \(\delta<\sigma/4\)。

两种情形都有 \(3h+2u-r-2k-3j-l=L\)。因此抽屉原理给出全部阶乘基系数至多 \(D^{o(1)}\) 的非零解。

## 非零性与估计

若任何一个 \(P_i\) 为零，\(H\) 至少被 \(x^j\) 整除，因此三个 \(P_i\) 都被 \(x^j\) 整除。两个情形中均有 \(r>2(h-j+1)\)，由[有公共零点时的递推](gamma_cm_dickmanpairmixedcvplower_zh.md)三个 \(P_i\) 全零。此时 \(P_0=0\)，\(P_*,Q\) 的次数至多 \(u<k\)，也都为零，矛盾。

若 \(Q=0\)，则 \(H\) 被 \(x^{k-1}\) 整除。其余五列的行列式零阶至少 \(2(k-1)+3j-3\)，这里允许 \(j=k\) 时后三个低精度列各损失一阶。其次数至多 \(3h-r+u+O(1)\)，上界减下界为 \(L+l-u+O(1)<0\)。按六列证明的非退化性这不可能。故六列满秩。用 \(P_1\) 列消去共同方向，行列式零阶至少 \(2k+3j+l\)，次数至多 \(3h-r+2u+O(1)\)。因此可在 \(O(L)\) 次迭代内获得非零配对。

假设沿子列有 \(|\ell_\rho(Z)|\le D^{-\sigma-\xi}\)，其中 \(\xi>0\) 固定，取 \(\delta<\xi/10\)。则 \(w_1\) 有界。六列证明的有限处下界仍为 \(D^{1-o(1)}\)。在实处，\(H\) 的零阶给出比例因子在 1 的上界 \(D^{-l/a+o(1)}\)。因此实上界为
\[
 D^{h/a+o(1)}(D^{-l/a-\sigma-\xi}+D^{-k/a}+D^{-j/a-\eta}).
\]
第二、三项的总指数都至多 \(1-\delta+o(1)\)。第一项在第一种情形为 \(1+5\delta-\xi+o(1)\)，第二种情形为 \(1-\delta-\xi+o(1)\)。均矛盾，故得下界。

## 对欧拉常数的含义

若将实目标取作 \(\rho=\gamma\)，可完全用 \(E_1(1),E_1(2),E_1(4)\) 表示实线性形式。只须在某个固定 \((\lambda,\eta)\) 处沿子列达到严格优于 \(\beta-3\eta\) 的指数，就能证明无理性。这里没有给出这样的子列。

[分组消失阶的有理复算](verify_gamma_dickmanpairmixedsix.py)取 \(a=23,24,\ u=18,19,\ k=u+1,u+2,\ \rho=0,4/7\)，并使 \(3h+2u-r-2k-3j-l\) 为 0 或 1。在 \((j,l)=(9,0),(0,2)\) 两组中各 32 个算例都由前六行在 1 处达到满秩。这些参数用于核对消失条件的线性代数，未对渐近最小值作数值推断。
