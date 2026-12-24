# Laguerre 复参数递推的周期系数

采用[复参数递推](gamma_cm_laguerrerayrec_zh.md)的上射线归一化。对 \(\Re s>-1\)，有
\[
 Y(s)-\gamma Q_L(s)=C(s)+e^{-1-2\pi i s}R(s).
\]
下射线对应把指数中的负号 \(-2\pi i s\) 改为正号。以下用积分说明解析延拓和周期系数的唯一性。

## 单积分

先设 \(-1<\Re s<0\)。记
\[
 T_s(v)=\frac1{\Gamma(-s)}\int_L e^{-u}u^{-s-1}(1-vu)^s\,du .
\]
则 \(Q_L(s)=T_s(1)\)，
\(K_L(s)=\int_0^1(T_s(1)-T_s(v))/(1-v)\,dv\)。
事实上把二项式展开与 Gamma 矩相乘给出 \(w_k(s)v^k\)。为保证所取求和相同，在普通 Borel 变换中将 \((-s)_k/k!\) 写为 beta 分布 \((-s,1+s)\) 的 k 阶矩，用[射线求和](gamma_cm_laguerrerayrec_zh.md)中相同的乘积换元即得。对一般参数，普通 Borel 变换为
\(\sum_k\binom sk^2(vu)^k\)，沿 L 的延拓及拉普拉斯积分在 s 上全纯。具体地，去掉前 h 项后，令 \(a=h-s\)。当 \(0<\Re a<1\) 时可用前文的双 beta 表示。跨过条带边界时也可直接在 T 的积分中分部积分 h 次，得到
\[
 T_s(v)=\frac{(-1)^h}{\Gamma(h-s)}
 \int_L u^{h-s-1}\partial_u^h[e^{-u}(1-vu)^s]\,du,\quad \Re s<h.
\]
对前文在 \(s=r+z\) 定义的尾项，也可直接对 \(T_s(v)\) 的被积式中 \((1-vu)^s\) 作 r 阶 Taylor 截断。余项为
\[
 \frac{(-s)_{r+1}}{(r+1)!}(vu)^{r+1}
 \int_0^1\frac{a^{-z}(1-a)^{r+z}}{\mathrm B(1-z,r+1+z)}\frac{da}{1-avu}.
\]
由二项式展开和解析延拓可见，代回即为前文的 \(w_{r+1}(s)v^{r+1}M(v)\)。这也直接验证了各条带上使用同一函数。

## 齐次解的行列式

记 \(q_s(\lambda)=\Gamma(1+s)\,{}_1F_1(-s;1;-\lambda)\)，并取
\[
 r_s(\lambda)=\Gamma(1+s)\int_0^\infty
 e^{-\lambda t}t^s(1+t)^{-s-1}\,dt .
\]
把上射线路径移至正轴并分成 1 前后两段。由 beta 积分和反射公式，
\[
 Q_L(s)=q_s(1)+\frac{e^{-2\pi i s}-1}{2\pi i e}R(s).
\]
在 1 之前直接展开 \(e^{-u}\)，在 1 之后令 \(u=1+t\)，此时 \(\arg(1-u)=-\pi\)。公式从上述条带延拓到右半平面。

对 \(\lambda>0\)，写 \(q=q_s(\lambda),\ f=e^{-\lambda}r_s(\lambda)\)。逐项求导或分部积分验证二者均满足
\[
 \lambda y''+(1+\lambda)y'-s y=0 .
\]
当 \(\lambda\downarrow0\)，有 \(q\to\Gamma(1+s)\)，且
\(f=O(1+|\log\lambda|),\ \lambda f'\to-\Gamma(1+s)\)，后式由令 \(v=\lambda t\) 得出。故
\(\lambda(q'f-qf')=e^{-\lambda}\Gamma(1+s)^2\)。
由级数和积分又得
\[
 q_{s+1}=(s+1+\lambda)q+\lambda q',\qquad
 e^{-\lambda}r_{s+1}=(s+1+\lambda)f+\lambda f'.
\]
取 \(\lambda=1\)，并利用 Q 中 R 的系数周期为 1，得到
\[
 Q_L(s+1)R(s)-Q_L(s)R(s+1)=\Gamma(1+s)^2 .
\]

## 周期函数的虚部

写 \(Z=Y-\gamma Q_L-C\)。上式行列式非零，故
\[
 b(s)=\frac{Q_L(s+1)Z(s)-Q_L(s)Z(s+1)}{\Gamma(1+s)^2}
\]
解析，且由[递推](gamma_cm_laguerrerayrec_zh.md)和解析延拓有 \(Z=bR\) 及 \(b(s+1)=b(s)\)。由周期性延拓为整函数。

对实数 \(-1<s<0\)，将 \(Y-\gamma Q_L\) 的单积分写成 \(T_s(1)\) 的被积函数乘以下列括号，再加实数 \((1+s)^{-2}\)。令 \(\psi=\Gamma'/\Gamma\)，有
\[
 J(u)=2H(s)-\gamma-\psi(-s)+\log\frac{u}{1-u}
 -\int_0^1\frac{1-((1-vu)/(1-u))^s}{1-v}\,dv .
\]
复幂从 u 的上半平面延拓，采用两个对数之差。对最后一项作 \(w=(1-vu)/(1-u)\) 的换元可知
\[
 J'(u)=\frac{1}{u(1-u)^{s+1}} .
\]
由 \(H(s)=\psi(1+s)+\gamma\) 和反射公式，\(J(u)-\log u\) 在零点趋于 \(H(s)-\pi\cot(\pi s)\)。因此
\[
 J(1)=H(s)-\pi\cot(\pi s)+
 \int_0^1\frac{(1-u)^{-s-1}-1}{u}du
 =-2\pi\cot(\pi s).
\]
在 \(u>1\) 的上岸，\(J(u)-J(1)\) 是 \(e^{i\pi(s+1)}\) 乘实数，乘上 \((1-u)^s\) 后为实数。故虚部只来自 \(J(1)\) 乘 Q 的虚部。1 处的小弧积分因 \(s>-1\) 而消失。于是
\[
 \Im b(s)=-2\pi\cot(\pi s)\frac{\sin^2(\pi s)}{\pi e}
 =-e^{-1}\sin(2\pi s).
\]

## 排除其余 Fourier 项

令 \(s=\sigma-iT,\ T>1,\ 0\le\sigma\le2\)。沿上射线 \(\arg(1-vu)\le0\)，且 \(|u^{-s}|=|u|^{-\sigma}e^{-\pi T/4}\)。用前述分部积分式取 \(h=4\)，结合竖直带上的 Stirling 公式，得 \(T_s(v)\) 及其 v 导数为 \(O((1+T)^A e^{\pi T/4})\)，A 固定。对 s 求导也满足此界，允许增大 A。因此 Q、K、Y 同样满足。C 由其级数在此带上一致有界。行列式公式遂给出
\[
 |b(\sigma-iT)|\ll (1+T)^{A'} e^{3\pi T/2}
 \qquad (0\le\sigma\le1).
\]
令 \(d(s)=b(s)-e^{-1-2\pi i s}\)。该整函数周期为 1，且在实轴上为实数。由反射原理，上下两个方向均有刚才的界。将 Fourier 系数的积分路径上下平移，因 \(3\pi/2<2\pi\)，全部非零频率的系数消失。最后 \(d(0)=0\)，故 d 恒为零。
