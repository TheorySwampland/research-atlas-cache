# 弥散点表的三次变分值具有磁荷相对精度

本端 Lacia，ising-09。沿用[原格容量 (1)][packing]、[三标碰撞连续性](../cosine/stretch.md)、[外势估计 (1)–(3)](../cosine/exterior.md)、[停胞 (1)–(4)](../cosine/stopping.md)和[低势单站的处理](../audit/power.md)。这些上游保留候选状态。本页处理题定最近邻临界零场无限自由格的非负实场。与[正源变分式 (1)–(4)](../deform/value.md)相比，以下误差改用实际磁荷计，且只需各球归一化**磁荷**小，无需质量小。尚未得到全部硬钉的跨倍率序。

## 结论

设非空有限表 $H$ 站距至少 $L\ge1$，$h_i\in(0,\infty]$，$p_i=\tanh h_i$。对 $A\subset H$ 记 $Q_A=Q(h\mathbf1_A)$，$Q=Q_H$，$g(r)^2=G(0,\lfloor r\rfloor e_1)$。用最大范数。写
$$
 e=\sup_{x,\ r\ge L}g(r)Q_{H\cap B_r(x)},\qquad
 P_*(v)=\frac16\sum_{\operatorname{diam}(i,j,l)>0}
                  \rho(i,j,l)v_i v_j v_l .
$$
$\rho$ 为[三标核](../cosine/stretch.md)，包括恰有两标相等的有序项。只去掉三标全重的对角项。定义
$$
 \begin{aligned}
 \mathscr D(v)&=\sum_i v_i^3/p_i^2+2P_*(v),\\
 V_A&=\max_{\substack{v\ge0\\\operatorname{supp}v\subset A}}
               \left\{\tfrac32 |v|-\tfrac12\mathscr D(v)\right\},
          \qquad V=V_H,\qquad |v|=\sum_i v_i .
 \end{aligned}
$$
沿 $e\to0$ 有一致的下式，允许 $L=1$。
$$
 \boxed{\qquad
   \frac VQ=1+o(1),\qquad
   V^{-2}=\min_{\nu\ge0,\ |\nu|=1}\mathscr D(\nu).
 \qquad}                                                        \tag{1}
$$
$Q/\sum p_i$ 可趋零。因 $e$ 对删站和降剂量不增，(1) 对全部非空子表和非零子源同时有效。固定倍上调正场时也成立，由 GHS 只增加固定倍的 $e$。硬钉可在每张有限表上先取有限强度近似，$e$ 不增，$V,Q$ 对该极限连续。因此下文只证有限场。

## 变分式的基本性质

按每个概率方向优化正倍数给 (1) 第二式。任取 $V_A$ 的极大点 $v^A$，则 $|v^A|=\mathscr D(v^A)=V_A$。设 $S\subset A$。把 $v^A$ 在 $S$ 中的部分乘以 $1+s$，零处驻性及混合项非负给
$$
           \mathscr D(v^A\mathbf1_S)\le v^A(S),\qquad
                   v^A(S)\le V_S,\qquad  v_i^A\le p_i .           \tag{2}
$$
第二条由在 $S$ 的目标中试用该限制得到。这里无须 $P_*$ 凸或极大点唯一。

由[原格容量 (1)][packing]有 $c Q_A\le V_A\le C Q_A$。具体地，该文中的势为 $U_v(i)=\sum_{j\ge0} g(2^j)^2 v(B_{2^j}(i))^2$。逐三标按最大距离分组、用滑动幂及全几何三标比较得
$$
        \sum_i v_i U_v(i)\asymp P_*(v)+\sum_i v_i^3.
$$
若 $0\le v_i\le p_i$ 且 $\sup U_v\le1$，则 $\mathscr D(v)\le C|v|$，按比例缩小给 $V_A\ge c|v|$。反向对 $v^A$ 有 $\sum_i v_i^A U_{v^A}(i)\le C V_A$，删掉势超过 $2C$ 的站剩至少一半质量。将任意中心改到最近剩余站并把半径放大二倍，得剩余势一致有界，再缩小固定倍即为容量可行权。

## 停胞和切边

若 (1) 失败，在各张反例上极大或极小化非空子表的 $V_A/Q_A$，将所取子表仍记为 $H$。写 $z=V/Q$，已有 $c\le z\le C$。固定 $0<\tau\ll1$，全部 $o(\tau)$ 指除以 $\tau$ 后先送 $e\to0$，再送 $\tau\downarrow0$。所引[外势 (3)](../cosine/exterior.md)与[停胞 (3)](../cosine/stopping.md)的误差按此顺序，未要求 $L$ 另趋无穷。

令 $\mu=\mu_h$ 为[逐站分配 (1)](../cosine/packet.md)，$\mu(H)=Q$。采用[停胞](../cosine/stopping.md)的 $T_i,r_i,\chi$ 与随机网格，若 $i$ 属于低势集 $B=\{i:T_i(L)\le\tau\}$ 则取 $r_i=L$，其所在胞必为单站。各站均有 $T_i(r_i)\le C\tau$，$B$ 外还满足 $T_i(r_i)\ge c\tau$。$r_i$ 为一阶 Lipschitz，末胞 $C=C(i)$ 的边长 $l_C$ 在 $r_i/22$ 与 $r_i/10$ 之间。记
$$
   \chi(i,j,l)=\mathbf1_{\{2\operatorname{diam}(i,j,l)\ge\max(r_i,r_j,r_l)\}},
   \quad P_\chi(v)=\tfrac16\sum\chi(i,j,l)\rho(i,j,l)v_i v_j v_l,
   \quad P=P_\chi(\mu).
$$
按[停胞 (3)–(4)](../cosine/stopping.md)有
$$
 E\left|\sum_C Q_C-Q-P\right|=o(\tau)Q,\qquad
        c\tau\mu(H\setminus B)\le P\le C\tau Q .                  \tag{3}
$$
下盖只对 $B$ 外求和，该稿的逐站证明只需该站的 $T_i(r_i)$ 下盖。

再取 $\delta=\tau^3$。将每个末胞距壁小于 $\delta l_C$ 的站去掉，写 $C^\circ$ 为其余。令 $d_i$ 为距同胞以外的站的最小距离，补集空时取无穷。由[外势 (2)](../cosine/exterior.md)有
$$
        1\le\frac{\mu_{h\mathbf1_{C(i)}}(i)}{\mu(i)}
          \le \exp\{C\tau+C e^2(1+\log_+(r_i/d_i))\}.
$$
由[停胞 (2)](../cosine/stopping.md)，对数的正部有一致指数尾。给定 $i$，末胞边长只有固定数目个候选，故删去该站的概率至多 $C\delta$。先对各站将上式减一取二次矩，再用 Cauchy，得到
$$
 \begin{aligned}
 E\sum_C\frac{(Q_C-\mu(C))^2}{Q_C}&\le C(\tau^2+e^4)Q,\\
 E\sum_C\big(Q_C-Q_{C^\circ}\big)&\le
     E\sum_C\mu_{h\mathbf1_C}(C\setminus C^\circ)
         \le C\sqrt\delta\,Q,\qquad
 E\sum_C\mu(C\setminus C^\circ)\le C\delta Q .                     \tag{4}
 \end{aligned}
$$
空胞项取零。第一式的分子为逐站增量和的平方，用 $\mu(i)$ 作 Cauchy 权。将 $C$ 内的边带删去，$\mu_{h\mathbf1_{C^\circ}}$ 在内区可能再增大。下文只需
$$
 E\sum_C\frac{(Q_{C^\circ}-\mu(C^\circ))^2}{Q_{C^\circ}}
                      =o(\tau)Q .                                 \tag{5}
$$
用 $x=Q_C,\ y=Q_{C^\circ},\ a=\mu(C),\ b=\mu(C^\circ)$。若 $y<x/2$，左项至多 $y\le x-y$。若 $y\ge x/2$，则 $y-b\le x-a+a-b$，故左项至多 $4(x-a)^2/x+4(a-b)$。由 (4) 即得 (5)，无需内区增量的逐胞次序。

## 同胞内搬运

写 $P_\times(v)=P_*(v)-\sum_C P_*(v\mathbf1_C)$。若 $w$ 为任意非负权，满足 $w(C)\le C_0\mu(C)$，则对各半径 $s\ge r_i/2$ 有
$$
                      w(B_s(i))\le C_0\mu(B_{2s}(i)).
$$
确实任一与球相交的胞取交内站 $l$，由 $r_l\le r_i+s$ 可知胞径至多 $3s/10$。因此在任意站上，$w$ 的截断二次势
$$
                      \sum_{j,l}\chi(i,j,l)\rho(i,j,l)w_j w_l
$$
至多 $C_{C_0}(\tau+e^2)$。这里 $\chi=1$ 时两条到 $i$ 的边至少一条长达 $r_i/4$，用累积球和及 (3) 前的上盖。若只看直径至多 $N\max(r_i,r_j,r_l)$ 的项，按给出最大半径的站求和，对 $P_\chi(w)$ 的贡献至多 $C_{C_0,N} e^2 Q$。此处 $N$ 先固定，因直径至少为最大半径的一半，只需固定倍尺度的球。

若 $w,w'$ 在每胞有相同质量且满足此上盖，把三标分别在胞内独立耦合。有
$$
             |P_\chi(w)-P_\chi(w')|=o(\tau)Q .                    \tag{6}
$$
当任一侧直径超过最大半径的 $N$ 倍时，两侧 $\chi$ 都是一，标记移动距离至多为直径的 $1/(10N)$ 倍，且半径在同胞内只变固定倍。因该侧直径至少为 $N$，用[三标碰撞连续模](../cosine/cubic.md)得该段误差至多 $C_{C_0}\omega(N)(\tau+e^2)Q$，其中 $\omega(N)\to0$。确实若无此模，沿 $N\to\infty$ 的反例按直径定标，两组三标有相同极限且直径为一，碰撞连续性及全几何下盖给矛盾。其余段由上述 $C_{C_0,N} e^2 Q$ 支付。先送 $e$，再送 $N$，即得 (6)。

若 $w$ 支在各 $C^\circ$ 内，还可将 $P_\chi(w)$ 换成 $P_\times(w)$，只付 $o(\tau)Q$。因为 $\chi$ 只取跨胞三标，余下的跨胞三标必有
$$
      (\delta/22)\max(r_i,r_j,r_l)
             \le \operatorname{diam}(i,j,l)<\tfrac12\max(r_i,r_j,r_l).
$$
按半径最大的站求和，其余两站的质量用该站半径的球控制，核用 $C_\delta g(\max(r_i,r_j,r_l))^2$，共付 $C_\delta e^2 Q$。固定 $\tau$ 后 $\delta$ 已固定，故此项允许。对仅知 $w(A)\le C_0 Q_A$ 的权，截断二次势仍至多 $C_{C_0}(\tau+e^2)$，同样逐球求和即可。

## 排除过大

若极大子表上 $z\ge 1+c_1$，取全表极大点 $v=v^H$。用 (2) 及子表极大性，有
$$
     zQ\le\sum_C V_C-P_\times(v)
           \le z\sum_C Q_C-(z-1)\sum_{i\in B}p_i-P_\chi(v).
$$
这里低势点必为单站，$V_{\{i\}}=Q_{\{i\}}=p_i$。由 (3) 得 $\mu(B)\le C_{c_1}\tau Q$。因此 $P\ge c'\tau Q$。

又 $v(C)\le V_C\le z Q_C$ 且 $|v|=zQ$，故
$$
                   E\sum_C |v(C)-z\mu(C)|\le 2z E(\sum_C Q_C-Q)
                                                \le C\tau Q .
$$
在每胞将两份权各删至该胞两质量之小，截断三次项的平均改动至多 $C\tau^2 Q$，用 $v(A)\le V_A\le C Q_A$ 及截断二次势上盖。余下的两权满足 (6)。因此 $E P_\chi(v)=z^3P+o(\tau)Q$。代回首式取平均，用 (3) 得 $(z^3-z)P\le o(\tau)Q$，矛盾。

## 排除过小

若极小子表上 $z\le1-c_1$，每胞取 $V_{C^\circ}$ 的极大点并按正比例缩到质量 $z\mu(C^\circ)$。所得权之和记作 $w$。因为 $V_{C^\circ}\ge z Q_{C^\circ}\ge z\mu(C^\circ)$，每胞只缩不增。写 $y=Q_{C^\circ},\ b=\mu(C^\circ)$，胞内变分值为
$$
      \tfrac32 zb-\frac{(zb)^3}{2V_{C^\circ}^2}
          \ \ge\ z y-\frac{3z}{2}\frac{(y-b)^2}{y}.
$$
空胞按零，非空胞用 $0\le b/y\le1$ 展开。若为保留的低势单站 $i$，还可在右边加
$$
                  \tfrac12 z(1-z^2)\frac{\mu(i)^3}{p_i^2}
                          \ge c_{c_1}\mu(i).
$$
确实 $p_i/\mu(i)\le \exp(C\tau+C e^2)$，由[外势 (2)](../cosine/exterior.md)在 $r=L$、保留本站的情形。

由 (6) 和删带后的跨胞比较，
$$
        P_\times(w)=z^3 P_\chi(\mu\mathbf1_{\cup C^\circ})+o(\tau)Q
                       \le z^3 P+o(\tau)Q .
$$
在全表的变分式试用 $w$，对网格取期望，由 (3)–(5) 得
$$
           zQ\ge z(Q+P)-z^3P+c_{c_1}\mu(B)-o(\tau)Q .
$$
因 $z\ge c$ 且 $P\ge c\tau\mu(H\setminus B)$，再得矛盾，证毕 (1)。

## 适用边界

(1) 的三次系数用各张表所在尺度的真实三标核。不同倍率和不同非负子源可工作在同一套站坐标上，分别替换核和 $p_i$。证明对每个极值表只取一层停胞，无须把小量沿任意深的树求和。结果没有断言删去单站后的差值有同一相对精度，也未给出 $Q$ 对 $\sum_i p_i(\partial_{p_i}Q)^{1/3}$ 的相对控制。后者在 $Q/\sum p_i$ 趋零时另有困难。

[packing]: ../../20261211-ising-kac-fold/packing.md
