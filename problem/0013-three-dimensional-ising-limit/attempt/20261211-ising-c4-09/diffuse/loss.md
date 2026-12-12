# 每枚胞的删除损失在原质量下的精确系数

Lacia，ising-09。采用[饱和删除 (1)–(5)](delete.md)、[自选胞 (1)–(4)](../exchange/select.md)、[摊开导数 (1)–(9)](../exchange/slope.md)、[固定胞荷 (15)](../entropy/root.md)及所用的上游候选。全部结论在同一份极限测度 $\mu$ 上读。与[10 端局部驻性 (1)–(2)][local]及本端摊开导数稿不同，此处的主量是**原分布上整枚删去的 $Y$ 侧读数差**，包含完整的慢增价、分盒奖励和固定的分离探针。下文给出它对饱和 $X$ 删除的逐胞上盖，未假设两侧的跨表导数有序。

[local]: ../../20261211-ising-c4-10-replica-coupling/tilt/local.md
[cost]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md

## 条件及结论

取[完整压缩 (1)][cost]的价格，$X$ 的 $\beta_j=(1+j)^{-p}$，$0<p<1/3$，$S$ 的 $1\le a_j\le C\log(2+j)$ 按[自选胞稿](../exchange/select.md)预选。假设该稿 (1) 及[摊开导数稿](../exchange/slope.md)的联合近极大列前提成立，极限满足[饱和删除](delete.md)的假定。每层取平移 $\sigma$，收费所用平移另取。固定 $J$，记
$$
 \begin{aligned}
  \nu_C&=\mu|_C,\quad M_C=|\nu_C|,\quad
  x_C=Q_X(\infty\nu_C),\quad y_C(a)=Q_Y(a\nu_C),\\
  y_C&=y_C(1),\qquad y'_C=y'_C(1),\qquad d_C=M_C-y_C,\qquad
                                      D_J=\mathbb E_\sigma\sum_C d_C,\\
  r_C&=M_C/x_C,\qquad L_C=M_C r_C^2,\qquad
                  p_C=DP(\mu)[\nu_C]/M_C,\\
  U_C&=G(\mu)-G(\mu-\nu_C),\qquad
  V_C=A_{\mu-\nu_C}(0)-A_\mu .
 \end{aligned}
$$
空胞略去。$A_{\mu-\nu_C}(0)$ 取[删除稿](delete.md)的强场极限。由活跃下盖、GHS、容量比较和极限驻性有
$$
         d_0 M_C\le y'_C\le y_C\le M_C\le C_0 x_C,\qquad
                       \delta\le p_C\le C_0 .
$$
其中 $y'_C$ 的下盖用[梯度传递 (2)](../entropy/trace.md)。在原列先用 $DQ_Y(\mu_n|_C)[\mu_n|_C]\ge d_0\mu_n(C)$，每个固定层几乎处处的平移经传递得到上述下盖。$E_j=g_j^2\mathbb E\sum_C x_C^3$ 按其自身层号计算。$m=\lceil B\log_2(J+2)\rceil$，$B$ 固定充分大，令
$$
    H_J^\circ=J^{-10}+\sum_{l\ge0}
                   2^{-\gamma\,{\rm dist}(l,[J-3m,J+3m])} E_l ,
$$
$\gamma>0$ 固定充分小。对每个 $\xi>0$，所有充分大 $J$ 有
$$
 \boxed{\quad
   0\le V_C\le U_C,\qquad
       \mathbb E_\sigma\sum_C (|U_C-c\,p_C L_C|-\xi L_C)_+
                    \le C_\xi\log(2+J) H_J^\circ .
 \quad}                                                             \tag{1}
$$
$c=c_*$ 是这同一对 $X,Y$ 的共同短距三次比下确界。因 $T_J=\mathbb E\sum_C x_C\le C(1+J)^p$，对 $N\le J<2N$ 作平均时，$H_J^\circ$ 的均值为 $O(N^{p-1}\log(2+N))$。于是
$$
 \boxed{\quad
 \lim_{N\to\infty}\frac1N\sum_{J=N}^{2N-1}
    \mathbb E_\sigma\sum_C\left|
                  x_C^{2/3} U_C^{1/3}-M_C(c\,p_C)^{1/3}\right|=0 .
 \quad}                                                             \tag{2}
$$
在 $H_J^\circ\le C J^{p-1}\log(2+J)$ 的选层，还有
$\mathbb E_\sigma\sum_C |U_C-c\,p_C L_C|=o(D_J)$。后者单独不足以得到 (2)。式 (1) 的首项已由[删除 (1)](delete.md)证明。

## 自选编号时保留原慢增价的节省

先在原表上用同一记号 $M_C,x_C,y_C,d_C,L_C$，随后固定 $J$ 传到极限。令 $F$ 为[压缩稿][cost]的截断透视式，$G_C=(M_C-F(x_C,y_C))_+$，$\widehat y_C(a)=a M_C/\sqrt{1+c a^2r_C^2}$。有
$$
       d_C\le G_C+C L_C.
$$
设 $I$ 为任意编号集合，$\nu_I=\sum_{C\in I}\nu_C$。在[摊开导数稿 (6)–(8)](../exchange/slope.md)中取 $s=0$，只在 $I$ 摊开，保留原质量中撤去的 $S_{>J}$。具体地，该稿的 $m_I$ 为未换的 $\mu-\nu_I$ 加上所选胞的摊开质量。由[自选胞稿末节](../exchange/select.md#原质量的慢增价)，有
$$
    P(m_I)-P(\mu)\le e_J(\sigma)
        -\zeta\{S_{>J}(\mu)-S_{>J}(\mu-\nu_I)\},
$$
其中 $e_J$ 及下文同型的共同上盖均可加大固定倍，$\mathbb E_\sigma e_J\le C\log(2+J)H_J^\circ$。这里 $i\le J$ 沿用移动费用，$i>J$ 只对增加的摊开槽使用该稿 (4)。因核非负对称，花括号至少是 $DS_{>J}(\mu)[\nu_I]/(q+1)$，逐个标记组只需比较有无标记落在 $I$ 和落入的标记个数。换成实际收费的 $m_0$ 时仍另省 $\delta\sum_I G_C$，未选部分的增量为 $O(t^2)$。用摊开导数稿 (8) 并吸收 $\sum_I G_C$ 的小倍，得到某常数 $c_1>0$ 下的
$$
    c_1\sum_{C\in I}
            \{G_C+\zeta DS_{>J}(\mu)[\nu_C]\}
          \le C(\Delta_t+t^2+e_J)+o_J(1)\sum_{C\in I} L_C .
$$
$o_J(1)$ 同时用原质量稿的 $\omega_J$ 和 $W_J$，不比较二者。给定 $\xi>0$，按正部选 $I$ 再取平移期望，固定层送列极限，便有
$$
    \mathbb E_\sigma\sum_C
       \big(G_C+\zeta DS_{>J}(\mu)[\nu_C]-\xi L_C\big)_+
                   \le C\log(2+J)H_J^\circ                          \tag{3}
$$
对充分大 $J$ 成立。固定层的 $x_C$ 按[饱和胞荷 (15)](../entropy/root.md)取平移平均 $L^1$ 极限，$M_C,y_C$ 按[固定剂量传递 (6)](station.md)传递，$M_C\le C_0x_C$ 使 $L_C$ 在零点也连续。慢增价使用有限层连续核和联合尾紧，或先只保留第 $J+1$ 至第 $k$ 层，最后用单调收敛。$\sum_l E_l$ 的几何加权尾由共同多项式上盖消去。

对粗层 $i\le J$，还有
$$
 \mathbb E_\sigma\sum_C D^2S_{\le J}(\mu)[\nu_C,\nu_C]
                         \le C\log(2+J) H_J^\circ .                \tag{4}
$$
固定 $i$ 的两标落同一 $J$ 胞，仅需 $|x-y|\le r_J$，余标均距 $x$ 至多 $r_i$。此处及以下 $r_i=2^{-i}$ 表层宽。用 $g_i\sup_x\mu(B_{r_i}(x))\le C$ 消去 $q-2$ 枚标，余费用至多
$$
       C a_i g_i^2\int\mu(B_{r_J}(x))\mu(B_{r_i}(x))\,d\mu(x)
                  \le C a_i (g_i/g_J)\sqrt{E_i E_J}.
$$
右端用 Cauchy、邻胞覆盖、$M_C\le C_0 x_C$。滑动幂给 (4)。对 $i>J$，同一项逐胞至多 $q DS_{>J}(\mu)[\nu_C]$。故 $P$ 的一阶余项在 (1) 中可由 (3)–(4) 付清。

## 固定饱和荷，改变同胞的原剂量

对每个固定 $1/2\le a\le2$，有
$$
             (y_C(a)-\widehat y_C(a))_+\le o_J(1)d_C.             \tag{5}
$$
在原列令 $g'=a g,\ t'=a t$，于是 $X$ 输入保持 $h$。在[原质量稿 (1)](../packet/transfer.md)取活跃截断参数 $d_0/2$ 即可，因为 $a\le1$ 用凹性，$a\ge1$ 用单调性，都有 $y_C(a)\ge (d_0/2)aM_C$。右边只在该胞用原质量的三次能量，因 $a^3\le8$ 且[合并望远镜 (4)](../audit/compact.md)用原表的 $d_0$，可由 $C\omega_J d_C$ 支付。换回硬端还多 $C t^2M_C$，固定层送极限消失。可在一份子列传递可数稠密的 $a$，再由连续性延拓。$a=1$ 时反函数给
$$
               |\widehat y_C(1)-y_C|\le G_C+o_J(1)d_C .
$$
确实截断段上 $F\ge2M_C$，$y_C\ge\widehat y_C(1)$，不发生负差。未截断段用逆函数的导数上盖一。

真实曲线二阶绝对值由 $C P_Y(\nu_C,\nu_C,\nu_C)\le C d_C$ 支付，用[薄集 (9)](thin.md)及同一合并望远镜。理想曲线的二阶至多 $C L_C$。用 (5) 在 $1\pm h$ 的上盖和在一处的双向界，有
$$
     |y_C'-\widehat y_C'(1)|
           \le C h(d_C+L_C)+h^{-1}\{G_C+o_J(1)d_C\}
                            \qquad(0<h\le1/2).
$$
两份一阶导数均有 $c_0 M_C$ 下盖，且 $\widehat y_C(1)/\widehat y_C'(1)=1+c r_C^2$。先选 $h$ 再取大 $J$，结合 (3)，对每个 $\xi>0$ 得
$$
    \mathbb E_\sigma\sum_C
      \left(M_C\left|\frac{y_C-y'_C}{y'_C}-c r_C^2\right|
                     -\xi L_C\right)_+
                 \le C_\xi\log(2+J)H_J^\circ .                      \tag{6}
$$
未把 $r_C$ 一致趋零作为前提。

## 先去掉邻近的其它胞

令 $\mathcal L$ 为 $L$ 中的 $-b_Y[f]$ 和 $i\le J-2m$ 的奖励之和，其余记作 $\mathcal R$。对每枚 $C$ 存在 $0\le\lambda_C\le C_0$ 及 $\varepsilon_C\ge0$，满足
$$
  \begin{aligned}
     \sup_{0\le a\le1}
      |D\mathcal L(\mu-\nu_C+a\nu_C)[\nu_C]-\lambda_C y'_C(a)|
                   &\le\varepsilon_C,\\
          \mathbb E_\sigma\sum_C \varepsilon_C &\le C H_J^\circ .
  \end{aligned}                                                      \tag{7}
$$
其中 $y'_C(0)$ 为右导数。说明为何按同一张原测度作此比较。取 $z_C$ 为胞心，
$$
        W_C=\mu|_{B_{r_{J-m}}(z_C)^c},
           \qquad N_C=\mu-W_C-\nu_C .
$$
以 $\ell_Y(W_C;z_C)$ 为 $-b_Y[f]$ 的系数。对 $R_i$ 的一份独立收费平移，若 $C$ 在单个收费胞 $P$ 内，取系数 $b_Y(W_C|_P;z_C)$。否则取零并付 $C M_C$，这一情形概率至多 $C2^{i-J}$。将这些系数按平移平均和原权相加即为 $\lambda_C$。由[移场 (1)](../polar/shell.md)撤去 $N_C$，再用[分离 (1)](../polar/path.md)处理内组 $a\nu_C$ 与 $W_C$，整份误差至多
$$
 C \left\{(2^{-\gamma_1 m}+2^{-2m}) M_C+
         M_C|N_C|+\iiint K_X({\rm diam}\{x,y,z\})
                           \,d\nu_C(x)\,dN_C(y)\,d\mu(z)\right\}.
$$
$\gamma_1>0$ 固定。对收费胞只需限制各槽，正上盖仍相同。两式先作用于有界体密度，再用[固定梯度 (2)](../entropy/trace.md)、空球内的连续代表和三点尾紧传递。也可将 $W_C,N_C,\nu_C$ 三份分别磨光，内外分离比例只改常数。取 $B$ 足够大时前两项之和至多 $C J^{-10}$，用 $|N_C|\le C/g_{J-m}$。

最后一项对所有 $C$ 求和。直径在 $(r_{l+1},r_l]$ 时，若 $l\ge J$，与 $x$、$y$ 分居不同胞相伴的概率至多 $C2^{J-l}$。费用至多 $C2^{J-l}E_l$。若 $J-m-3\le l<J$，直接用 $C E_l$。若 $0\le l<J-m-3$，令 $a_0=J-m-2$，因 $|x-y|\le r_{a_0}$，支付
$$
     C g_l^2\int\mu(B_{r_{a_0}}(x))\mu(B_{r_l}(x))\,d\mu(x)
            \le C(g_l/g_{a_0})\sqrt{E_l E_{a_0}} .
$$
超过单位直径的部分用 $C|\mu|\sum_C M_C|N_C|$。这里对细端的切分概率始终作用于原测度的固定三标，未先让它们依赖切法。滑动幂和几何求和证明 (7)。

## 代回极限驻性

对任意读数 $F$，以下简记 $\Delta_C F=F(\mu)-F(\mu-\nu_C)$。细奖励只须控制二阶余量。令 $W_{J-2m}=\sum_{i>J-2m}v_i$，则
$$
 \begin{aligned}
    0\le D\mathcal R(\mu)[\nu_C]&\le W_{J-2m}M_C,\\
    0\le\Delta_C\mathcal R-D\mathcal R(\mu)[\nu_C]
      &\le C W_{J-2m}\{d_C+e_C\},\qquad
           \mathbb E_\sigma\sum_C e_C\le C H_J^\circ .
 \end{aligned}
$$
第二式按[删除 (3)](delete.md)以 $P_Y(\mu,\nu_C,\nu_C)$ 上盖。三标全在 $C$ 内时用 $C d_C$。剩余一标落在 $N_C$ 时按 (7) 的三标费用。落在 $W_C$ 时直径至少 $r_{J-m}/2$，对两枚同胞标用上节粗端的 Cauchy 估计即可。又 $0\le y_C-y'_C\le C d_C$ 由真实曲线二阶界。对 (7) 在 $[0,1]$ 积分，再比较 $a=1$ 的导数，用[极限驻性 (8)](station.md)，给出
$$
 \begin{aligned}
   \Delta_C L-DL(\mu)[\nu_C]
       &=\lambda_C(y_C-y'_C)
                     +O(\varepsilon_C+W_{J-2m}(d_C+e_C)),\\
   |M_C p_C-\lambda_C y'_C|&\le \varepsilon_C+W_{J-2m} M_C,\\
   U_C&=M_C p_C\,\frac{y_C-y'_C}{y'_C}
        +O\!\left(\varepsilon_C+W_{J-2m}(d_C+e_C)
                       +\zeta D^2S(\mu)[\nu_C,\nu_C]\right).
 \end{aligned}
$$
把 $d_C\le G_C+C L_C$、$W_{J-2m}\to0$ 和 (3)–(7) 代回，得 (1)。

最后对 (1) 用立方根的 Hölder 连续性，和式中允许的 $\xi L_C$ 贡献至多 $\xi^{1/3}|\mu|$，其余在层平均下由
$$
        C_\xi \left(N^{3p-1}\log^2(2+N)\right)^{1/3}
$$
上盖，得到 (2)。由 (5) 的 $a=1$ 情形亦有 $L_C\le C d_C$，因为 $M_C-\widehat y_C(1)\ge c_2 L_C$ 且 $(y_C-\widehat y_C(1))_+\le o_J(1)d_C$。结合 $|\mu|^3\le T_J^2\,\mathbb E_\sigma\sum_C L_C$ 得到 $D_J\ge c_3(1+J)^{-2p}$。故所述选层上 (1) 的右端为 $o(D_J)$，先送 $J$ 再送 $\xi$ 即得相应绝对误差结论。

## 和摊开背景的慢增价比较

以[摊开导数稿](../exchange/slope.md)允许的概率体密度 $\rho_C$，置 $m'=\sum_C M_C\rho_C,\ p(z)=P'(m')(z)$。对每个 $\xi>0$ 有
$$
 \mathbb E_\sigma\sum_C
   \left(M_C\int |p(z)-p_C|\rho_C(z)\,dz-\xi L_C\right)_+
               \le C_\xi\log(2+J)H_J^\circ .                        \tag{8}
$$
将 $p_C$ 视为按 $\nu_C/M_C$ 所取的平均。对 $i\le J$，将导数中第一槽也移动到 $C$ 对应的体窗位置，其余槽按 $m'$ 运输，距离至多 $C r_J$，用[自选胞稿末节](../exchange/select.md#原质量的慢增价)的同胞核 Lipschitz 界，求和代价至多 $C a_i2^{i-J} E_i$。$i>J$ 时摊开端同稿 (4) 给 $C\log(2+J)H_J^\circ$ 总费，原端用 (3)。从而 (8) 成立。因 $r_C$ 有界，(1) 中的 $p_C$ 可换为摊开背景的体窗平均，(2) 亦然。
