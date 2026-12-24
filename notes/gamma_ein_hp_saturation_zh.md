# 三维转移中两列生成的整数格

取[衰减解平面](gamma_ein_hp_plane_zh.md)的矩阵 \(U_n=B_n^{-1}\cdots B_1^{-1}\)，\(U_0=I\)。坐标从 0 编号。定义
\[
 X_n=n!U_ne_0,\qquad Y_n=n!U_n(e_1+3H_ne_0),\qquad R_n=X_n\times Y_n.
\]
以下证明 \(X_n,Y_n\) 为整数列，且 \(R_n\) 的三个坐标互素。

写 \(w_j=\binom nj^3j!,\ l=n-j,\ d_j=3(H_n-H_l)+2H_j\)。由参数级数前两列，
\[
 X_n=\sum_{j=0}^n w_j(1,l,l^2)^t,\qquad
 Y_n=\sum_{j=0}^n w_j(d_j,ld_j+1,l^2 d_j+2l)^t .
\]
对 \(1\le j\le n\)，\(w_j\) 同时含有 \(j!\) 和下降阶乘 \((n)_{\underline j}\) 因子，故 \(w_jd_j\) 为整数。进一步 \(w_j\) 是 \(n\) 的倍数，且 \(jw_jd_j\) 是 \(n\) 的倍数。后者用 \(j\binom nj=n\binom{n-1}{j-1}\)，余下 \(\binom nj^2j!\) 仍足以清除调和数差的分母。因 \(l\equiv-j\bmod n\)，得到
\[
 X_n\equiv(1,0,0)^t,\quad Y_n\equiv(*,1,0)^t,\quad
 R_n\equiv(0,0,1)^t\pmod n.
\]
又因 \(\det B_n=1\)，
\[
 R_n=(n!)^2 U_n^{-t}e_2=n^2 B_n^t R_{n-1}.
\]
任意素数 \(p\le n\)，在不超过 \(n\) 的最后一个 \(p\) 的倍数处，向量 \(R\) 模 \(p\) 非零，其后转移矩阵模 \(p\) 均可逆。\(p>n\) 时从 \(R_0=e_2\) 直接传送即可。因此没有公素因子。

由此 \(X_n,Y_n\) 构成 \(R_n^\perp\cap\mathbb Z^3\) 的一组整基。具体地，取 \(Z\in\mathbb Z^3\) 使 \(R_n^tZ=1\)，则三列的行列式为 1。这也证明对任意有理数 \(c\)，
\[
 n!U_n(e_1+ce_0)=Y_n+(c-3H_n)X_n
\]
的最小正公分母恰为 \(\operatorname{den}(c-3H_n)\)，且清除此分母后的整数列本原。
