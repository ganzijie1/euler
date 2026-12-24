# 有理代入并拆分素数对数后的误差下界

固定既约有理数 \(a/b\)，\(b>0\)。将[前节](gamma_openai_gammapolesrate_zh.md)的多项式 \(Q_{m,n}\) 中的 X 换成
\[
a/b+\sum_{\ell\mid m,\ \ell\ {\rm prime}}v_\ell(m)L_\ell
\]
并把 \(L_\ell,Y,Z_j\) 当作独立变量，记所得形式系数公分母为 D。则
\[
\inf_{m\ge1}\big[D(1-q_{m,n}(\gamma))\big]^{1/n}\asymp_b\log n .
\]
这个式子的误差仍在真实 \(\gamma\) 计算。若 \(\gamma=a/b\)，它正好是代入实际周期后的误差。上界来自 \(D\mid b^n D_{m,n}\)。

## 保住阶乘的主要部分

对每个奇素数 \(p\le n\)，写 \(n=kp+r,\ 0\le r<p\)。若 \(m\ge2\)，令 \(g=\gcd_{\ell\mid m}v_\ell(m)\)，选取某个素数 \(\ell\mid m\) 满足 \(v_p(v_\ell(m))=v_p(g)\)。考察 \(Z_p^kL_\ell^r\)。它的权已用完 n，故其系数为
\[
\frac{v_\ell(m)^r}{p^k k!r!}.
\]
从而 \(v_p(D)\ge v_p(n!)-r v_p(g)\)。舍弃素数 2 损失至多 \(n\log2\)。当 \(2\le m\le n\log n\)，因 \(g\le\log_2 m\)，总计损失至多 \(n\log2+g\log g=O(n)\)。

## 再取得来自 m 的分母

令 \(n/\log n\le m\le n\log n\)。取 \(p>\max(2,m/n)\) 且 \(p\nmid bg\)。将除某个 \(L_\ell\) 外的其他对数置零，取 \(p\nmid v_\ell(m)\)。此时 X 的替换在 \(\mathbb Z_{(p)}\) 上有仿射逆，原分母的 p 部分完全保留。故对这些 p，可把前节的
\(v_p(m!)-v_p(n!/(n-\lfloor m/p\rfloor)!)\)
加入阶乘估计。被跳过的素数均 \(\ll_b\log n\)，损失至多 \(O_b(m(1+\log^2\log n))\)。因此
\[
\log D\ge \log(n!)-O(n)+(1-o(1))m\log m .
\]
与前节的解析下界合并即得所求。若 \(2\le m<n/\log n\)，第一段已足够。

对 \(m>n\log n\)，保留前节固定 J 个大素数区间中的估计，因这些素数大于 \(bg\) 而有仿射逆。其它素数在 \(n!\) 上的损失可粗估为 \(\log n!\)。于是
\[
\log(D/n!)\ge m\sum_{j\le J}1/(j+1)+o_J(m)-\log n! .
\]
固定 J 使和大于 3，结合解析下界足够。

最后 \(m=1\) 时写 \(n=3k+2r\)，其中 \(0\le r\le2\)，n 充分大。取权 n 的 \(Z_3^k Y^r\)，其系数为固定非零有理数（仅依赖 r）除以 \(3^k k!\)。故 \(D^{1/n}\gg n^{1/3}\)。前节取 \(a=n/m\) 的积分估计表明此时误差的 n 次根有正常数下界。

以上论证不需要假设这些周期代数独立。它处理的是指定坐标中的形式分母。对不同 m 或 n 的联合消去仍需另作分析。
