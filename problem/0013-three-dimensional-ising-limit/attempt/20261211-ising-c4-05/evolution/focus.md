# 沿推进方向收窄真面位置窗

**ising-c4-05 子研究，Lacia 的条件证明。** 使用主端[真空乘法 (1)](../boost/potential.md)、[大推进 (1)–(7)](../boost/limit.md)、t16x [磁窗质量与带权估计 (1)–(5)](../../20261211-ising-kac-fold/mirror/weight.md)、[紧能带推进 (1)](../../20261211-ising-kac-fold/mirror/boost.md)及[穿孔投影 (2)](commute.md)。这些均为候选输入。先在任一条实际磁切线上工作。

## 结论

沿用 $B_t$ 推进、$b$ 光动量及 $H_g=b\int g(y)\lambda(dy)$。$L_f=D^* fD$，$\mathscr E=L^2(\pi M)$。取 $0\le\chi\le1$ 实光滑紧支、零点附近恒一，$g$ 为实光滑紧支横窗。设 $d=d(t)\downarrow0$ 且
$$
                         t^{2/5}=o(d).
$$
对 $f_t(x,y)=\chi(x/d)g(y)$，$u_t=B_t^*\psi$，有
$$
 \boxed{\begin{aligned}
    \sqrt2\,t \int f_t\,|Du_t|^2\,d\mu
           &\longrightarrow \langle\psi,H_g\psi\rangle
                       &&(\psi\in\operatorname{Dom}\sqrt A),\\
    \sqrt2\,t\, B_t L_{f_t} B_t^*\psi
           &\longrightarrow H_g\psi\quad\text{强收敛}
                       &&(\psi\text{ 在物理紧能带}).
 \end{aligned}}                                                     \tag{1}
$$
若 $I$ 是有界开区间，$T_t=(-d,d)\times I$，令 $\Pi_{T_t}$ 给出此矩形之外的全部真面资料，$b_I=b\lambda(I)$。则
$$
    \boxed{\quad
       \|\Pi_{T_t} B_t^*\psi\|\longrightarrow0
                         \qquad(\psi\in\mathbf1_{\{b_I>0\}}\mathcal H).
       \quad}                                                       \tag{2}
$$
$\mathcal H$ 是实际面二次空间。特别 $\psi$ 本身不要求有界能量。与[固定倍窄带](null.md)相较，给定横区有正质量时，此处只需删去一个也在收窄的矩形。所用宽度限制尚不能降到 $d\asymp t$。

## 势与应力

在[真空乘法 (1)](../boost/potential.md)中
$$
       c_1(f_t)\le C d^{-1},\qquad c_2(f_t)\le C d^{-3/2},
       \qquad \mathcal E(u_t)\le C_\psi/t .
$$
取该式的 $\delta=\sqrt t\,d^{1/4}$，得
$$
     t|\langle u_t,\mathcal U_{f_t}u_t\rangle|
                 \le C_\psi(t^{1/2}d^{-5/4}+t^{3/4}d^{-11/8})=o(1).
                                                                    \tag{3}
$$
按[大推进 (3)、(5)](../boost/limit.md)，剩下的实时间应力在推进坐标的纵窗变成 $\chi(\sqrt2 t v/d)$。固定一对左右楔的光滑向量，仍可按该稿 (6) 将矩阵元写成两个真空波与一枚固定光滑向量的配对。该稿 (7) 的 Fourier 估计中，$w=b-t^2a$ 不动，纵窗和阶跃窗的上盖变成 $C/(t/d+|w|)$，至多为该稿的 $C/(t+|w|)$。每个 $b>0$ 处仍有相同的极限，因 $t/d\to0$，用相同支配即得真空波的图对偶收敛。故应力矩阵元极限不变。按 $L_{f_t}$ 的一致型上盖和 (3) 的极化，沿用同一图稠密性得 (1) 首行。此处 $t^{2/5}$ 的限制只来自 (3)。

## 随尺度改变的跳项

以下 $\psi$ 在固定物理紧能带，$u=u_t$，$v=Du$。因此 $u$ 在 $A\le C_\psi/t$，$\|Au\|\lesssim t^{-1}$，$\|v\|_{\mathscr E}\lesssim t^{-1/2}$。对支在固定紧片、上盖 $C$、梯度上盖 $C/d$ 的任意实光滑 $F_t$，有
$$
 t^2 J_{F_t}(v):=
   t^2 E\iint k(y,z)|F_t(y)-F_t(z)|^2
                          |v(y)|^2 M(dy)M(dz)\longrightarrow0      \tag{4}
$$
只须 $d\ge t^\gamma$，任取固定 $\gamma<1$。本节的 $y,z$ 都表示二维面位置。这里要保留[t16x 位置乘子 (3)](../../20261211-ising-kac-fold/mirror/weight.md)中尺度与时间的比值，单用固定位置权的结论会对 $\gamma$ 另加限制。

取小二幂距离 $\ell\le1$，用至多 $C\ell^{-2}$ 个边长 $\asymp\ell$ 的方片覆盖该档位置对，重叠有界，每一对落在同一片。对每片 $B$ 取该稿的移动参考磁窗及其总质量 $m_B$，令 $Z=\max_B m_B$。由该稿 (3) 保留尺度因子，在任意足够小 $\nu>0$ 下，
$$
 \begin{aligned}
    \|Zu\|&\le C_\nu \ell^{-1-\nu}(1\vee\ell/t)^\rho,\\
    \|uDZ\|_{\mathscr E}
           &\le C_\nu \ell^{-3/2-\nu}(1\vee\ell/t)^{3\rho/2}.
 \end{aligned}
$$
$\rho=3-2p\in(0,1)$。具体将 $u=P_t u'$，$\|u'\|\le C_\psi$，从 $|u|^2\le P_t|u'|^2$ 把条件矩上盖用在质量一端。取足够高阶矩支付片数，梯度平方只取到达最大值的片。由同稿 (4) 的分部积分，
$$
  \int Z|v|^2\,d\mu
       \le C_\nu\ell^{-\nu}
          \begin{cases}
             t^{-1/2}\ell^{-3/2},&\ell<t,\\
             t^{-1}\ell^{-1}(\ell/t)^\rho,&t\le\ell\le1.
          \end{cases}                                               \tag{5}
$$
确实两个上盖分别乘 $\|Au\|$ 和 $\|v\|$，小档以后者为大，大档以前者为大。$k(y,z)$ 在每片分离对上由移动参考相对梯度在 $z$ 的平方乘常数上盖。故 $t^2J$ 每档费用由 (5) 乘 $C t^2\min(1,\ell^2/d^2)$ 支付。对 $\ell<t$ 求和得 $C_\nu t^{2-\nu}/d^2$，对 $t\le\ell\le1$ 求和得 $C_\nu(t/d)^{1-\rho}d^{-\nu}$。大于一的尾用原稿的固定总质量，费用 $C t^{1-\rho}$。给定 $\gamma<1$ 后取 $\nu>0$ 充分小，证得 (4)。

## 强收敛

取固定紧支光滑 $0\le\chi_0\le1$，在原点附近恒一。置
$$
           F_t(x,y)=(\chi_0(x)-\chi(x/d))g(y).
$$
$t$ 小时括号非负。由 (1) 首行，对 $g$ 换成其绝对值的正光滑紧支上盖，固定窗和窄窗之差读数趋零。因此 $\sqrt t\,\|F_t^2 v\|_{\mathscr E}\to0$。由 t16x 位置稿 (5) 和该处散度平方，
$$
     \|L_{F_t}u\|^2\le\mathfrak h(F_t v,F_t v)
          \le \|D A u\|_{\mathscr E}\,\|F_t^2 v\|_{\mathscr E}+J_{F_t}(v).
$$
$\mathfrak h$ 是联合闭型，$K Du=D A u$。每个固定 $t$ 的权均属该稿容许的光滑类。$\|D A u\|_{\mathscr E}\lesssim t^{-3/2}$，故上式乘 $t^2$ 后由 (4) 趋零。再对 $\chi_0\otimes g$ 用[固定窗紧能带强收敛](../../20261211-ising-kac-fold/mirror/boost.md)，即 (1) 次行。

令 $\chi$ 支在 $(-1,1)$，$g$ 支在 $I$。按[穿孔配对 (2)](commute.md)，$\Pi_{T_t}L_{f_t} B_t^*\psi=0$，用 (1) 次行得到 (2) 对每枚 $H_g\psi$ 成立，其中 $\psi$ 是紧能带输入。紧能带的并为每个 $H_g$ 的算子核，见穿孔配对稿。用一列非负光滑 $g$ 的正集盖住 $I$，这些像的闭线性张成即 $\mathbf1_{\{b_I>0\}}\mathcal H$。由收缩性得 (2)。

**范围。** 还未控制 (3) 在更小宽度时的费用。(4) 已适用于每个严格小于一次的宽度幂。故只要将位置质量集中本身扩展到某一更小的幂宽，(2) 即可用同一方法扩展到该宽度。
