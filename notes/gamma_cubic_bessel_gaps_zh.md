# 任意连续未改区间的长度

在[稀疏修改模型](gamma_cubic_bessel_sparse_zh.md)中，每段连续未改区间的长度均为 \(O(x/\log x)\)。因此需要至少 \(\gg\log x\) 个改动位置。下文用到的所有常数允许依赖模型中的指数高度常数。

## 从间隔左端重新归一化

取 \(x=2^\ell,\ N=4x\)，令 \(w_j=x^{3j}/(j!)^3\)。将比值等式乘以公共分母，得到
\[
 \sum_{j=0}^N c_j w_j=0,\qquad c_j\in\mathbb Z,\quad |c_j|\le e^{O(x)}.
\]
在任一连续未改区间 \(r\le j<r+g\) 上，\(c_j=a+bH_j\)，其中 \(a,b\) 为不全为零的整数且大小至多 \(e^{O(x)}\)。

置 \(u=w_r^{-1}\sum_{j<r}c_jw_j\)。由左边的和式知其分母为二幂，实绝对值至多 \(e^{O(x)}\)，因为 \(r!\le(4x)^r\)。由右边的和式
\[
 u=-\sum_{j\ge r} c_j x^{3(j-r)}(r!/j!)^3
\]
又知 \(v_2(u)\ge-3N\)。故 \(u\) 的分子分母均至多 \(e^{O(x)}\)。

令
\[
 F_r(z)=\sum_{j\ge0}\left(\frac{r!}{(r+j)!}\right)^3 z^j,\qquad
 G_r(z)=\sum_{j\ge0} H_{r+j}\left(\frac{r!}{(r+j)!}\right)^3 z^j .
\]
在二进意义下有
\[
 v_2\left(u+a F_r(x^3)+bG_r(x^3)\right)\ge 3g\ell-O(x).
\]
这是因为未改区间恰好匹配前 \(g\) 项，后续级数和有限的其余项均满足该赋值界。

## 移位系统的秩

置 \(D=\theta+r\)，取列
\[
 Y=(1,F_r,DF_r,D^2F_r,G_r,DG_r,D^2G_r)^t.
\]
有
\[
 D^3 F_r=zF_r+r^3,\qquad
 D^3 G_r=zG_r+D^2F_r+r^3H_r-r^2 .
\]
常数矩阵的特征值为零一次、\(-r\) 六次。列的坐标在 \(\mathbb C(z)\) 上独立，因为用原函数减去前 \(r\) 项再乘 \((r!)^3z^{-r}\) 即得移位函数。可应用[不同正尺度的独立性](gamma_ein_hp_tensor_sl3_zh.md)。

沿用[外积证明](gamma_cubic_bessel_tensor_zh.md)。若稳定行空间的秩为 \(s\)，则原始外积的 \(\lambda(0)\) 属于 \(\{-sr,-(s-1)r\}\)。收缩后若原点消失阶为 \(t\)，则 \(\lambda(0)-t\) 是 \(s-1\) 次外积的特征值，至少为 \(-(s-1)r\)。所以仍有 \(t=0\)。该论证只用到特征值，不要求矩阵可对角化。

## 统一估计

只需处理 \(g\) 充分大。取 \(m=\lfloor g/7\rfloor,\ \eta=1/100,\ L=\lfloor(7-\eta)m\rfloor\)。写 \(Y=\sum y_j z^j/(j!)^3\)。当 \(j\le L\) 时，系数中的阶乘比变为 \(\binom{r+j}j^{-3}\)。这些二项式系数均整除 \(\operatorname{lcm}(1,\ldots,4x+1)\)，因为在素数 \(p\) 处的赋值至多为 \(\lfloor\log_p(r+j)\rfloor\)，可用阶乘赋值公式逐层看出。故公共分母与绝对值均至多 \(e^{O(x)}\)。按前文抽屉原理，初行系数按 \((m!/j!)^3\) 加权前的高度至多 \(e^{O(x)}\)。

上述秩论证提供七个独立行，行号之和至多 \(42+7m-L\)。为控制递推中的 \(r^3H_r-r^2\)，注意系统矩阵仅第一列有非整项，而首行恒零。故无论递推多少次，都只需统一乘一次 \(\operatorname{lcm}(1,\ldots,4x+1)\) 即可整化。代入 \(z=x^3\) 后每次递推的实范数放大至多 \(O(x^3\log(2x))\)。

取 \(T\) 为 \(u+a F_r+bG_r\) 清分母后的整数行。取六个辅助行配之。每行与 \(Y(x^3)\) 的内积赋值至少为 \(3L\ell-O(x)\)。故非零整数行列式满足
\[
 3L\log x-O(x)\le\log|\det|
 \le 18m\log x+(42+7m-L)\log(O(x^3\log(2x)))+O(x).
\]
代入 \(L\)，得 \(m\log x\ll x\)，即 \(g\ll x/\log x\)。
