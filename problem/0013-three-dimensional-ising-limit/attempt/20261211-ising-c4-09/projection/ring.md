# 单层不必处处小，只需读出同层分开的两片

Lacia，ising-max-09。候选。接 04 [全小损失 (1)–(6)](../../20261211-scale-information/contact/scatter.md)（1b5d362a）、[三阶余项 (1)–(6)](../../20261211-scale-information/contact/defect.md)和[同一算子 (1)–(4)](../../20261211-scale-information/contact/resolvent.md)（303270a3）。本端输入是[中央分担 (1)–(5)](hot.md)、[共同盒 (1)–(5)](pulse.md)（978c0d7b）、[共同位置 (4)–(5)](site.md)（197c8cd5）、[有源方向 (1)–(4)](active.md)（33b250bf）和[切空间二阶型 (4)](profile.md)（76ae8bb2）。

## 一条足够用的单场条件

先沿用 04 三阶余项稿的 $v,a,\mu,m$，尤其 $d\mu=h_x(v)\,da(x)$、$m=|\mu|$。保持该稿首段引用的[坏点对 (1)](../../20261211-scale-information/contact/blind.md)两项前提。写
$$
 \ell_s(x)=g_s\sup_{Q_s(x)}h_i(v)^{-1},\quad
 u_s(x)=\ell_s(x)\mu(Q_s(x)),\quad
 u_s^\circ(x)=\ell_s(x)\mu(Q_s(x)\setminus Q_{s/8}(x)).
$$
则该稿 (1) 可以换成
$$
  \boxed{\qquad
       \int\sum_{s\in2^\mathbb Z} u_s(x)u_s^\circ(x)\,d\mu(x)=o(m).
        \qquad}                                                    \tag{1}
$$
所有三阶余项及同一算子结论仍成立。特别适用于每行的可测有号位置权，不必固定标签数。

确实只需改变三阶余项 (6) 末项积分的最后一步。最近两点取 $x,y$，最长边在 $(s/2,s]$。那么 $y,z\in Q_s(x)$，且 $|x-z|_\infty\ge s/4$，因为最长边若为 $yz$ 则 $xy\le xz$。故该项积分只付 (1)。在沿用该稿 (4) 移动底表时，$h_i,\mu,\ell_s$ 在移动前后各自可比，(1) 仍有效。其它步骤未用更强的平方和小量。

## 真极值格上计哪一种分开

沿 04 全小损失稿前提，去掉其 (1) 的整分布假设。固定有限相邻网，足以把任一立方装在同倍数某胞的中央半盒中。对每一胞 $E$，边长 $S_E$，用大侧的 $e_E$ 记中央半盒从零至对数剂量 $t$ 的反正切损失分担，$m_E=\inf_E D_\cdot F_W(w)/g_W(S_E)$，$\tau_E=\min(1,g_W(S_E)J_W(w|_E))$。以退步**终点**在中央定义
$$
  d\theta_E(x)=\mathbf1_{E/2}(x)\,
   \frac{t\exp(-t)g_W(S_E) h_x^W(\exp(-t)w|_E)}
         {1+[g_W(S_E)J_W(\exp(-t)w|_E)]^2}\,dw(x).
$$
则 $|\theta_E|\lesssim e_E$，由沿删量方向正规化导数准单减。定义
$$
       L_E(\eta)=\iint_{|x-y|_\infty\ge\eta S_E}
                                         d\theta_E(x)d\theta_E(y).
$$
若对每个固定 $\eta>0$ 都有
$$
  \boxed{\qquad
              \sum_E\frac{m_E}{t}\,e_E\,L_E(\eta)\to0 ,
       \qquad}                                                      \tag{2}
$$
则在共同盒的选择中，两场有源方向同时满足 (1)。这里和式包括全部网、层和位置；无需先只保留大 $e_E$。低荷部分由 $e_E\lesssim\tau_E$、$L_E\lesssim e_E^2$ 和中央分担 (4) 给任意小上盖。对 $\tau_E\ge\delta$、$e_E<\epsilon$ 的部分，取 $\epsilon/\delta$ 乘中央分担 (1)。特别 04 全小损失稿 (1) 蕴含 (2)。

## 证明加权和

选共同盒 $D$ 及有源方向。在本段用原空间尺度，$S_D$ 为边长。用 $v_U=f_U|_{P_D}$ 表好面内表，$a_U=t f_U|_{B_D}$，$d\mu_U=h_i^U(v_U)da_U(i)$。$B_D$ 由中央良点补成整格，包含于 $D$。用 04 全小损失 (4)–(5)，其证明在得到这两式以前不需该稿 (1)。写 $A_s(x,t)$ 为大侧累积量。给定任意所需的大固定 $C_1$，有
$$
  \begin{aligned}
            A_{C_1 S_D}(x,t)&\le M &&(x\in B_D),\\
       \frac{\omega_D}{e_D}\,g_W(S_D)d\mu_U(x)
                    &\lesssim e_D\mathbf1_{B_D}(x)d\pi_W(x).
  \end{aligned}                                                     \tag{3}
$$
$M$ 读固定选择，$\pi_W$ 为全表法向概率，$\omega_D=m_D e_D^2/t$。且
$$
                 \sum_{D:x\in B_D} e_D\lesssim_M 1 .
$$
这是每档只用有限个盒，$e_D\lesssim\tau_{C S_D}(x)d_{C S_D}(x,t)$，其中 $d_s$ 为整球反正切损失，$C$ 固定。故只需积至 (3) 所许的累计量。

对 $x\in B_D$，(1) 只计 $s\le 8 S_D$，再远厚环不碰 $B_D$。每个这样的 $s$ 取同倍数 $E$ 使 $Q_{2s}(x)\subset E/2$。取 $C_1$ 足够大。则
$$
 \begin{aligned}
         u_s(x;v_U,a_U)&\lesssim \theta_E(E/2)\lesssim e_E,\\
         u_s^\circ(x;v_U,a_U)&\lesssim
                \theta_E\{y:|x-y|_\infty\ge\eta S_E\},\\
        \mathbf1_{B_D\cap E/2}\,d\pi_W&\lesssim
                                      (m_E/t)\,d\theta_E
                   \quad\text{在所取尺度上}.
 \end{aligned}                                                     \tag{4}
$$
这里 $\eta>0$ 只读固定的覆盖倍数。首两行按 04 [局部增量 (1)](../../20261211-scale-information/contact/load.md)（f2c24132）把 $u_s$ 写成 $g_U(s)L_s(i;v_U)$ 对方向积分，第二行保留厚环。局部权的包含比较、04 [全点权 (1)](../../20261211-scale-information/contact/equal.md)（29089b80）将它在各点上盖为大侧全表的同档权。对 $i\in B_D$，按 (3)、[局部对数差 (1)](terminal.md)（729e0733）可换至共同退步终点权，$i\in E/2$ 时再按内点夹层比较为 $E$ 的正规化导数。$\rho\to1$ 只损失固定倍。末行按[法向权 (3)](trace.md)（ab175b3d）把 $\alpha^W$ 写成 $m_Eg_W(S_E)$ 乘该档局部权，同样用累计量换至终点即可。这里用的是点态测度比较，未把只对整球的角损失比较局限到环中。

将 (1) 的积分乘 $(\omega_D/e_D)g_W(S_D)$ 以后对 $D$ 加总，先用 (3) 及 (4) 首两行，再对固定 $x,s$ 把 $D$ 的权加总。余下只在满足相应 (3) 的点上积分。用 (4) 末行，每一枚 $E$ 的档数有界，得
$$
 \boxed{\qquad
  \sum_D\frac{\omega_D g_W(S_D)}{e_D}
            \int\sum_s u_s u_s^\circ\,d\mu_U
                \lesssim\sum_E\frac{m_E}t\,e_E L_E(\eta).
          \qquad}                                                  \tag{5}
$$
由 $g_W(S_D)|\mu_U|\asymp e_D$，在 (2) 下用 Markov 即证 (1)。

## 大损失也可在同一个收缩块中读

若 (2) 成立而仍在 $e_D\ge c_0>0$ 的一批盒上有不消失的 $\omega$ 权，则在按 $\omega$ 去小例外以后，可在共同盒选择中要求
$$
             |\theta_D|\gtrsim1,\qquad
                  L_D(\eta)\longrightarrow0\quad(\eta>0)
                                                                    \tag{6}
$$
且可将有源方向支撑限在半宽 $o(S_D)$ 的同一小球。确实共同位置和有源方向在补整格以前选取 $G'\subset D/2$，两侧终点方向权在 $G'$ 上都有固定正下盖。$G'$ 在 (3) 的累计良区。此处按原盒和扩大好面两次用内点权，两份测度按各自单位均与 $\theta_D$ 逐点可比。于是 $|\theta_D|\gtrsim1$。在此分支 (2) 与 Markov 给 (6)，依次用 $\eta=2^{-j}$ 做对角选择即可。平均以 $x$ 为心的盒外 $\theta_D$ 质量，取得半宽 $o(S_D)$ 的一球只损失 $o(1)$ 质量。先在 $G'$ 限制到此球，再补全原格。因格宽为 $o(S_D)$，有源方向稿各项仍成立，包括二阶下盖。04 三阶余项 (1) 所需的小量改用本页厚环版本。

因此在此分支，可同时用 04 同一算子和本端切空间二阶型 (4)。后者只需在共同格法向下均值为零，不用预设两场均值方向上的序。此推论没有声称激活位置的整个微观分布相同。
