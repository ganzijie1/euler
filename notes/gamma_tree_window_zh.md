# 树函数部分和中大素数对消去对数的限制

将[反演级数](gamma_tree_coefficients_zh.md)前 \(m\) 项相加，得到
\[
 S_m=\frac1{m!}\sum_{j=1}^m(-1)^{m-j}\binom mj j^m(H_j-\log j).
\]
用 \(S_m-S_{m-1}=q_m\) 直接核验。由[半径](gamma_tree_radius_zh.md)知 \(\gamma-S_m=O(|\rho|^{-m}/\sqrt m)\)。

令 \(N/2<n\le N\)，取整数 \(a_n,\ldots,a_N\)，其中 \(a_n\ne0\)。要消去 \(\sum a_m S_m\) 中的所有对数，必须对每个 \(N/2<p\le N\) 的素数有
\[
 P(p)=0,\qquad
 P(X)=\sum_{m=n}^N a_m(-X)^{m-n}\prod_{l=m+1}^N(l-X).
\]
事实上这些素数的倍数只有自身，且素数对数在有理数上线性无关。提出 \((-1)^{n-p}p^n/(p!(N-p)!)\) 后便得到上式。因 \(P(0)=a_n N!/n!\ne0\)，得到
\[
 N-n\ge\pi(N)-\pi(N/2),\qquad
 \prod_{N/2<p\le n}p\ \mid\ a_n .
\]
因此长度小于 \((1/2-o(1))N/\log N\) 的窗口不能消去所有对数。更宽的窗口中也需要 \(\log|a_n|\ge n-N/2+o(N)\)。
