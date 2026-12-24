# 二重极点的正 Binet 核

记 \(d\mu(x)=dx/(e^{2\pi\sqrt x}-1)\)。由[Binet 公式](gamma_pade_binet.md)及关于正参数求导，
\[
 \int\frac{d\mu(x)}{x+n^2}=\log n+\gamma-H_n+\frac1{2n},
\qquad
 \int\frac{d\mu(x)}{(x+n^2)^2}
 =\frac1{2n}\left(\zeta(2)-H_{n-1}^{(2)}-\frac1n-\frac1{2n^2}\right).
\]
因此取有理函数
\[
 R(x)=\sum_n\left(\frac{w_n}{x+n^2}+\frac{v_n}{(x+n^2)^2}\right)
\]
及有理系数，施加 \(\sum w_n v_p(n)=0\) 对所有素数成立并令 \(\sum v_n/n=0\)。则积分为 \(b\gamma-a\)，\(b=\sum w_n\)，\(a\) 有理。若 \(R\) 在正半轴非负且非零，积分严格为正。

取 \(R=(x+c)(\sum_n r_n/(x+n^2))^2\) 即自动非负，只须
\[
 c=\frac{\sum n r_n^2}{\sum r_n^2/n}
\]
便能消去 \(\zeta(2)\)。简单极点的系数为
\(w_n=r_n^2+2(c-n^2)r_n\sum_{j\ne n}r_j/(j^2-n^2)\)，还须单独检验各对数系数。

