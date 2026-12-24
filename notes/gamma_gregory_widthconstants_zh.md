# 一次矩可变区间的两个渐近常数

沿用[有限矩区间](gamma_gregory_momentwidth_zh.md)的符号。两侧宽度满足
\[
 \gamma-\inf J_n\sim\frac{1}{n^2\log^2 n},\qquad
 \sup J_n-\gamma\sim\frac{2}{n^2\log^{3/2} n}.
\]
以下给出推导。

## 零点处的三个极值

令 \(\lambda_k(\sigma)\) 为 \(\deg P\le k,\ P(0)=1\) 时 \(\int P^2d\sigma\) 的最小值，记 \(l=\log k\)。对 \(\alpha=0,1\) 有
\[
 \lambda_k(x^{\alpha+1}\omega)\sim
 \frac{c_\alpha}{4k^{2\alpha+2}l^2},\qquad c_0=1,\quad c_1=2.
\]
先看 \(x^\alpha dx\) 的极值。用 Gram 矩阵 \((1/(i+j+\alpha+1))_{0\le i,j\le k}\) 的行列式除以删去首行首列的行列式，Cauchy 行列式公式给出
\[
 \frac{1}{\alpha+1}\prod_{j=1}^k\left(\frac{j}{j+\alpha+1}\right)^2\sim c_\alpha k^{-2\alpha-2}.
\]

固定 \(0<\epsilon<1\)。在 \(x\ge k^{-2-\epsilon}\) 上 \(x\,d\omega/dx\) 至少为 \((1-o(1))/((2+\epsilon)^2l^2)\)，由零端渐近及其余部分的正下界得到。对任意 k 次以内的多项式，Markov 不等式给出
\[
 \|P\|_\infty^2\ll k^{2\alpha+2}\int P^2 x^\alpha dx
\]
因为最大值附近长度为常数倍 \(k^{-2}\) 的区间内模长至少为最大值的一半。因此略去 \(x<k^{-2-\epsilon}\) 损失的模型积分比例为 \(o(1)\)。得到下界。

上界取模型测度下次数 \(k-o(k)\) 的极小多项式，其一致范数由上式知有界。乘以
\[
 \left(\frac{\sin(m\theta/2)}{m\sin(\theta/2)}\right)^{2r},
 \quad x=\sin^2(\theta/2),\quad m=\lfloor k^{1-\epsilon/4}\rfloor
\]
并事先预留 \(r(m-1)\) 次。固定 r 足够大时，在 \(x\ge k^{-2+\epsilon}\) 上平方衰减至少为 \(O_\epsilon(k^{-r\epsilon})\)。其余区间用 \(x\,d\omega/dx\le(1+o(1))/((2-\epsilon)^2l^2)\)。再令 \(\epsilon\downarrow0\) 得证。

还有 \(\lambda_k(\omega)\sim1/(2l)\)。上界用同样的局部化因子乘常数 1 即可，因为 \(\omega([0,u])\sim1/\log(1/u)\)。下界对极小多项式 P 用[角变量导数估计](gamma_gregory_momentwidth_zh.md)，对 \(P^2\) 得角变量二阶导数在零点附近为 \(O(k^2 l)\)，所以在 \(0\le x\le k^{-2-\epsilon}\) 上 \(P^2=1+o(1)\)。该段质量给出下界。

## 极小多项式的导数

记最后一个极小多项式为 R。取
\[
 B(x)=\left(\frac{\sin(k\theta/2)}{k\sin(\theta/2)}\right)^2.
\]
有 \(B(0)=1,\ |B|\le1,\ B'(0)=O(k^2)\)，且 \(\int B^2d\omega\sim1/(2l)\)。最后一点仍可在 \(k^{-2+\epsilon}\) 处分段，外侧仅需 \(O(k^{-2\epsilon})=o(1/l)\)。因 R 正交于所有次数不超过 k 且常数项为零的多项式，
\[
 \int (B-R)^2d\omega=o(1/l).
\]
把差除以 x，按 \(x^2\omega\) 的极值界得到
\[
 |B'(0)-R'(0)|^2\le o(1/l)/\lambda_{k-1}(x^2\omega)=o(k^4l).
\]
故 \(R'(0)=o(k^2\sqrt l)\)。

## 两个方向

取 \(n=2k+1\)。由[奇数次分解](gamma_gregory_momentwidth_zh.md)，测试 \(xP^2\) 给出下偏移至多 \(\lambda_k(x\omega)\)。为证明匹配下界，可改用相邻的偶数次。对 \(n=2k\)，由同一 Lukács 定理，需测试 \(V^2\) 与 \(x(1-x)U^2\)，次数分别满足 \(\deg V\le k,\deg U\le k-1\)。后一项要求
\[
 T-\gamma\ge-\lambda_{k-1}(x(1-x)\omega).
\]
这个极值夹在 \(\lambda_k(x\omega)\) 与 \(\lambda_{k-1}(x\omega)\) 之间，因下界可用 \((1-x)U\) 测试。

写 \(\delta=T-\gamma\)。第一项在 \(V(0)=0\) 时自动非负，其余可归一化为 \(V(0)=1\)，写成 \(V=R+xA\)。于是最小值为
\[
 \lambda_k(\omega)+2\delta R'(0)-\delta^2/\lambda_{k-1}(x^2\omega).
\]
这是将 \(\int x^2A^2d\omega+2\delta A(0)\) 先对指定常数项优化再对常数项优化的结果。两根分别渐近于
\[
 \pm\sqrt{\lambda_k(\omega)\lambda_{k-1}(x^2\omega)}
 \sim\pm\frac{1}{2k^2 l^{3/2}}.
\]
负根的绝对值大于前述下偏移界。合并即得偶数次结论，奇数次由相邻偶数次夹逼。
