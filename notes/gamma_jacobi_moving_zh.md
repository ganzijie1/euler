# 变动总次数后可消去任意固定比例以上的素数对数

固定 \(0<\epsilon<1/2\)。存在 \(c_\epsilon>0\)，对充分大的 \(N\)，用次数介于 \(N/2-1\) 和 \(N\) 的[整数 Jacobi 列](gamma_jacobi_log_zh.md)可得
\[
 S\in\mathbb Z_{>0},\quad A,b_p\in\mathbb Z,\qquad
 0<S\gamma-A+\sum_{p\le\epsilon N}b_p\log p<e^{-c_\epsilon N}.
\]
各块对误差的贡献严格同号。下面是未独立审查的推导。

## 统一的阶数窗口

置 \(R=\lceil2/\epsilon\rceil,\ C=2H_R+1\)。固定足够小的 \(\delta>0\)，使 \(\log(1/(3\delta))>C+5\)。取
\[
 J=\lfloor\delta N\rfloor,\quad d=\lceil C\delta N/\log N\rceil.
\]
在 \([1/2,1]\) 上选固定等距网格，步长 \(\tau<\delta/10\)，后面还可缩小。在网格点 \(x\) 取 \(n=\lfloor xN\rfloor\)，允许最高阶 \(j=J,J-1\)。

对区间 \([n+1-j,n+1]\) 内有素因子 \(p>\epsilon N\) 的每个整数指定一个零点。这些整数写为 \(rp,\ r\le R\)。由素数定理，每个 \(r\) 的贡献至多为 \((\delta/r+o(1))N/\log N\)，故可再任意补齐至 \(d\) 个不同节点。[指定零点引理](gamma_jacobi_roots_zh.md)给出两个可选符号的块，权重和均为 \(S_n=n^{\underline d}\)，全部大素数对数行精确为零。块的误差绝对值至多
\[
 (3N)^d\max_{j-d\le k\le j}(k/n)^k
 \le \exp\{(C\delta-\delta\log(1/(3\delta))+o(1))N\}
 \le e^{-5\delta N}.
\]
用到了 \(\int\omega_n<1\)。

## 权重和相同的差

每相邻两个网格点构造一个差，取右侧正块减左侧负块，分别乘正整数使权重和均为 \(\operatorname{lcm}(S_{n_1},S_{n_2})\)。两个乘数至多 \(\max_i\binom{n_i}d=e^{o(N)}\)，因为两者均含 \(d!\)。差的权重和为零，误差严格为正。另选任一网格点上的正块作为主项。

## 分母的消去

固定 \(0<\eta<\delta/4\)，令 \(M=\lceil2/\eta\rceil\)。把 \(p\le\eta N\) 的素数以及所有 \(p>\eta N\) 中有某个 \(lp,\ 1\le l\le M\) 落在任一网格下标 \(n\) 或 \(J\) 附近距离 \(d+4\) 内的素数列为例外。例外素数在 \(\operatorname{lcm}(1,\ldots,N)\) 中的全部素数幂相乘为 \(D\)。由于网格与 \(M\) 固定，各例外短区间贡献 \(o(N)\)，故 \(\log D\le(\eta+o(1))N\)。全部组合最后乘 \(D\)。

对其余 \(p\le N\)，\(p>\sqrt N\)，所有 \(S_n\) 均为 \(p\) 进单位。一个差的调和投影乘 \(p\) 后模 \(p\) 为
\[
 \operatorname{lcm}(S_{n_1},S_{n_2})
 (H_{\lfloor n_2/p\rfloor}-H_{\lfloor n_1/p\rfloor}).
\]
这是因为阶数部分 \(H_k\) 在全部活动阶数上乘 \(p\) 后相同。每个 \(p\) 至少在某个区间发生跳跃，因 \((N/2,N]\) 含 \(p\) 的倍数。跳跃值来自有限个正有理数，故为单位。

把每个 \(p\) 分配给一个跳跃区间，在该区间的差上选取模 \(p\) 的倍数以抵消主项调和投影，在其他跳跃区间要求倍数为零模 \(p\)。非跳跃区间不作要求。每个区间的模数对数至多
\[
 \sum_{l=1}^M(\tau/l+o(1))N=(\tau H_M+o(1))N,
\]
因为跳跃需要 \(lp\in(n_1,n_2]\)。预先取 \(\tau H_M<\delta/4\)，则可在每个区间独立取最小非负代表。再乘 \(D\) 后调和投影为整数。所有误差同号，网格固定，故结论成立，可取 \(c_\epsilon=4\delta\)。

这里的 \(\epsilon\) 必须在 \(N\) 之前固定，且 \(\delta\) 随 \(\epsilon\) 缩小。结论未消去剩余素数对数。

