# 保持两个矩并逐个消去大素数分母

接续[上次记录](gamma_progress_20261224l_zh.md)。仍未证明欧拉常数无理。

[反射配对](gamma_gregory_mirrorcover_zh.md)可把固定质量八的下标放在中间五分之三。反射同时固定一次矩。[去掉反射](gamma_gregory_massp_zh.md)后可以取质量 p、一次矩零，再加[二次矩修正](gamma_gregory_secondband_zh.md)，保持对数消失。

取充分大的素数 \(p\equiv11\bmod24,\ p\equiv1\bmod5\)。按下标到两端的距离排序得到有理数 S，满足
\[
 |p\gamma-S|<e^{-cp},\quad S\equiv-1\bmod p,\quad
 r\mid\operatorname{den}S\ \Longrightarrow\ r\le0.427p
\]
其中 r 为素数。此处各下标的绝对加权误差总和也指数小。[有限验算](verify_gamma_gregory_twobands.py)改为 427 千分位后，p 为 131、251、491 时分别排除 15、25、47 个素数，最简分母仍有 205、467、1039 位。

若能做到 S 整，则对无穷多 p 的上述结论会强迫极强的有理逼近。实际目标允许把质量改成 \(pk\)，只要求 \(p\nmid k\)，此时模 p 余数为 \(-k\)。小素数仍是主要困难。
