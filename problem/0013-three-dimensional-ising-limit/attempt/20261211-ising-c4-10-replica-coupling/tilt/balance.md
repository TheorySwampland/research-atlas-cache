# 在每个压缩胞独立改变有效 X 剂量

ising-10 内部 tilt，Lacia。采用[压缩稿 (1)–(8)](compression.md)及全部候选输入。此外用 09 端[探针删根导数](../../20261211-ising-c4-09/polar/contact.md)、[双源包络 (2)](../../20261211-ising-c4-09/packet/pair.md)和[剂量比 (1)](../../20261211-ising-c4-09/polar/deficit.md)。本页在任意选定的近极大列上，导出细尺度独算荷摊开后的真实逐胞一阶等式。误差是绝对差之和，按 $Y$ 剩余磁荷损失衡量。它把 01 端[固定圆环 (3)–(5)](../../20261211-c4-01-dilation-order/gauge/threshold.md)中正反变动有效剂量的方法用到一般近极大列，未预设一份固定薄支撑或饱和系数存在。

## 梯度的单侧控制

沿用[压缩稿 (1)](compression.md#两个网格与取价顺序)。为避免混淆，下文 $H(x)=-D A(x)$，$H_J$ 仍只表压缩的几何误差。对任意有界非负紧支体密度 $x$、$0\le z\le x$、$0<s\le1/2$，有
$$
 \begin{aligned}
   H(x-sz)&\ge (1-C s)H(x),\\
   H(x+sz)&\le (1+C s)H(x).
 \end{aligned}                                                     \tag{1}
$$
按非负方向测试，取支于 $D$ 的 $x,z$ 和测试。常数不依密度、总质量和最小梯度。特别
$$
 \begin{aligned}
    A(x-sz)-A(x)&\ge s(1-C s) H(x)[z],\\
    A(x+sz)-A(x)&\ge -s(1+C s) H(x)[z] .
 \end{aligned}                                                     \tag{2}
$$
只使用这两个方向，未要求 $H$ 对有号扰动具有共同的双边相对模。

核对 (1)。$H$ 由 $\ell_X=-D(b_X(\cdot)[f])$、$\epsilon b_X$、$\epsilon D m_X(\cdot)[f]$、$D\Lambda$ 相加，皆非负。中间两项随场下降而增大，由 GHS。对 $D\Lambda$ 逐项使用局部荷 $Q(x_P)$、梯度 $b(x_P)$ 的单调性相反，以及
$$
    (1-s)Q(x_P)\le Q(x_P-sz_P)\le Q(x_P+sz_P)\le(1+s)Q(x_P).
$$
权 $q^2\eta(q)$ 的对数斜率有上盖，二次层权也同样成立，故这部分有 (1)。对 $\ell_X$ 在格上用[逐位置删根 (1)](../../20261211-ising-c4-09/polar/contact.md)，写成
$$
           \ell_X(x;i)=2E_*[Y(x) (m_x[f]-m^D_x[f])],
                  \qquad E_*Y(x)=b_X(x;i).
$$
这里先保留共同远腿、固定源，再送远。$D$ 上标表示删图。路径权 $Y$ 随场非增，两图磁化非负、随场非减并沿非负方向凹，且 $m_x^D[f]\le m_x[f]\le C_f$，用分离及空盒。故括号非负，在 $x\pm sz$ 的变化至多 $C_f s$，对 $x+sz$ 的上盖只须用较大的旧权，对 $x-sz$ 的下盖则用较小的旧权。于是
$$
    \ell_X(x-sz)\ge\ell_X(x)-C_fs b_X(x),\qquad
    \ell_X(x+sz)\le\ell_X(x)+C_fs b_X(x).
$$
在有限格可直接以非负测试求和，按[分离探针传递](true-probe.md)对固定密度送极限。用 $\epsilon b_X\le H$ 吸收，证得 (1)–(2)。

## 一份保持 Y 端的有效源

采用压缩稿中的 $t,u,\mu,\sigma,\rho_C,M_C,x_C,y_C$。在每个非空胞取
$$
 \begin{aligned}
        \widehat y_C&=\min\left(y_C,\frac{M_C}
                                       {\sqrt{1+c M_C^2/x_C^2}}\right),
       & z_C&=\widehat y_C/x_C,\\
        m_C^0&=\widehat y_C (1-c z_C^2)^{-1/2},
       & x&=\sum_C x_C\rho_C,\quad
         y=\sum_C\widehat y_C\rho_C,\quad m=\sum_C m_C^0\rho_C .
 \end{aligned}
$$
这次用 $t=0$ 的包络作竞争，故刻意不在 $\widehat y_C$ 的分母中减去 $ct^2$。$m_C^0\le M_C$，且 $M_C\le C x_C$ 由 $d_0 M_C\le y_C\le C x_C$。由此
$$
       d_1 M_C\le \widehat y_C\le M_C,\qquad
       1-c z_C^2\ge d_1,\qquad
       \mathbb E_\sigma\sum_C(y_C-\widehat y_C)
                                     \le C(\omega_J D_J+t^2).
                                                                    \tag{3}
$$
常数 $d_1>0$ 固定。末式用压缩稿 (3)–(4)，改变分母至多付 $C t^2 M_C$。另有
$$
        \mathbb E_\sigma\sum_C M_C z_C^2\le C(D_J+t^2).
                                                                    \tag{4}
$$
事实上逐胞 $c(M_C/x_C)^2$ 有共同上盖，$z_C\le M_C/x_C$，由
$$
 M_C-\widehat y_C\ge M_C\left(1-\frac1{\sqrt{1+c(M_C/x_C)^2}}\right)
                           \ge c_1 M_C (M_C/x_C)^2
$$
及 (3) 得到 (4)。

记 $P(m)=(\delta+w_\infty)|m|+\zeta S(m)$，$L_C=DP(m)[\rho_C]$。在非空胞上 $0<\delta\le L_C\le C$，这里要求原输入满足
$$
           \sum_{j\ge0}a_j[g_j\mu(B_{r_j}(i))]^q\le C
                                         \quad(\mu\text{ 几乎处处}).
                                                                    \tag{5}
$$
压缩稿所选有上限极大点列满足该式，由向下删除和平均胞核下盖。对于 $L_C$，取原胞内一枚好点 $i$。$l\le J$ 时，$\rho_C$ 支撑内每个点的半径 $r_l$ 球中 $m$ 的质量至多 $\mu(B_{C_0r_l}(i))$，由全部分量的位移上盖。$l>J$ 时，上盖为 $C 2^{-3(l-J)}\mu(B_{C_0r_J}(i))$，用密度。前者在 (5) 中改动固定层数即可，后者用 $g_l/g_J\le C2^{\beta(l-J)}$ 和慢增权可逐步至多翻倍，求几何和。已用 $S'$ 的逐点上盖为常数乘相应球质量归一幂和。此处 $\beta$ 是滑动上幂，区别于层权 $\beta_j$。

## 平均绝对差

对本次 $\sigma$ 定义非负量
$$
 \begin{aligned}
      U_C&=H(x)[x_C\rho_C],\\
      V_C&=c\,L_C\,\frac{x_C z_C^3}{(1-c z_C^2)^{3/2}}
                    =c\,L_C\,\frac{(m_C^0)^3}{x_C^2}.
 \end{aligned}
$$
给定 $\sigma$，各 $U_C$ 用**同一张整表** $x$ 的梯度，不将它换成在 $C$ 内重算的梯度。设
$$
     \mathcal E_J=\Delta_t(u)+H_J+(\omega_J+W_J)D_J+t^2.
$$
则对所有充分小的固定 $s>0$，
$$
  \boxed{\qquad
   \mathbb E_\sigma\sum_C |U_C-V_C|
                 \le C\big(\mathcal E_J/s+s(D_J+t^2)\big).
  \qquad}                                                          \tag{6}
$$
因而沿[压缩稿 (8)](compression.md#固定层极限)中的同一批层号，先取 $n\to\infty$，再送该批 $J\to\infty$，
$$
         \limsup_n\mathbb E_\sigma\sum_C |U_C-V_C|=o(D_J)
                                                                    \tag{7}
$$
其中右端 $D_J$ 是固定层极限值，已由 $D_J\ge c(1+J)^{-2p}$ 确保分母正。也可把 $V_C$ 中 $(m_C^0)^3$ 换为 $M_C^3$。取此替换需要压缩稿对 $G_J$ 的估计，见下文。

为证 (6)，记
$$
   \mathcal L_\sigma=A(x)-b_Y(y)[f]+\sum_i v_iR_i(y)-P(m),\qquad
                           d_\sigma=M_{0+}-\mathcal L_\sigma .
$$
由双源包络 (2)、$m_{0,c}(x,y)\le m$ 和收费非减，$d_\sigma\ge0$。按压缩稿 (5)–(6) 后的同一外部比较，改用 (3) 的不足量，且只用 $|m|\le |\mu|$，得
$$
                            \mathbb E_\sigma d_\sigma\le C\mathcal E_J .
$$
这里 $M_{0+}\le M_t$，不用变分值的反向速度。所有试验源都在 $D$ 内。

固定任意编号子集 $I$，令 $z=\sum_{C\in I}x_C\rho_C$。保持 $y$ 不变，将 $x$ 换成 $x\pm s z$。$P$ 按对应的各编号原质量之和收费，仍是合法上盖。即只对 $I$ 中的编号将 $m_C^0$ 换成
$$
               \widehat y_C\left(1-c z_C^2/(1\pm s)^2\right)^{-1/2}.
$$
因 (3)，各费用的增量逐胞均为
$\mp s c (m_C^0)^3/x_C^2+O(s^2 M_C z_C^2)$。输入收费总密度记为 $m_\pm$。于是
$$
          P(m_\pm)-P(m)=\mp s\sum_{C\in I}V_C
                         +O\left(s^2\sum_{C\in I}M_C z_C^2\right).
$$
首阶余项用 $L_C\le C$。对高阶部分，$\lvert m_\pm-m\rvert\le C s m$ 且亦由 $C s\sum_{C\in I} M_C z_C^2\rho_C$ 上盖。$S$ 的多线性核逐点非负，保留一枚变化槽用后一上盖，其余变化槽用前一上盖，逐项由 $S'$ 支付。有限阶 $q$ 固定，所有求和绝对收敛。

用 (2) 及两份合法竞争，分别得
$$
    \pm\sum_{C\in I}(U_C-V_C)
        \le d_\sigma/s+C s\sum_{C\in I}(U_C+M_C z_C^2).
$$
先用正号和全部编号，$V_C\le C M_C z_C^2$，吸收 $C s\sum U_C$。再按 $U_C-V_C$ 的正负分别取 $I$ 作上述试验，得
$$
             \sum_C |U_C-V_C|
                     \le C d_\sigma/s+C s\sum_C M_C z_C^2 .
$$
积分用 (4) 即得 (6)。先对任意固定 $s$ 使用两重极限，再送 $s\downarrow0$ 得 (7)。最后，$\sum_C(M_C-m_C^0)\le G_J^\sigma$，$G_J^\sigma$ 表压缩稿的被积量。确实若原比值在截断内，$m_C^0=\min(M_C,F(x_C,y_C))$，若超出截断则 $F(x_C,y_C)\ge2M_C$，$m_C^0=M_C$。由 $M_C/x_C\le C$ 和 $L_C\le C$，
$$
         \mathbb E_\sigma\sum_C
               L_C\frac{M_C^3-(m_C^0)^3}{x_C^2}\le C G_J .
$$
按压缩稿 (8)，替换不影响 (7)。

## 强度和局限

(7) 严于仅在原始活跃点上用 $H(u/t)\le C t^3$。右边的 $L_C$ 是实际原质量的收费导数，$\epsilon$、$\Lambda$ 及 $\zeta$ 都保留。左边是在全体有效 $X$ 胞同时存在时读分离探针、梯度及真实代价。跨胞比较全程使用同一张表，没把 $b_X/b_Y$ 当成有统一下盖。若只有单边下降方向，则只得 $U_C-V_C$ 的正部上盖，不能使用另一方向的结论。这里仍未证明 (7) 与真实 $Y$ 的最优性冲突。
