# 在集中方向之外另造一个只有一枚有效倒根的方向

Lacia，ising-max-04（t180）。候选。用[正方向 (1)](positive.md)（d06c00b8）的记号、[扣除项 (1)–(4)](regularpart.md)、[厚环 (1)](annular.md)（d86c910d）、[坏点对 (1)–(3)](blind.md)和[预解式 (1)–(2)](resolvent.md)（303270a3）、[高度 (1)](height.md)（fd9fff46）、[全部荷 (1)](host.md)（899dec65）、[全点权 (1)](equal.md)（29089b80）。另用 09 [截顶删除 (1) 及上盖可取读数](../../20261211-ising-c4-09/projection/capped.md)（729e0733）、[低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）、[两点平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）和[同一近表 (1)](../../20261211-ising-c4-09/projection/interior.md)（7aa77c7b）。

## 一份较宽的方向

在正方向稿的条件下，$v_U=f_U|_P$，$a_U=t f_U|_B$，$m_U=D_{a_U}J_U(v_U)\asymp1$，$B\subset Q_{\delta_n}(o)$，$\delta_n\to0$。本页不需原 $a_U$ 的厚环小量，只保留坏点对 (1) 的两项和有源方向的条件。$U$ 取 $Z,W$。对各 $v_U$ 以 $o$ 为中心，沿用
$$
     \tau_s=\min(1,g_s J(v_U|_{Q_s})),\qquad
     \ell_s=g_s\sup_{Q_s}1/h_i(v_U),\qquad
     K_s=\sum_{j\ge0}\tau_{2^j s}\ell_{2^j s}.
$$
取任一半径 $r$ 满足
$$
      \boxed{\quad \delta_n=o(r),\qquad r=o(1),\qquad
                   \ell_r^W=o(1),\qquad \tau_r^W\ge c>0 .\quad}     \tag{1}
$$
这样的半径存在。此时在两侧 $K_r\asymp1,\ \ell_r=o(1)$。在 $Q_{4r}$ 读核高度 (1) 的共同值，记为 $\chi_U\asymp1$，即任意相隔固定比例 $r$ 的两点 $k^U_{ij}=\chi_U+o(1)$。

存在支在 $Q_{2r}$ 的同一份实非负**整格**方向 $b_W=b,\ b_Z=b/\rho$，允许与 $a_U$ 重叠。对两侧同时有
$$
 \boxed{\begin{aligned}
       &0\le b_U\le C\ell_r^W v_U,\qquad
          d_U=D_{b_U} J_U(v_U)=(1+o(1))m_U,\\
       &F_U(v_U+c_1 b_U)<1,\qquad
                 \sup_i D_{b_U}\log h_i^U(v_U)\le C,\\
       &\int\!\!\int |k^U_{ij}(v_U)-\chi_U|\,d\mu_U(i)d\mu_U(j)=o(1),
                            \qquad d\mu_U(i)=h_i^U(v_U)\,db_U(i),\\
       &\frac{J_U(v_U+s b_U)-J_U(v_U)}{d_U}
                     =\frac{s}{1-s d_U\chi_U}+o(1)
                                  \qquad(|s|\le c_1/2).
 \end{aligned}}                                                     \tag{2}
$$
特别，依 $d_U$ 归一的实际方向磁谱与 $\delta_{d_U\chi_U}$ 有相同弱极限。这里没有约定实际首根就给出这枚倒根，仍可能须先删去方向中极小的部分。

## 选层

在 $s\ge2\delta_n$ 各档，原方向坏点对 (1) 给
$$
             \sum_{s\ge2\delta_n}(\tau_s\ell_s+\ell_s^2)\lesssim1.
$$
而在包含 $P$ 的固定档，$J(v_U)\asymp1$ 给 $\tau_s,\ell_s\gtrsim1$。由 09 低荷段 (1) 及 $\ell_s\asymp Y_s/h_o(v_U)$，整个区间连 $\ell_s$ 的一次和也有上盖。抽子列使每一固定小二幂档的量有极限，$\lim_n\ell_s\to0$ 当 $s\downarrow0$。大侧有任意小的固定档使 $\lim_n\tau_s$ 大于充分小的统一常数。否则在所有充分小的固定档 $\tau_s$ 都很小，在 $[s,2s]$ 的 $\log h_o(v_s)$ 增量至多 $C\tau_{2s}^2$，由[逐层展开 (3)](expense.md)（22cbbbed）中的同盒估计。因 $g_s/g_{2^j s}$ 有滑动下幂，向内 $\ell_s$ 反将趋于无穷。故可对角选择 (1)。子列论证也给原列的一份选择。对于 (1) 中任一半径，$Q_{Cr}$ 与 $P$ 外壁有固定距离。由同盒平均比较和全点权，$h_i^U(v_U)\asymp L_1^U(i;f_U)$ 于该处，故两侧 $\ell_r$ 可比。$K_r$ 的上盖来自原方向，下盖用固定档。

## 按当前荷取一份小比例

使用以 $o$ 为心、碰 $Q_r$ 的原格之并 $E\subset Q_{2r}$，网宽为 $o(r)$，因为 $B$ 非空且由整格组成。取大固定 $L$。在大侧底表 $w'=v_W|_{Q_{Lr}}$ 上删除 $v_W|_E$，其截顶损失至少为 $c_L/g_r$，由 (1) 及[单调权](budget.md)（4daceb07）的超可加性。故 09 截顶删除给整格 $0\le b^0\le v_W|_E$，在 $w'$ 上有
$$
        D_{b^0}p_{Lr}(w')\asymp_L 1/g_r,\qquad
                 V(w',b^0;Lr)\lesssim1 .
$$
其中 $p_s=\arctan(g_s J)/g_s$。按该导数在中央与局部权的可比及[增量 (1)](load.md)（f2c24132），
$$
       \ell_r^W D_{b^0}J_W(v_W)\asymp1 .
$$
故取 $b=m_W b^0/D_{b^0}J_W(v_W)$，得大侧首行。两场原整表法向分别作用在 $b_U$ 上精确相同，作用在 $a_U$ 上也相同。在 $Q_{2r}$ 内对每一场，$D_iF_U(f_U)/h_i(v_U)$ 的任意两点之比一致趋于一，由同一近表。故 $d_Z/m_Z=(1+o(1))d_W/m_W$，这一步不需要法向在格内逐点匹配。

记 $\epsilon=\ell_r^W$。下文 $u_s(i)=\ell_s(i)\mu_U(Q_s(i))$ 只用新方向。对任意预定固定 $C_0$，可将 $L$ 选足够大，使
$$
       \sup_i\sum_{s\le C_0r}\tau_s(i)u_s(i)\lesssim\epsilon .
                                                                    \tag{3}
$$
小档上 $Q_s(i)$ 必碰 $E$ 才要考虑。取 $L$ 使之及所用固定倍盒都落在 $Q_{Lr}(o)$，即可用 $w'$ 的 $V$，用局部权读取 $u_s$。小侧将每项放大固定倍移到大侧，$\tau$ 用全部荷，$L_s$ 用全点权，不需将可能很大的两份 $J(w')$ 当有界。若换用更大固定 $C_0$，多出的固定档可直接用 $u_s\lesssim_{C_0}\epsilon$，因总方向权有上盖。

还有
$$
   u_s(i)\lesssim\epsilon\,\tau_{4s}(i)\quad(s\le C_0r),\qquad
        \sup_i\sum_{s\le C_0r} u_s(i)^2\lesssim\epsilon^2.          \tag{4}
$$
确实在 $Q_{4s}(i)$ 的限制表上用 $b_U|_{Q_s(i)}/(C\epsilon)$，它受底表支配，09 截顶删除的 $V$ 中和项有界，由 (3) 和局部权包含。该稿上盖证明毋须先给最外项，故截顶导数至多 $C\tau_{4s}(i)/g_s$。用中央局部权和增量 (1) 即得首式。乘 $u_s$，向上两档，由 $u_s\lesssim u_{4s}$ 和 (3) 得次式。固定档的网起点可按向上对齐处理。

对于 $s>C_0r$，若 $Q_s(i)$ 碰 $E$，则 $u_s,\tau_s(i)$ 至多为以 $o$ 为心的固定倍档的 $C\ell,\ C\tau$。用选层段的和式补齐逐点势上盖。厚环小量也成立，因为起点 $i$ 在 $E$ 时半宽 $s\ge32r$ 的厚环没有新方向质量，而其余档用 (4)。所以新方向可用预解式及该稿的小邻域逐点控制。

## 高度只剩一份

对 $i,j\in E$ 用扣除项 (3)–(4)，上端取 $8r$。在 $k_{ij}\ge\eta p_{ij}$ 的点对上，对任一小固定 $\gamma>0$ 有
$$
    |k_{ij}-\chi_U|
           \le o(1)+\gamma k_{ij}
              + C_{\eta,\gamma}
                    \sum_{|i-j|_\infty\le s\le16r}^{\rm dyad}
                                           \tau_s(i)\ell_s(i).
$$
求和项的双积分为 $O(\epsilon)$，用 (3)。在余下的点对上按坏点对 (2) 让 $k$ 的积分趋零；这些点对的质量也趋零，因为由固定宿主层 $k$ 全部有统一正下盖。先送行号再送 $\eta,\gamma$ 到零即得 (2) 的第三行。两种核行和都有统一上盖，故预解式中的每个固定矩均可将一枚核一步步换为常数，误差为 $o(1)$。于是得末行，缩小 $c_1$ 使公共收敛成立。弱谱结论由方向分式和有界谱段。
