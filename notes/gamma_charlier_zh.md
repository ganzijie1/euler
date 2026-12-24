# Charlier 展开的精确余项与二进分母

令 \(n\ge2\)，
\[
 c_j=j![z^j]e^z(1-z/n)^n,\quad
 A_n=H_n+\sum_{j=1}^n c_j/j,\quad
 E_n=A_n-\gamma-\log n .
\]
系数满足 \(c_0=1,c_1=0,c_{j+1}=(j/n)(c_j-c_{j-1})\)。有
\[
 E_n=\frac{c_{n-1}}{n+1}+O((|c_n|+|c_{n-1}|)/n^2).
\]

## 余项

记 \(P(z)=\sum_{j=0}^n c_jz^j/j!\)，\(F(z)=e^{-z}P(z)-(1-z/n)_+^n\)。由调和数积分和指数积分，
\[
 E_n=\int_0^\infty F(z)\frac{dz}z,\qquad
 (n-z)F'+nF=e^{-z}\frac{z^n}{n!}(zc_n-nc_{n+1}).
\]
取
\[
 g(z)=\int_0^1\frac{u^n}{n+(z-n)u}\,du .
\]
直接微分得 \((n+1)g-(n-z)g'=1/z\)。分部积分（原点仅有对数奇性）给出
\[
 E_n=\mathbb E[(Zc_n-nc_{n+1})g(Z)],\quad Z\sim\Gamma(n+1,1).
\]
对 \(0<u<1\)，有 \(|Z/(n+(Z-n)u)-1|\le (1-u)|Z-n|(1/Z+1/n)\)，而 \(1/(n+(Z-n)u)\le 1/Z+1/n\)。用 \(Z\) 的正负一、二阶矩并积分得 \(\mathbb E[Zg(Z)]=1/(n+1)+O(n^{-2})\)，\(n\mathbb E[g(Z)]=1/(n+1)+O(n^{-2})\)。再用递推得所述估计。

## 两个复鞍点

令 \(\beta=\sqrt3/2-2\pi/3\)。对 \(r=0,1\)，
\[
 c_{n-r}=2\cdot3^{-1/4}e^{-n/2}
 \left(\cos(n\beta+r\pi/3-\pi/12)+O(1/n)\right).
\]
沿 \(|z|=n\) 作 Cauchy 积分，除去 \((n-r)!/n^{n-r}\) 后的相位为
\(\phi(t)=e^{it}+\log(1-e^{it})-it\)，振幅 \(e^{irt}\)。实部仅在 \(\pm\pi/3\) 最大。在正鞍点有 \(\phi=1/2+i\beta,\phi'=0,\phi''=-\sqrt3 e^{i\pi/6}\)，另一侧取共轭。二阶高斯积分和 Stirling 公式给出结论，三次奇项在对称积分中抵消。

## 二次幂

若 \(n=2^h\)，则
\[
 v_2(A_n)=-nh+v_2((n-1)!).
\]
对 \(2\le j\le n\)，展开 \(n^j c_j\) 得 \(\sum_{i=0}^j(-1)^i\binom ji n^{j-i}(n)_i\)，这里用下降阶乘。末项赋值 \(h+v_2((j-1)!)\) 严格最小，因每个 \(1\le k<n\) 都有 \(v_2(n-k)=v_2(k)<h\)。再除以 \(j n^j\)，与末项 \(j=n\) 比较，赋值差为
\[
 (n-j)h-\sum_{k=j}^{n-1}v_2(k)+h-v_2(j)>0 \quad(j<n).
\]
调和数的赋值也较大，故公式成立。
