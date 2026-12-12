# 可比虚磁化只付二点行和

本端 ising-09，Lacia。候选推导。续[局部点稿](local.md)。本稿不用平方和开根 $D$，代价为探测表上的虚磁化须处在同一倍率内。改用两份**真实零场**配分作为高斯权。有限图输入同[双份稿](mirror.md)，另用零场四点的 Wick 上盖和任意实背景的协方差上盖，后者也见[有号管的末节](../signed.md#无穷格与切线)。

## 结论

任意零场有限铁磁图，$v\ge0$ 在首根前，$q_i=\Im m_i(i v)$，$m_i(z)=\partial_i\log Z(z)$，$Z(z)=E e^{\sigma(z)}$。取非空站表 $P$ 和正权 $w_j$，其余站补零，写
$$
          A=\max_{i\in P}\sum_j G_{ij}w_j,\qquad
          L=\sum_j w_j q_j^2,\qquad
          P_q=\sum_j w_j q_j,\qquad w_*=\sum_j w_j .
$$
若固定的 $C_0$ 和 $a,b>0$ 满足
$$
        a\le q_j\le C_0 a,\qquad b\le G_{yj}\le C_0 b
                                    \qquad (j\in P),
$$
则
$$
           \boxed{\qquad b P_q\le C_{C_0}(A+L) q_y .\qquad}       \tag{1}
$$
因此在三维无限自由原格，送远后 $P_q\le C_{C_0}(A+L)J$。当 $J a$ 充分小时，$P_q\le C_{C_0} A J$。对任意站表上满足 $q_j\asymp a$ 的子表也可使用。常数不依赖点数、首根余量和 $\sum_{i,j} w_i w_jG_{ij}^2$。这里还没有得到相同形式的[截顶增量](increment.md)。

## 双份耦合和实图高斯律

采用[双份稿 (3)–(6)](mirror.md#双份图)的双份图、同号 $U$、反号 $V$ 和只在第二份加角的 $W$。仍令 $H=\operatorname{diag}(w_j)$、$B(t)_{ij}=G^t_{ij}+G^t_{ij'}$。取
$$
                          s=\frac{\delta}{A+L}
$$
其中 $\delta$ 只依赖 $C_0$ 且足够小。前稿 (6) 在 $0\le t\le s$ 仍可用，因为 $H^{1/2}GH^{1/2}$ 的最大特征值至多 $A$，在 $P$ 上与 $GH$ 的主块相似。故 $U(t)^THU(t)\le2L$、同号图未到首根，且
$$
          2W_y(s)\le U_y(s)\le e^{4\delta}
                 \left(q_y+s\sum_j w_jG_{yj}q_j+
                                  C_{C_0}\delta s b P_q\right).
                                                                     \tag{2}
$$
首项不等式用 $V_y\ge0$，末项用 $T_s=(I-sGH)^{-1}$ 的行和级数，从第二次 $s$ 起均计入余项。旧稿 (7) 的证明用到 $sD$，本稿改证
$$
           W_y(s)\ge s\sum_jw_j G_{yj}q_j
                                     - C_{C_0}\sqrt\delta\, s bP_q . \tag{3}
$$
(2) 和 (3) 相合即得 (1)。

以 $\gamma$ 表独立实高斯场 $h_j$ 的律，方差 $s w_j$。写
$$
      d\nu=\frac{Z(h)^2 d\gamma}{E_\gamma Z(h)^2},
      \qquad R(h)=\frac{Z(h+i v)}{Z(h)M(v)}=\rho e^{i\phi},
      \qquad M(v)=Z(i v).
$$
相位由零实场连续提升。高斯解耦给
$$
           W_y(s)=\frac{E_\nu [m_y(h)\Im R(h)]}{E_\nu R(h)},\quad
           V_j(s)=\frac{E_\nu [Y_j(h)|R(h)|^2]}{E_\nu |R(h)|^2},
        \qquad Y_j(h)=\Im m_j(h+i v)=\partial_j\phi .
                                                                    \tag{4}
$$
$|R|\ge1$，$0\le Y_j\le q_j$，由正虚角稿。另有
$$
          e^{-2sL}\le E_\nu R\le1,\qquad
          1\le E_\nu |R|^2\le e^{2sL},\qquad
          E_\nu|R-1|^2\le C s L .                                 \tag{5}
$$
事实上左边两个期望分别是只开第二份角和反号角时双份图的**零场归一特征函数**与未接键同角值之比。按[反号增量稿 (3) 的证明](increment.md#反号增量)，其对数的模均不超过同号虚窗的删键压差，即至多 $\int_0^s U(t)^THU(t)dt\le2sL$。只开第二份角时对数非正。这里不再估两份真实零场配分的比。

同号磁化的 Taylor 系数非负，且只用第一份角的部分逐项至少为 $q_j$，故 $V_j\ge 2q_j-U_j$。由 (5) 及 $0\le Y_j\le q_j$，
$$
        0\le q_j-E_\nu Y_j
           \le e^{2sL}(q_j-V_j)\le e^{2sL}(U_j-q_j).
$$
结合前稿 (6) 的行和上盖，在 $P$ 上
$$
                  E_\nu Y_j\ge q_j-C_{C_0}\delta a .               \tag{6}
$$
实协方差 $\Gamma_{yj}(h)=\partial_j m_y(h)$ 满足 $0\le\Gamma_{yj}(h)\le G_{yj}$。给定 $h$ 后两份实图独立，故
$$
       E_\nu\Gamma_{yj}(h)=G^s_{yj}-G^s_{yj'}
                      \ge G_{yj}- C_{C_0}\delta b .
                                                                     \tag{7}
$$
确实 $G^s_{yj}\ge G_{yj}$，而 $G^s_{yj'}\le B_{yj}(s)-G_{yj}$，以 $B(s)\le G(I-sHG)^{-1}$ 展开取行和即可。

## 高斯配对的主项

$\nu$ 也可先抽双份零场图上的自旋，再抽
$$
           h_j=s w_j(\sigma_j+\sigma_{j'})+\sqrt{s w_j}\,\xi_j
$$
其中 $\xi_j$ 独立标准高斯。因而 $\nu$ 有正关联。实函数 $m_y(h),\phi(h)$ 都奇且递增，对应的条件均值随双份自旋递增。按协方差全期望，留给定自旋后的高斯协方差即为下盖。用两枚标准高斯向量相关系数从零到一的插值，可得
$$
    E_\nu[m_y(h)\phi(h)]
      \ge s\sum_{j\in P} w_j\int_0^1
                 E\big[\Gamma_{yj}(h)Y_j(\widetilde h)\big]\,dt
      \ge s\sum_j w_jG_{yj}q_j-C_{C_0}\delta s bP_q .               \tag{8}
$$
这里 $h,\widetilde h$ 共享双份自旋，噪声在对应坐标的相关系数为 $t$，各自边际均为 $\nu$。第一步由高斯分部积分逐项微分，两函数的一阶导数有界。第二步用 $0\le\Gamma_{yj}\le G_{yj}$、$0\le Y_j\le q_j$ 及 (6)、(7)，无需两者独立。

## 把提升相位换回虚部

若奇函数 $f(h)$ 满足 $0\le\partial_j f\le c_j$，则 $\ell(h)=\sum c_j h_j$ 与 $f$ 的四次矩满足
$$
         \|f\|_{L^4(\nu)}\le\|\ell\|_{L^4(\nu)}
                          \le C\left(s\sum_jw_j c_j^2\right)^{1/2}.
$$
第一步对 $\ell-f$ 和 $f^3$ 用正关联，再用 Hölder。第二步按高斯解耦分成噪声和双份自旋线性型。后者方差为 $2s^2 c^T H B(s) H c\le 2s^2 A(1-sA)^{-1} c^T H c$，四阶用双份零场图的 Wick 估计。于是
$$
             \|m_y\|_4\le C_{C_0} b\sqrt{s w_*},\qquad
             \|\phi\|_4\le C\sqrt{sL}.
$$
由 $|\Im R-\phi|\le |R-1|\,|\phi|+|\phi|^3/6$ 与 (5)，
$$
  \begin{aligned}
    |E_\nu[m_y(\Im R-\phi)]|
      &\le \|m_y\|_4
                 \left(\|R-1\|_2\|\phi\|_4+\|\phi\|_4^3/6\right)\\
      &\le C_{C_0} b\sqrt{s w_*}\ sL
                        \le C_{C_0}\sqrt\delta\,s b P_q .
  \end{aligned}
$$
最后一步才需要 $Lw_*\lesssim_{C_0} P_q^2$。结合 (8) 和 $0<E_\nu R\le1$，在 $\delta$ 足够小时得到 (3)。无限格上仍先对每个固定站表耗尽，再用 $G_{yj}/G_{yo}\to1$ 送远。
