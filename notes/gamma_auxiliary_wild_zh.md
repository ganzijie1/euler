# 同时移动乘性特征与加性特征

固定奇素数 \(\ell\)，令 \(m\ge1\)，\(q=\ell^{m+1}\)。取 \(\lambda(x)=\log_\ell x/\log_\ell(1+\ell)\)，在 \(\ell\) 进单位上定义，模 \(\ell^m\) 只依赖于 \(x\bmod q\)。对 \(r\in(\mathbb Z/\ell^m)^\times\) 取本原特征
\[
 \chi_r(x)=\zeta_{\ell^m}^{r\lambda(x)},\qquad
 G_m(r)=\sum_{x\bmod q,\ \ell\nmid x}\chi_r(x)\zeta_q^x .
\]
若 \(\sigma_u(\zeta_q)=\zeta_q^u\)，则变更变量给出
\[
 \sigma_u G_m(r)=\zeta_{\ell^m}^{-ur\lambda(u)}G_m(ur).
\]
这个相位的指数在 \(m\) 上相容。高斯和本身是否满足范数相容性需要另行计算。

## 保持 Jacobi 商的相位调整

考察 \(G'_m(r)=\zeta_{\ell^m}^{h(r)}G_m(r)\)。对所有 \(r,s,r+s\) 均为单位的组合，若要求
\(G'_m(r)G'_m(s)/G'_m(r+s)=G_m(r)G_m(s)/G_m(r+s)\)，就有 \(h(r+s)=h(r)+h(s)\)。由 \(h(2)=2h(1)\)，沿正整数逐个前进，遇到 \(\ell\) 的倍数则加 2 跳过，知 \(h(r)=rh(1)\)。新相位多出的 \(uh(r)-h(ur)\) 等于零。所以保留这些商的相位调整不能去掉原相位，在 \(u=1+\ell\) 处其指数还是单位。

## 放宽 Jacobi 商的代价

若不要求保留这些商，取 \(h(r)=-r\lambda(r)\bmod\ell^{m-1}\)，这是良定义的，任取提升至模 \(\ell^m\)。则调整后的相位指数
\(uh(r)-h(ur)-ur\lambda(u)\) 被 \(\ell^{m-1}\) 整除。取 \(u=1+\ell^m\)，前两项之差模 \(\ell^m\) 为零，最后一项的赋值为 \(m-1\)。故此精度最佳。调整在低一层的 Jacobi 商上引入
\[
 (r+s)\lambda(r+s)-r\lambda(r)-s\lambda(s).
\]
例如取 \(r=s=1\) 得 \(2\lambda(2)\ne0\) 于 \(\mathbb Z_\ell\)，因为正整数 2 不是单位根。

在极限参数 \(r\in\mathbb Z_\ell^\times\) 上，连续函数 \(-r\lambda(r)\) 完全去掉相位，并且在定下 \(h(1)\) 后由代入 \(r=1\) 唯一决定。这解释了相容相位对 Jacobi 商的依赖，尚未把该作用传递到实 Gamma 的一次项。
