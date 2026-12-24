# 两条路径在几何数列上的差分

令 \(y>0\)，在[归一化路径积分](gamma_cm_dickmantransfer_zh.md)中取 \(x=1/y\)，记
\[
 F_\pm(y,u)=e^y J_\pm(u)/y,\qquad
 B_s(y)=\sum_{n\ge1}\frac{y^n}{n!\, n^s}.
\]
则在 u 为 0 的邻域有
\[
 F_\pm(y,u)=
 \frac{\Gamma(1-u)\exp(u(\log y\pm i\pi))-1}{u}
 +\sum_{n\ge1}\frac{y^n}{n!(n-u)} .
\]
事实上令 \(t=yv\) 后直接求导得 \(y\partial_y F_\pm=u F_\pm+e^y\)。对 \(-1<\Re u<0\)，先乘 \(y^{-u}\) 再令 \(y\to0^+\)，路径积分给出
\((\pi\cot(\pi u)\pm i\pi)/\Gamma(1+u)\)，由反射公式等于 \(\Gamma(1-u)e^{\pm i\pi u}/u\)。此处主值可把 1 两侧配对，展开几何级数后得到余切的部分分式。最后解析延拓至 0。

固定整数 \(b\ge2\)，取 \(y=b^j,\ j\ge0,\ L=\log b\)。令
\[
 X_{j,r}^\pm=[u^r]F_\pm(b^j,u),\qquad
 D_{j,r}=(X_{j,r}^+-X_{j,r}^-)/(2\pi i).
\]
以 \(\Delta\) 表示 j 的前向差分。对 \(r\ge0\) 有
\[
 \Delta^{r+2}X_{j,r}^\pm=\Delta^{r+2}B_{r+1}(b^j),
 \qquad\Delta^{r+1}X_{j,r}^\pm=L^{r+1}+\Delta^{r+1}B_{r+1}(b^j).
\]
所有 \(\Delta^{r+2}X_{j,r}^+\)（任意不同的 \(j,r\)）在 \(\overline{\mathbb Q}(e)\) 上代数独立。事实上[有限端点的原函数论证](gamma_mixed_moments.md)换成正整数指数后给出全部 \(B_{r+1}(b^j)\) 的联合独立性。各阶差分是分块的满行秩有理线性变换。

路径差则为 \(D_{j,r}=[u^r]e^{jLu}/\Gamma(1+u)\)。于是
\[
 \Delta^r D_{j,r}=L^r,\qquad
 \Delta^{r-1}D_{j,r}
 =L^{r-1}(\gamma+(j+(r-1)/2)L)\quad(r\ge1).
\]
第二式取 \((e^{Lu}-1)^{r-1}\) 的前两项即可。因而
\[
 2\Delta^{r-1}D_{j,r}-(2j+r-1)\Delta^rD_{j,r}
 =2\gamma L^{r-1}.
\]
取这些组合与 \(\Delta^{r-1}D_{j,r-1}\) 相除，只是重复得到 \(2\gamma\)。增加尺度数并未把此方向变成独立的 E 函数值。
[路径数值核验](verify_gamma_cm_dickmanpathscale.py) 用 24 次复路径积分核对展开式，并检查 42 个差分。
