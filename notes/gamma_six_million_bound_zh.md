# 欧拉常数的六百万位分母排除与两行检验

运行 [区间与相邻分数检验](verify_gamma_million.py)，命令为 `python notes/verify_gamma_million.py 6000000`，启用断言，退出码为 0。本次仅用 Arb 区间确定 \(h=\lfloor s\gamma\rfloor,\ s=2^{39863538}\)。[五百万位检验](gamma_five_million_bound_zh.md)中独立的贝塞尔程序未在本次尺度复算。

程序以完整整数检查
\[
 b,d>0,\quad as<bh,\quad (h+1)d<cs,\quad bc-ad=1,\quad b+d>10^{6000000}.
\]
这里 \(b,d,b+d\) 的位数依次为 \(19931669,19931665,19931669\)（二进制）。\(h,a,b,c,d\) 模 \(1000000007\) 的余数依次为 \(692525729,407448041,894535646,274042882,932141945\)，仅供复算比对。

因此 \(a/b<\gamma<c/d\)。若 \(\gamma=u/v\) 且 \(v>0\)，则
\[
 v=d(bu-av)+b(cv-du)\ge b+d\ge 2^{19931668}>10^{6000000}.
\]
同一组整数满足
\[
 d(b\gamma-a)+b(c-d\gamma)=1,\qquad
 0<b\gamma-a<2^{-19931664},\quad
 0<c-d\gamma<2^{-19931668}.
\]
这是[两行判据](gamma_bt_binetmassrank_zh.md)中实数不等式的有限实例。此处未计算对应的整数节点权重，未将渐近构造中的未知常数代入具体尺度。
