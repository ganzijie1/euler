# 互素调和和的误差与方向

对非空有限素数集 \(S\) 写 \(Q=\prod_{p\in S}p\)。[跨层算子](gamma_prevost_paths_zh.md)的实值为
\[
 T_S(d)=\frac Q{\varphi(Q)}
 \sum_{\substack{1\le j<dQ\\(j,Q)=1}}\frac1j
 -\log d-\sum_{p\mid Q}\frac{p\log p}{p-1}.
\]
由展开算子并容斥可得，原来 \(1/(2d)\) 项被消掉。这给出
\[
 \mu(Q)\varphi(Q)(T_S(d)-\gamma)
 =-\frac{\varphi(Q)}{12 Q d^2}+C_Q(d),
\quad
 C_Q(d)=\sum_{e\mid Q}\mu(e)e\,R(de),\qquad
 R(x)=I_x-\gamma+\frac1{12x^2}.
\]

## 全部尺度的界

由[实分支积分](gamma_prevost_trace_zh.md)，在正整数处有
\[
 \frac1{120x^4}-\frac1{252x^6}<R(x)<\frac1{120x^4}.
\]
将 \(1/(u^2+4\pi^2 k^2 x^2)\) 展开两项和三项，用几何级数余项符号并积分即可。因此
\[
 \frac{1-10/21-(\zeta(3)-1)}{120d^4}
 < C_Q(d) < \frac{\zeta(3)}{120d^4}.
\]
左边正常数用 \(\zeta(3)-1\le1/4\) 即可验证。更精确地
\[
 C_Q(d)=\frac{\prod_{p\mid Q}(1-p^{-3})}{120d^4}+O(d^{-6}).
\]
沿递增集合覆盖所有素数时，对固定 \(d\)，\(C_Q(d)\) 趋于绝对收敛级数
\(\sum_{e\ge1}\mu(e)e R(de)>0\)，而 \(\varphi(Q)/Q\to0\)。故最终 \(T_S(d)-\gamma\) 的符号为 \(\mu(Q)\)。

反过来，若 \(d^2\varphi(Q)/Q\to\infty\)，则
\[
 T_S(d)-\gamma\sim-\frac{\mu(Q)}{12Q d^2}.
\]
两个极限过程可以给出相反的误差方向。

## 保留的算术信息

两个固定 \(d_1,d_2\) 的差精确消掉全部依赖 \(Q\) 的对数，仍留下 \(\log(d_1/d_2)\)，同时 \(\gamma\) 系数为零。若在固定 \(Q\) 下用有理权重混合多个 \(d\)，对某个 \(p\mid Q\) 若所有 \(d\) 都与 \(p\) 互素，则消掉 \(\log p\) 要求权重和为零。保留常数系数需要额外设计下标的素数分解。

