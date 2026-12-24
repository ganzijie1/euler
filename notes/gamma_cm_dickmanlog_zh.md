# 对欧拉常数本身的有理上界

使用[矩阵上下界](gamma_cm_dickmanbounds_zh.md)中的有理泛函 C。设 \(\beta=e^\gamma,\ \alpha=\beta-1\)，已知 \(1/2<\alpha<1\)。对奇数 k 令
\[
 H_k(t)=\sum_{j=1}^k\frac{(-1)^{j-1}}j(t-1)^j,\qquad
 U_k(P)=\frac{C(H_kP^2)}{C(P^2)},\quad C(P^2)>0.
\]
所有有理系数 P 都给出严格的有理上界。事实上
\[
 U_k(P)-\gamma=
 \int_0^\alpha\frac{s^k}{1+s}\,ds+
 \frac{\int_0^1[H_k(\beta)-H_k(\beta v)]P(\beta v)^2d\nu(v)}
 {P(\beta)^2-\int_0^1 P(\beta v)^2d\nu(v)} .
\]
由 \(H'_k(t)=(1+(t-1)^k)/t\)，在 \([0,\beta]\) 上有 \(1/\beta\le H'_k\le k+1\)。第一项至少为 \(\alpha^{k+1}/(\beta(k+1))\)。第二项至少为 \((u_m-\beta)/\beta\)，其中 m 为 P 的次数。反向取[上一节](gamma_cm_dickmanbounds_zh.md)的正核多项式，在 \(v\ge1/\beta\) 处 \(H'_k\le2\)，其余部分用 \(H_k(\beta)-H_k(0)=O(\log(2k))\) 及 \(P(\beta v)^2=O(m^{-8})\)。用有理系数任意逼近所用实系数，得到对奇数 \(1\le k\le m\)
\[
 \inf_{\deg P\le m}(U_k(P)-\gamma)
 \asymp \alpha^k/k+1/(m^2\log^2 m).
\]

## 首项为奇数时的二进障碍

设 \(P\in\mathbb Z[t]\) 次数 m，首项系数为奇数，并取 \(k=2^l-1\)。由[二进赋值](gamma_cm_dickmaninverse_zh.md)有
\[
 v_2(c_i)=1-i+2v_2(i)\quad(i>0).
\]
故 \(v_2(C(P^2))\ge 2-2m\)。对分子，第 k 项的最高次 \(2m+k\) 给出赋值 \(1-2m-k\)。所有低次贡献赋值都更高。具体地，第 \(j<k\) 项令 \(b=k-j\)，则
\(v_2(j)=v_2(1+b)\le b\)，仅在 \(b=1\) 时可取等号。这时 \(2m+j\) 是偶数，赋值至少再提高 2。即使计入每项的低次幂，最高项仍是唯一贡献最小赋值的项。

因此上界的最简分母至少被 \(2^{k+1}\) 整除。单独第一项误差乘分母就至少为
\((2\alpha)^{k+1}/(\beta(k+1))\)，随 k 趋于无穷。这个构造还不能给出清分母后趋零的线性式。
## 两个零点的修正

取偶数 k，令 \(D(t)=(t-1)(2t-3)\)，
\[
 H(t)=\int_1^t\frac{1+(s-1)(D(s)/3)^k}{s}\,ds.
\]
分子在 0 为零，故 H 是有理多项式。对 \(0\le t\le\beta\) 有 \(|D(t)|\le3\)，H 递增，且
\[
 H(\beta)-\gamma=\int_0^\alpha\frac{x}{1+x}\left(\frac{x(2x-1)}3\right)^k dx
 \asymp k^{-1}\left(\frac{\alpha(2\alpha-1)}3\right)^k .
\]
因为 \(x\in[0,1/2]\) 上绝对值的最大分子为 \(1/8\)，而右端的分子大于 \(1/8\) 且导数为正。相同的正测度论证给出严格上界 \(U=C(HP^2)/C(P^2)\)。

考察整数多项式 P，次数 m，首项不被 6 整除。换元 \(y=2t\) 后，\(D(t)=(y-2)(y-3)/2\)，所以 \(2^{k+1} y(d/dy)H(y/2)\) 的系数在 2 处整。\(H(y/2)\) 本身的系数二进赋值至少 \(-k-1-\lfloor\log_2(2k+1)\rfloor\)，用 \(H(1)=0\) 也控制常数项。因此
\[
 v_2(C(HP^2))\ge-2m-k-\lfloor\log_2(2k+1)\rfloor .
\]
这只是分子泛函的下界，除以 \(C(P^2)\) 后还要考虑后者的实际赋值。

取 \(2k+1=3^{2r}\)，\(3\mid m+k\)。令 \(N=2m+2k\)。最高项系数赋值为 \(-k-2r\)，其余系数不低于此值。由[反演估计](gamma_cm_dickmaninverse_zh.md)，\(c_{N+1}\) 的三进赋值为 \(-v_3(N!)-N/3\)，其余下标均严格较大。故
\[
 -v_3(U)\ge k+2r+v_3(N!/(2m-1)!)+N/3-\lfloor(2m-1)/3\rfloor
 \ge (8/3)k-O(\log k).
\]
末步用阶乘商被 \((2k+1)!\) 整除。因 \(3^{8/3}\alpha(2\alpha-1)/3>1\)，在此子列三进部分已使分母乘误差趋于无穷。


