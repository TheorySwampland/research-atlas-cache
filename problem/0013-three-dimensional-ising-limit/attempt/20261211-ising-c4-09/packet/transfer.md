# 两侧磁荷比较只向原质量的三次能量计费

Lacia，ising-09。本页是[一胞磁荷费用 (2)、(4)–(11)](../tail/charge.md)的加强。保留该稿的上游候选前提，特别是**固定组宽的切口估计 (6)**。主要改动有两处。在凸余量中保留三次的荷比，在不同组之间始终用最初那张分配搬运到后代。于是费用可从 $X$ 的实际磁荷三次量换成 $Y$ 表所加的原质量三次量。这里只处理内场，未把磁荷误差直接传到外场。

## 结论

沿用[一胞稿](../tail/charge.md)的全部记号。特别 $g\ge0$ 为有界紧支体密度，$\mu=g\,dx$，$h=g/t$，$0<t\le1$，$ct^2\le1/2$，$c$ 是共同短距三次比的下确界。对任一胞 $C$ 记
$$
       M_C=\mu(C),\quad x_C=Q_X(h\mathbf1_C),\quad
       y_C=Q_Y(g\mathbf1_C),\quad
       z_C=y_C/x_C,\quad u_C=\min(z_C,z_*).
$$
空胞均略去，$z_*$ 及 $F$ 取一胞稿中由固定 $0<\zeta\le1$ 定义的截断与函数。固定二进立方网格 $\mathcal P_l$，胞宽 $r_l=2^{-l}$，$K_l=K_X(r_l)$。设非增的 $\eta_l\downarrow0$ 在所用 $J$ 及其后满足
$$
          \sup_{P\in\mathcal P_l}\sqrt{K_l}\,x_P\le\eta_l .
$$
则存在只依赖两场、上游常数、$\eta$ 与 $\zeta$ 的非增序列 $\omega_l\downarrow0$，对充分大 $J$ 有
$$
  \boxed{\quad
   \sum_{C\in\mathcal P_J}
        \left(F(x_C,y_C)-\frac{M_C}{\sqrt{1-ct^2}}\right)_+
       \le \sum_{l\ge J}\omega_l\, \mathcal M_l,\qquad
         \mathcal M_l=K_l \sum_{P\in\mathcal P_l} M_P^3 .
   \quad}                                                          \tag{1}
$$
若 $y_C\ge\zeta M_C$，则同样可把左侧换成[一胞稿 (3)](../tail/charge.md)中的 $\sum_C(y_C-y^*(M_C,x_C))_+$，右侧乘常数。若所有细胞均有 $y_P\ge\zeta M_P$，则还可把右侧换成 $\zeta^{-3}\sum_{l\ge J}\omega_l K_l \sum_{P\in\mathcal P_l} y_P^3$。特别是只须在 $Y$ 侧为逐层的原质量付费。可在每一枚 $J$ 层胞内单独使用 (1)，费用只计其后代。

## 保留荷比的组内比较

沿用一胞稿的嵌套随机矩形分划 $\mathcal B_l$。给定一组顶层 $a$、底层 $b>a$，记 $d=b-a$。每个组顶胞 $C$ 的底胞记为 $D$，凸余量 $I_C$ 如该稿 (4)，其下盖为
$$
       I_C\ge c_0\sum_{D\subset C}x_D(u_C-u_D)_+^3,                \tag{2}
$$
因为 $u_C\le z_*$。记 $I_a=\sum_{C\in\mathcal B_a}I_C$，此量随本组底层 $b$ 改变。$\xi_C,\upsilon_C$ 为分别只在 $C$ 内施场的磁荷分配，$\xi_C(C)=x_C$，$\upsilon_C(C)=y_C$，任意 $P\subseteq C$ 上 $\xi_C(P)\le x_P,\ \upsilon_C(P)\le y_P\le M_P$。记
$$
       E_l(\nu)=K_l\int \nu(B_{r_l}(v))^2\,d\nu(v),\quad
       U_a=\sum_{C\in\mathcal B_a} F(x_C,y_C).
$$
对某一固定 $\gamma\in(0,1/2)$，有如下条件期望估计。下标 $a$ 表给定 $\mathcal B_a$ 及此前历史，分组层号先固定，
$$
 \begin{split}
    E_a[U_a-U_b+\tfrac12 I_a]
      &\le \sum_{l\ge a}
          \left(\epsilon_d(a) 2^{-(l-a)/2}
                         +C2^{-\gamma|l-b|}\right)
            \big(\mathcal M_l+H_{a,l}\big),\\
     H_{a,l}&=\sum_{C\in\mathcal B_a}u_C^3 E_l(\xi_C),
                \qquad \epsilon_d(a)\longrightarrow0
                        \quad(a\to\infty,\ d\text{ 固定}).          \tag{3}
 \end{split}
$$
其中 $C,\gamma$ 与组宽无关。说明相对于[一胞稿 (6)–(11)](../tail/charge.md)的三处变化。

* 在软代理误差 (8) 中，直径层 $l<b$ 的三标若直径大于 $4r_b$，用[核幂模 (1)](kernel.md)在实际切线上的版本，移动至代理位置只需 $C2^{-\gamma(b-l)}K_l$。其余粗侧有限层及细侧仍用原证明。故 (8) 的右侧可用 $C\sum_{l\ge a}2^{-\gamma|l-b|} E_l(\nu)$，无需预设宽度门槛 $N$。
* 在 (10) 以 $u=u_C$ 记荷比。共同小测度 $\nu_0$ 和 $u\bar\xi_C$ 的总质量都至多为 $u x_C$。删减时两枚未动槽可各保留这个因子，同窗 (9) 的误差也只需按 $\nu_0$ 质量的三次幂计。因而该式改为
  $$
   c u^3 A_X(\bar\xi_C)-A_Y(\bar\upsilon_C)
       \le C_d K_a u^2 x_C^2
                   \big(x_C^{2/3} I_C^{1/3}+\Delta y\big)
                               +o_d(1) K_a u^3 x_C^3 .
  $$
  乘有界的 $f'(z_C)$ 后，首项中含 $I_C$ 的部分由 Young 上盖为 $\tfrac12 I_C+C_d K_a^{3/2}u^3 x_C^4$。后项至多 $C_d\eta_a u^3 E_a(\xi_C)$，这里 $E_a(\xi_C)=K_a x_C^3$ 因为顶胞直径至多 $r_a$。含 $\Delta y$ 的项按一胞稿 (6) 支付 $C_d\eta_a^2 W_a(\upsilon_C)$。此段 $E_a(\xi_C)$ 是能量，$E_a[\cdot]$ 才是条件平均。
* 代回一胞稿 (4) 时，$\Delta x$ 及其所有误差均带 $u^3$，故原来用 $X$ 的层能量上盖处可以完整保留 $H_{a,l}$。同时 $\upsilon_C\le\mu|_C$，$\sum_C E_l(\upsilon_C)\le E_l(\mu)\le C\mathcal M_l$，末步由固定网格邻胞覆盖与三数乘积的立方和上盖。即得 (3)。

## 一份分配穿过后续各组

将全部组选中的层号固定为 $J=a_0<a_1<\cdots$。每个组顶 $a$ 的下一层号写成 $b=a^+$，后面的组顶用 $s$ 表。本节所用求和变量 $a,s$ 只取选中层号，$l$ 取全体整数层号。给定任意实现，对 $0<\kappa<\min(\gamma,1/2)$ 有
$$
     \boxed{\quad H_{a,l}\le C\mathcal M_l+
            C_\kappa\eta_l^2
             \sum_{a\le s<l} 2^{\kappa(s-b)_+} I_s
                    \qquad(l\ge a). \quad}                       \tag{4}
$$
这一步不要求各底胞的荷比接近，也没有将子场的梯度与父场梯度等同。

固定 $C\in\mathcal B_a$。以 $P\in\mathcal B_l$ 的后代分划 $C$，此处 $P$ 是宽度 $r_l$ 门槛处的矩形。每枚矩形的边长在 $[r_l/9,r_l]$，故
$$
       E_l(\xi_C)\le C K_l\sum_{P\subset C}\xi_C(P)^3,\qquad
       K_l \xi_C(P)^2\le K_l x_P^2\le C\eta_l^2.
$$
首式用邻胞及立方和；后一式用一枚矩形至多碰固定枚原网格立方和 GHS 次可加。也有 $K_l\sum_{P\in\mathcal B_l}M_P^3\le C\mathcal M_l$。

对 $v\in P$，令 $u_s(v)$ 为其所在 $\mathcal B_s$ 胞的截断比，令 $t_l$ 为首个不小于 $l$ 的选中层号。把 $P$ 切到 $\mathcal B_{t_l}$，其中任一胞 $D$ 有 $u_D\xi_C(D)\le u_D x_D\le y_D\le M_D$。沿祖先链累加比值下降，得
$$
    u_C\xi_C(P)
       \le M_P+\int_P \sum_{a\le s<l}
                 (u_s(v)-u_{s^+}(v))_+\,d\xi_C(v).
$$
注意积分从始至终只有同一测度 $\xi_C$。将两边立方，对积分用 Jensen；跳降之和的三次幂按权 $2^{\kappa(s-b)_+}$ 用 Hölder，余因子有界，因为 $s<b$ 仅有 $s=a$ 一项。乘 $K_l$ 后，积分项前面的 $K_l\xi_C(P)^2$ 由 $C\eta_l^2$ 支付。对 $P,C$ 求和，固定 $s$ 的积分满足
$$
    \sum_{C\in\mathcal B_a}
       \int_C (u_s(v)-u_{s^+}(v))_+^3\,d\xi_C(v)
               \le \sum_{D\in\mathcal B_{s^+}}
                         x_D (u_{\rm parent(D)}-u_D)_+^3
               \le C I_s .
$$
母胞取 $\mathcal B_s$ 中含 $D$ 的胞。这里仅使用 $\xi_C(D)\le x_D$，无需重新分配 $\xi_C$。由此得 (4)。

## 汇总与吸收

按[一胞稿末节](../tail/charge.md)选组宽和偏移。也可把 $m_j$ 取成[共同短距稿](template.md)中长台阶的形式，令 $m_j\to\infty$，$m_j\le\sqrt{j+1}$，相邻升级的下标比至少四，同时 $\max_{1\le d\le4m_j}\epsilon_d(j)\le1/m_j$。从 $J+1$ 开始分段，首段长 $m_J$，后续段长取前段末层的 $m$ 值。每段独立均匀选一层作组底，层号与矩形切分独立。相邻层差满足上述宽度门槛。先固定选中层号，取 (3) 的全期望，再代入逐实现的 (4)。记
$$
       \lambda_{a,l}=\epsilon_{b-a}(a)2^{-(l-a)/2}
                          +C 2^{-\gamma|l-b|}.
$$
按每个被收费的组顶 $s$ 求和，存在与 $s$、分组实现无关的上盖
$$
       \sum_{a\le s}\sum_{l>s}\lambda_{a,l}2^{\kappa(s-b)_+}\le C'.
                                                                    \tag{5}
$$
确实 $a=s$ 时两项各是几何和。$a<s$ 时 $b\le s$，两项分别至多 $C2^{-(1/2-\kappa)(s-a)}$、$C2^{-(\gamma-\kappa)(s-b)}$，而各 $a$ 及各 $b$ 分别不重复。故 (4) 的第二项在总和中至多收费 $C'\eta_J^2\sum_s I_s$，取 $J$ 足够大即可由 (3) 左侧吸收。

对固定 $t,g$ 可在无穷和中作此吸收。确实 $\sum_l\mathcal M_l<\infty$，而 $I_a$ 的总和上盖也可先按一胞稿 (4) 和 $f'$ 有界得出。具体地 $I_a=U_b-U_a+\sum_{C\in\mathcal B_a} f'(z_C)(c u_C^3\Delta x-\Delta y)$。其中 $0\le U_j\le C|g|$，$\sum_{a,C}\Delta x\le|g|/t$ 望远镜成立。于是 $\sum_a I_a\le C_t |g|$，这一上盖只为保证级数有限，不进入 (1) 的常数。

最后对层号平均。$\sum_{a\le l}\lambda_{a,l}$ 的期望由
$$
        \sum_{a=J}^l 2^{-(l-a)/2}/m_a
                + C\sum_{b>J}2^{-\gamma|l-b|}/m(b)
$$
上盖，$m(b)$ 为 $b$ 所在段的长度，因入选概率为其倒数。该式随 $l\to\infty$ 一致于 $J\ge J_0$ 趋零，第二和在 $b\ge l/2$ 的段长一致趋于无穷，其余是几何小量。取一致的非增上包络。由 $U_b\to |g|/\sqrt{1-ct^2}$，望远镜后在每个 $J$ 层胞单独求正差，得 (1)。在 (3) 只吸收 $I_a/4$ 时，还可在每枚 $J$ 层胞的未取正部差额左侧保留 $\tfrac14 E\sum_a I_a$。
