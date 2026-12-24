# 指数曲线的局部取值范数和

在[低次数定义](gamma_ein_blockjet_zh.md)中仅保留 \(x,e^{-x}\)，以 \(I_p(D,k)\) 表示相应范数。对 \(100\sqrt{k}\le D\le k\) 有
\[
 \sum_p\log I_p(D,k)=k\log D+O(k).
\]

令 \(L=\lceil4(k+1)/D\rceil\)。对 \(p\le L\)，[部分分式构造](gamma_ein_lowdegree_zh.md)给出净贡献至少 \(-O(k)\)，见[分块计算](gamma_ein_blockjet_zh.md)。对 \(p>L\)，把节点数改为
\[
 L_p=\min(p,\lceil\sqrt{k+1}\rceil)
\]
并仍取尽可能均衡的重数，记最大重数为 \(R_p\)。此时 \(L_p+R_p\le D\)，且节点模 \(p\) 互异。部分分式的系数为 \(p\) 整，至多清除一个 \((R_p-1)!\) 的 \(p\) 部分即可。对于 \(p\ge\lceil\sqrt{k+1}\rceil\) 无需清除，其余素数的费用总计至多
\[
 \sum_{L<p<\sqrt{k+1}}\frac{k+1}{p(p-1)}\log p=O(k).
\]
故下界为 \(\sum_{p>L}v_p(k!)\log p-O(k)=k\log D-O(k)\)。

上界同样分两段。对 \(p>L\) 用阶乘分母 \(k!\)。对 \(p\le L\) 换参数 \(t=1-e^{-x}\)，则
\[
 U=1-t,\qquad x=\sum_{n\ge1} t^n/n.
\]
由于消失阶至少 \(k\)，换元不改变第 \(k\) 项系数。每个整系数单项式代入后，系数分母至多来自 \(D\) 个正整数之积，这些整数的和至多 \(k\)。因此每个这样的素数贡献至多 \(D\log(1+k/D)\)，合计 \(O(k)\)。于是得证。

在 \(D=\lceil k/\log k\rceil\) 时，纯指数的主项为 \(k\log k\)，加入 \(\operatorname{Ein}\) 后主项上升为 \(2k\log k\)。原点上对数换参使指数变成多项式，但
\[
 \frac{d}{dt}\operatorname{Ein}(-\log(1-t))=
 \frac{t}{(1-t)(-\log(1-t))}
\]
在 \(p\) 进单位开圆盘内非平凡 \(p\) 次单位根对应的 \(t\) 处有极点，故该换元的上界不能直接用于新坐标。
