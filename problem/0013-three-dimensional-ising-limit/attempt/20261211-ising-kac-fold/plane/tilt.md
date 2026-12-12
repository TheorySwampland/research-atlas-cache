# 小胞大实场在有界背景中读取局部剂量

本页尝试为 [09 端顶点化 (1)、(4)–(5)][vertex] 加上只用一份自旋的递增代价。采用 09 端[环带磁化 (4)][ann]、[连续容量 (1)、(4)][cap]、[严格滑动幂][pow]和[中心化平方 (3)][sq]为候选输入。模型和场单位同[本端入口](INDEX.md)。结果对单条实际切线成立，无须尺度律。末节给出一个极限次序的障碍。

## 均匀标定

固定实际切线 $X$ 的正倍数，$G(r)=\sqrt{K_X(r)}$ 是轴二点的平方根。以下体积取三维体积。记 $P(h)=\log E\exp X(h)$，$m_h=DP(h)$。固定有界立方 $D$，胞 $C\subset D$ 边长 $r\le1$。对任意 $M>0$，可选常数 $a=a_X(M)>0$，令 $F=a\mathbf1_C$。对所有 $0\le h\le H\mathbf1_D$，
$$
 \begin{aligned}
       I(h,F)&=P(h+F)-P(h)-P(F),\\
       \left\|m_{h+F}-m_h-M\mathbf1_C\right\|_{L^1(D)}
            &\le C_{D,H}/G(r),\\
       \left|I(h,F)-M\int_C h\right|&\le C_{D,H}/G(r).
 \end{aligned}                                                     \tag{1}
$$
常数与 $M$、$h$ 及胞的位置无关。指示窗和有界体窗用共同支撑上的有界密度逼近。相应磁窗的均方收敛来自局部二点可积，Wick 上盖传递指数和导数。

先给局部磁化的上盖。若距 $x$ 小于 $s$ 的球完全无场，则 $m_h(x)\le C G(s)$，不限制其余位置的正剂量。事实上按环带式，半径 $u$ 的环带至多贡献 $C G(u)^2/G(u)$，因为仅在这个环带施加的任意剂量磁荷至多为 $C/G(u)$。按二幂求和即可，下标随 $s$ 任意。以下局部比较都按密度几乎处处理解。

在边长趋无穷的同心立方中施加常数 $a\ge0$。所得磁化密度单调，极限是平移不变的常数 $M(a)$。具体地，扩大立方后，两种不同固定中心的耗尽可彼此包含，故所得密度在分布意义下平移不变。GHS 使删去半径 $s$ 外的场至多损失 $C G(s)$，余下固定半径时在紧子集用零场二点行和即得对 $a$ 的连续性。于是 $M(a)$ 有限且连续，$M(0)=0$。对半径 $u$ 的固定球，均匀场 $a$ 的磁荷在 $a\to\infty$ 时至少为 $c/G(u)$，由连续容量的平台下盖。对球心附近全部 $x$ 把此球分环，环带式下盖和磁荷次可加给 $m_{a\mathbf1_{\mathrm{球}}}(x)\ge c G(u)^2 Q_X(a\mathbf1_{\mathrm{球}})$，故 $\sup_a M(a)\ge c G(u)$。令 $u\downarrow0$ 证明满射。取 $M(a)=M$ 的任一解即可。

在 $C$ 内，GHS 和上述删场界给出
$$
        0\le M-m_F(x)
           \le C G(\operatorname{dist}(x,\partial C)).
$$
在外侧距胞不超过 $2r$ 处，$m_F(x)$ 也由右侧上盖。壁附近积分至多 $C r^3 G(r)$，因为滑动上幂小于一。更远处由环带上盖及整胞磁荷上盖，有
$$
        m_F(x)\le C G(|x-x_C|)^2/G(r),
$$
这里 $x_C$ 为胞心。该式在 $D$ 中的积分至多为 $C_D/G(r)$，且 $r^3 G(r)^2\le C$。对 $m_{h+F}-m_h$，上盖仍为 $m_F$，下盖在胞内用 $m_F-m_h$，胞外用零。因 $m_h\le C_{D,H}$，得 (1) 第二行。沿 $sh,\ 0\le s\le1$ 积分即得末行。

## 任意固定阶的导数

对每个整数 $k\ge2$，有
$$
   \sup_{0\le h\le H\mathbf1_D,\ |v_i|\le\mathbf1_D}
       |D_h^k I(h,F)[v_1,\ldots,v_k]|=o_{r\downarrow0}(1) ,        \tag{2}
$$
仍一致于 $M$。确实对任意实场背景和 $|v|\le\mathbf1_D$，截断二点的逐项 DSS 上盖给出 $X(v)$ 的中心化对数矩母函数在实直线上的上盖 $C_D s^2$，沿直线积分两次即可。有号 $v$ 用 FKG 及取绝对值。格上先传到每一枚固定有界实场，常数不随实场变化。因此任意固定阶 $k\ge2$ 的 $P$ 导数均一致有界，多方向可极化。先考虑非负方向，沿 $h+s v$ 的一阶导数用 (1) 扣去常数 $M\int_C v$ 后在 $0\le s\le1$ 一致趋零，用正向差分取任意固定阶导数，截断误差由下一阶上盖统一支付。由极化和正负部得 (2)。

令 $\mathcal P_j$ 是 $D$ 的二进细分，固定 $L>0$，在每胞 $C$ 取 (1) 中的 $M=L/|C|$ 得 $F_C$。令
$$
       U_j(h)=\sum_{C\in\mathcal P_j}|C|(\exp I(h,F_C)-1).
$$
这是在 $h$ 背景下固定递增随机变量的期望减去其零场期望。具体随机变量为 $\sum_C |C|\exp(X(F_C)-P(F_C))$，格近似上对此用 FKG。由 (1)–(2) 和分割平均的收敛，对每个固定有界非负 $h$ 和有界有号 $v_i$，均支撑在 $D$，成立
$$
 \begin{aligned}
       U_j(h)&\longrightarrow\int_D (e^{L h(x)}-1)\,dx,\\
       D^k U_j(h)[v_1,\ldots,v_k]
         &\longrightarrow L^k\int_D e^{L h(x)}
                                  \prod_{i=1}^k v_i(x)\,dx
                                       \qquad(k\ge1).              \tag{3}
 \end{aligned}
$$
应用支配收敛时，各固定阶公式中每胞乘体积前的读数由 $D,H,L$、方向上盖和阶数统一控制。这里没有让 $v_i$ 的上盖随 $j$ 改动。

## 精确限制密度的非负代价

固定 $A>0$，取 $M=j^2/|C|$ 对应的实场 $F_{j,C}$，对支撑在 $D$ 的有界非负 $h$ 令
$$
     V_N(h)=\sum_{j\ge N} j^{-2} e^{-A j^2}
            \sum_{C\in\mathcal P_j}|C|(\exp I(h,F_{j,C})-1),
                           \qquad N\ge1 .
$$
于是
$$
 \begin{aligned}
       &0\le V_N(h)\le C_{D,A}/N
                              &&(\|h\|_\infty\le A),\\
       &V_N(h)=+\infty        &&(\|h\|_\infty>A).                 \tag{4}
 \end{aligned}
$$
首行由 (1)。第二行取正测度集 $h>A+2\epsilon$，每个充分大 $j$，胞平均超过 $A+\epsilon$ 的胞的体积和有固定正下盖。对这枚固定 $h$ 用 (1) 的末式，误差只须依赖其本身的上盖。故该层费用至少为固定正数乘 $j^{-2}\exp(\epsilon j^2)$，证毕。于是对任意在盒约束下有界的目标，在所有有界非负源上减去 $V_N$ 后的上确界与只限 $h\le A$ 的上确界相差至多 $C_{D,A}/N$。每个有限截断都可用一份自旋的递增读数，但完整级数在盒外取无穷。

## 极限与取迹不交换

取 $h$ 固定，$\phi_{x,a}=a^{-3}\phi((\cdot-x)/a)$，其中 $\phi$ 为非负光滑紧支概率窗。令 $\psi\ge0$ 光滑非零，紧支在 $D$ 内。记
$$
       T_a(U)=\int \psi(x) D^2 U(h)[\phi_{x,a},\phi_{x,a}]\,dx .
$$
对每一枚固定 $j$，有
$$
      \lim_{a\downarrow0} T_a(U_j)
           =-2 D U_j(h)[\psi m_h].
$$
证明时写 $E_F=\exp I(h,F)$ 和 $m'=m_{h+F}$。磨光两槽同置 $v$ 时
$$
     D^2 E_F[v,v]
       =E_F\left(E_{h+F}X(v)^2-E_h X(v)^2
                         -2m_h[v]\big(m'[v]-m_h[v]\big)\right).
$$
右边 $E_{h+F},E_h$ 分别表示两份背景期望。平方项之差对 $\psi$ 积分后按中心化平方结果趋零，固定胞场的指数权可用 Hölder。末项由局部有界性及逼近恒等取极限，再按有限枚胞求和。

相反，先对每个固定 $a$ 用 (3)，可对 $x$ 在紧集上一致支配，得
$$
 \boxed{\quad
   \begin{aligned}
      \lim_{j\to\infty}\lim_{a\downarrow0} T_a(U_j)
           &=-2L\int_D \psi m_h e^{Lh},\\
      \lim_{a\downarrow0}a^3\lim_{j\to\infty} T_a(U_j)
           &=L^2\|\phi\|_2^2\int_D\psi e^{Lh}>0 .
   \end{aligned}
 \quad}                                                            \tag{5}
$$
第二行的内极限是 $L^2\int_D e^{Lh(y)}\int \psi(x)\phi_{x,a}(y)^2\,dx\,dy$。由此即使每个截断均满足顶点稿的同点导数方程，而且所有固定窗的各阶导数都收敛，也不能让代价极限保留该方程。若为排除发散密度而加 (4)，还须另控活跃点上的细胞代价导数。此处未得到真实两表之间的方向序。

[vertex]: ../../20261211-ising-c4-09/vertex.md
[ann]: ../../20261211-ising-c4-09/annulus.md
[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
[pow]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[sq]: ../../20261211-tangent-uniqueness/rigidity/square.md
