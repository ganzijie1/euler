# 只用平方格点的对数误差有固定符号

取[带宽极限](gamma_dwork_logisticlimitlog_zh.md)的 \(\sigma=\pi\)，即 \(c=4/\pi^2\)。只保留 \(j=n^2,\ n\ge0\)，则第一组方程唯一确定这些权重
\[
 w_n=\frac{2-1_{n=0}}{\pi}\int_0^\pi\frac{t\cos(nt)}{\sinh t}\,dt .
\]
写 \(d(t)=\operatorname{dist}(t,2\pi\mathbb Z),\ \rho(t)=t/\sinh t\)。由两次分部积分 \(w_n=O(n^{-2})\)，故余弦级数绝对收敛到 \(\rho(d(t))\)。对数矩的误差为
\[
 -\gamma-\sum_{n\ge0}w_n\ell(n)
 =\int_\pi^\infty\frac{e^{-t}}t(\rho(d(t))-\rho(t))\,dt
 =:\Delta>0 .
\]
这里用了
\(\ell(x)=-\log2+\int_0^\infty e^{-t}(1-\cos(tx))dt/t\)，换序由 \(\sum |w_n|\log(2+n)<\infty\) 保证。正性来自 \(\rho\) 在正轴上严格递减。

## 多一个非平方格点

取非平方正整数 a，\(x=\sqrt a\)。将 \(\cos(xt)\) 在 \([0,\pi]\) 上的余弦系数记为
\[
 v_n(x)=\frac{2-1_{n=0}}{\pi}
 \frac{(-1)^nx\sin(\pi x)}{x^2-n^2}.
\]
在 a 处增加权重 r，在平方格点改用 \(w_n-rv_n(x)\)，这正好参数化全部低频解。其对数矩增加 \(rB(x)\)，其中
\[
 B(x)=\ell(x)-\sum_n v_n(x)\ell(n)
 =x\sin(\pi x)\int_1^\infty\frac{du}{(u^2+x^2)\sinh(\pi u)} .
\]
事实上对 \(u>0\)，以 \(2\pi\) 为周期分段积分给出
\[
 \int_0^\infty e^{-ut}\cos(xd(t))\,dt
 =\frac{u+x\sin(\pi x)/\sinh(\pi u)}{u^2+x^2}.
\]
减去未折叠的余弦变换再对 \(u\ge1\) 积分即可。两函数在 \(0\le t\le\pi\) 一致，换序绝对收敛。

因此 \(r=\Delta/B(x)\) 是精确匹配 \(-\gamma\) 的唯一选择，其数值由独立于 \(\gamma\) 的积分确定。数值上 \(\Delta\approx0.003163800626354\)，在 \(a=2\) 时 \(r\approx-0.308446465261316\)，而 \(a=5\) 时 \(r\approx0.511428576279198\)。这给出了极限问题的显式可行解。其权重的算术大小尚未得到控制。
