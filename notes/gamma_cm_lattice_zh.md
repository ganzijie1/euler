# 调和数给出的方格子同源与无理性

设
\[
 r_n=2H_n-H_{n^2}-1/n,\qquad
 \Lambda_n=n\mathbb Z+(nr_n+i)\mathbb Z,\qquad
 g(\Lambda)=\sum_{\omega\in\Lambda,\ \omega\ne0}\omega^{-4}.
\]
则 \(r_n=\gamma-2/(3n^2)+O(n^{-4})\)，由 Euler–Maclaurin 公式即得。记方格子为 \(\Lambda_*=\mathbb Z+i\mathbb Z\)，取 \(A_n=g(\Lambda_n)/g(\Lambda_*)\)。有
\[
 A_n\in\overline{\mathbb Q},\qquad
 \lim_{n\to\infty} A_n=
 \begin{cases}
 0&\gamma\notin\mathbb Q,\\
 2\zeta(4)/(b^4g(\Lambda_*))&\gamma=a/b,\ (a,b)=1,\ b>0 .
 \end{cases}
\]

## 极限

把格点写成 \(n(k+lr_n)+il\)。对固定的非零整数 \(l\)，除了使实部绝对值最小的下标外，其余项绝对值和为 \(O(1/(n|l|^3))\)，由对 \((x^2+l^2)^{-2}\) 的积分比较得到。最近项绝对值至多 \(|l|^{-4}\)。当 \(l\gamma\) 非整数时该项趋于零，否则趋于 \(l^{-4}\)。用支配收敛，再加入 \(l=0\) 的 \(O(n^{-4})\) 项即得。

## 化成一个固定椭圆曲线的挠点和

写 \(r_n=a_n/b_n\) 既约，\(L=nb_n\)。则 \(L\Lambda_*\subseteq\Lambda_n\)，因为 \(Li=nb_n(nr_n+i)-n^2a_n\)。令
\(K_n=L^{-1}\Lambda_n/\Lambda_*\)，阶为 \(nb_n^2\)。
按陪集求和得到
\[
 A_n=L^{-4}\left[1+60\sum_{z\in K_n\setminus\{0\}}
 \left(\frac{\wp(z,\Lambda_*)^2}{g_2(\Lambda_*)}-\frac1{12}\right)\right].
\]
这里 \(g_2=60g,\ g_3=0\)，用到 \(\wp''/6=\wp^2-g_2/12\)。参见 [DLMF 的格子展开](https://dlmf.nist.gov/23.2)与[微分方程](https://dlmf.nist.gov/23.3)。方格子的 \(g_2\ne0\)，因为 \(g_3=0\) 且判别式非零。把格子缩放至 \(g_2=1\) 后，括号中的第一项是代数曲线 \(y^2=4x^3-x\) 上挠点的横坐标平方。由[椭圆曲线加法公式](https://dlmf.nist.gov/23.20)，乘法映射在有理数上定义，挠点坐标为代数数。因此每个 \(A_n\) 为代数数。

## 短向量控制

记 \(\lambda_n\) 为最短非零格向量 \(w\) 的长度。该向量原始，可补成格基。平行于它的格线间距为 \(n/\lambda_n\)。从第二个基向量减去最近的整数倍 \(w\)，即得 \(\lambda_n^2\le2n/\sqrt3\)。在非中心格线上按步长 \(\lambda_n\) 作积分比较，有
\[
 g(\Lambda_n)=2\zeta(4)w^{-4}+O(\lambda_n^2/n^3).
\]
确实，第 \(k\) 条线贡献的绝对值至多为常数乘以
\((\lambda_n/(kn))^4+\lambda_n^2/(k^3n^3)\)。因此即使允许不同方向相消，主项在 \(\lambda_n=o(\sqrt n)\) 时仍可检测。无理性等价于 \(\lambda_n\to\infty\)。尚缺的是对给定实嵌入的衰减估计，单有代数性没有给出它。
