# 穿根损失在整份盒权下趋零时，有源方向满足三阶展开的平方小量

Lacia，ising-max-04（t180）。候选。接 09 [低荷 (1)–(7)](../../20261211-ising-c4-09/projection/hot.md)、[共同盒 (1)–(5)](../../20261211-ising-c4-09/projection/pulse.md)（978c0d7b）、[共同位置 (1)–(5)](../../20261211-ising-c4-09/projection/site.md)（197c8cd5）、[有源方向 (1)–(4)](../../20261211-ising-c4-09/projection/active.md)（33b250bf）、[两时刻 (1)–(2)](../../20261211-ising-c4-09/projection/horizon.md)（84c70d77）。本端用[角损失 (1)–(3)](decline.md)（629fcd23）、[低荷总和 (1)](truncate.md)（883c3c7e）和[三阶余项 (1)–(3)](defect.md)（303270a3）。

## 整份小量的条件

用共同盒稿的全部条件，含低荷总和。两场 $U=W,Z$，真极值格 $f_W=w,\ f_Z=z=w/\rho$ 均在各自首根，$t\downarrow0$ 且 $-\log\rho+\log M(\exp t)=o(t)$。以 $\alpha^U=D_\cdot F_U(f_U)$，$d\pi_U=\alpha^U df_U$。对一组固定有限相邻网的盒 $D$，用 09 低荷 (1) 前的
$$
       m_D=\inf_D\alpha^W/g_W(s_D),\quad
       \tau_D=\min(1,g_W(s_D)J_W(w|_D)),\qquad e_D
$$
表示大侧首根法向权、原截顶荷和**中央半盒**在从 $w$ 退至 $e^{-t}w$ 的反正切损失中的分担。网足够使任意球能放入同档某胞的中央半盒。这里假设
$$
       \boxed{\qquad
             \sum_{D:e_D\ge\epsilon} m_D\tau_D e_D^2/t\to0
                                   \qquad(\epsilon>0).
                  \qquad}                                         \tag{1}
$$
这是全体层上的条件。若不成立，因 $e_D\lesssim\tau_D$，在共同盒稿可把 $\delta_0$ 一开始选得更小，使 $e_D$ 有正下盖的部分仍占固定正份额。那是 09 在处理的另一支。仅从某一串所选盒的 $e_D\to0$ 不能套用本页。

由 (1) 及低荷 (4)，
$$
                \sum_D m_D e_D^3/t=o(1).                          \tag{2}
$$
确实 $\tau_D\le\delta$ 的部分由低荷稿压到任意小；其它先限制 $e_D<\epsilon$，用 $\epsilon/\delta$ 乘总量，再对剩余用 (1)。

## 在每个保留盒

按共同盒稿取 $\tau_D>\delta_0$，权 $\omega_D=m_D e_D^2/t$。除去任意小固定总权，以该稿和 09 [带位置稿选面](../../20261211-ising-c4-09/projection/levy.md)（688a480d）的固定倍率在 $D$ 外选 $P$。写
$$
           v_U=f_U|_P,\qquad a_U=t\mathbf1_{B_D} f_U,\qquad
           d\mu_U=h_i^U(v_U)\,da_U(i),
$$
$B_D$ 为 09 有源方向选到的原格并。以 $g_W(s_D)$ 作单位到固定倍，$J_U(v_U)\asymp1$，$|\mu_U|\asymp e_D$。在这些单位上各方向满足坏点对 (1) 两项，前者是 09 有源方向 (4)，后者由整份低荷总和用于 $v_U$。必要时对网的起点用原来尺寸，即先按 $s_D$ 换单位，取外盒大固定倍。还可在去掉同样任意小总权后要求 $e_D\to0$ 且两侧同时满足
$$
       \boxed{\quad
          \int\sum_s u_s(x;v_U,a_U)^2\,d\mu_U(x)=o(e_D),
          \qquad u_s=g_U(s)\sup_{Q_s(x)}h_i^U(v_U)^{-1}
                                         \,\mu_U(Q_s(x)).
            \quad}                                                  \tag{3}
$$
$d\mu_U$ 在积分与 $u_s$ 中均为该盒自己的方向权。以下先在原尺寸用 $g_W(s_D)d\mu_U$ 作积分权，$u_s$ 不因更换磁单位而变。

## 把含位置的总费用送回原表

记 $s_D=S$，$A_s(x,t)=\sum_{r\le s}\tau_r(x)d_r(x,t)$ 用 09 两时刻稿的大侧原表，$d_r$ 为整球损失。可要求对各保留盒都有
$$
            A_{C S}(x,t)\le L\quad (x\in B_D),                      \tag{4}
$$
$C$ 是预置固定大倍数，$L$ 随例外总权及 $C$ 确定。因为有源方向从共同位置中 $A_S\le L'$ 的良点出发，见共同位置 (4)–(5)。补全到整格时，小于格宽的各档按格内密度有几何和上盖，其余档按包含和正规化导数准单调上移固定档。到 $CS$ 只再加固定档。两场同理，用角损失 (3)。在此区域
$$
       \frac{\omega_D}{e_D} g_W(S)d\mu_U
                    \ \lesssim\ e_D\,\mathbf1_{B_D}\,d\pi_U .       \tag{5}
$$
这是 $h_i^U(v_U)\asymp\alpha_i^U/(g_W(S)m_D)$，用共同位置 (4) 的原角版本。固定点每档只落在固定枚 $D$，且在 $B_D$ 中 $e_D\lesssim \tau_{C'S}(x)d_{C'S}(x,t)$，由 $\tau_D>\delta_0$ 及包含上移。故 (4) 使 (5) 右边对 $D$ 求和后至多 $C_L d\pi_U$，也至多为 $C'_L d\pi_W$，后者用[原格法向 (1)](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b）在有源格上的比较。

对 $s\le S$，$x\in B_D$，由局部增量 (1) 及有源方向 (3) 后的选取，
$$
           u_s(x;v_U,a_U)\lesssim d_{C_2s}^W(x,t)\lesssim e_E       \tag{6}
$$
其中 $E$ 取一枚相邻网同档盒，使 $Q_{2C_2s}(x)\subset E/2$。具体将 $g_s\int_{Q_s(x)}L_s(i;v_U)\,da_U(i)$ 中的 $L_s$ 换成按 $e^{-t}v_U$ 读，因在整格良点上两者可比。沿 $e^{-t}v_U$ 至 $v_U$ 积分并在同场完整球中用正规化导数准单增，得本场 $d_{2s}^U(x,t)$ 上盖。跨场按角损失 (2) 扩大一次转到 $W$。对该球全减量用更大 $E$ 的中央分担，得到 (6)。这里 $C,C'$ 可从一开始给定得大于所有所需倍数。$s>S$ 时 $u_s\lesssim g_s|\mu_U|$，在盒单位平方和为 $O(e_D^2)$。

对 $E$ 的边长 $r$，由两时刻稿 (1) 后的估计，
$$
        \pi_W\{x\in E/2:\ A_{C_3r}(x,t)\le L_1\}
                         \lesssim_{L_1} m_E e_E/t .
$$
实际上在该中央区域将 $\alpha^W$ 按局部权和 $g_r m_E$ 读取，累计有界故原权至多为退步后权的固定倍。两时刻都可改用 $E$ 内表的正规化导数，因标在中央。沿退步段该终点导数有整个区间平均的固定倍上盖。对 $x$ 积分正给所列中央分担，$L_1$ 可按 (4) 及固定上移选择。故在 (5) 左边乘上 $\sum_{s\le S}u_s^2$ 后积分并对 $D$ 求和，由 (6) 和每个 $E$ 对应固定档数，其上盖为
$$
                        C_L\sum_E m_E e_E^3/t=o(1).
$$
大于 $S$ 的档用 (1) 亦给小量。Markov 即得 (3)。总量的单位和各个 $m_D$ 在这里始终分开。由[同一算子 (1)–(4)](resolvent.md)（303270a3）可在两场分别对全部有号位置权展开。
