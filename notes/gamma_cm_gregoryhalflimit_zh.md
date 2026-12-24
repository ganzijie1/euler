# 分母对数上界的线性余项

在[统一排序](gamma_cm_gregoryhalf_zh.md)中可得到无穷多 \(N\)，使两个候选均满足
\[
 \log\operatorname{den}(S_i)\le \tfrac12 N\log N+O(N),\qquad
 |\gamma+S_i|\le \exp(-c N/\log N).
\]
仍有 \(L=1\) 与 \(S_0\ne S_1\)。

在 \(X\le n\le2X\) 上平均，取固定充分小的 \(\epsilon>0\)。对奇素数 \(p\le\epsilon X\)，要求 \(b=\lfloor n/p\rfloor,\ n\bmod p\ne p-1\)，没有 \(p^e\) 倍数 \(i,\ e\ge2\) 满足 \(i+e(p-1)\ge n\)，且 \(2^b\ne1\bmod p\)。这些条件保证唯一最大位置是 \(bp\)。遗漏比例为 \(O(1/p+1/\operatorname{ord}_p(2)+p/X)\)。

按 \(\log p/(p-1)\) 加权，平均遗漏总量为 \(O_\epsilon(1)\)。这里对 \(Y\le p<2Y\) 且阶小于 \(Y^{1/3}\) 的素数，素数对数和至多为
\(\sum_{j\le Y^{1/3}}\log(2^j-1)=O(Y^{2/3})\)。其余素数用阶的下界即可，按二倍区间求和收敛。故存在 \(n\) 使保留权重为 \(\log N+O(1)\)，使用了 \(\sum_{p\le x}\log p/(p-1)=\log x+O(1)\)，由 \(\log(\lfloor x\rfloor!)\) 的素数分解和 Chebyshev 估计即得。

修正到 \(r\le N/2-N/\log N\)。每个素数节省 \(N/(2(p-1))+O(1+N/((p-1)\log N))\) 层。通用上界为 \(N\log N+O(N)\)，故分母结论成立。

对 \(r\le N/4\)，取 \(a\) 为最接近 \(N/16\) 的奇数，每行模数至多 \(\exp(O(\epsilon X))\)，取 \(\epsilon\) 足够小即可。对 \(r>N/4\) 取 \(a\) 为最接近 \(N/(4\log N)\) 的奇数，单项实端范数至多 \(\exp(-cN/\log N)\)，由 \(t^{N-d(a+r)+1}(1-t)^{da-1},\ d=1,2\) 两个指数的下界可见。

后段每行模数的对数仅 \(O(\sqrt N\log^2 N)\)。小于等于 \(\sqrt n\) 的素数直接计数。较大素数满足
\(r=b+h(p-1)\)，其中 \(b<\sqrt n,\ 1\le h=O(\sqrt n)\)。固定 \(h\) 后 \(p\) 限于长度至多 \(\sqrt n/h\) 的区间，求和即得。因此模数所需的放大不影响估计。

