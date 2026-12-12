# 一个缩小的时间改动与一枚面源

采用[全阶平均](packing.md)、[物理复时间](complex.md)及其候选输入。这里将[多频同步下界](frequency.md)改为普通期望，允许阶数升到面上可放入的小块数。同时给出**单一实源**的等价判据，无需任何复参数输入即可证明其实轴部分。

## 同一枚微观律

固定任一实际切线 $U$ 和独立同律副本 $U'$，只读它们的面迹。设 $H$ 是固定有限多个实线性面窗的正弦的实线性组合，关于面上两轴互换不变，满足
$$
                      p_U(H)=d_U(H)=0 .                             \tag{1}
$$
沿第一轴作相反伸缩，置
$$
 \begin{aligned}
 D_s(t,y)&=U(e^st,y)-U'(e^{-s}t,y),\\
 c(s)&=\mathcal L_U E_{U'} H(D_s),\\
 A_R(s)&=\int_{\mathbb R^2}g(z/R)H\big(D_s(z+\cdot)\big)\,d^2z .
 \end{aligned}
$$
$g$ 是预定的一枚非负光滑紧支面概率窗。于是 $c(0)=0,\ c'(0)=b_{1,U}(H)=b_U(H)/2$。写 $\sigma(l)=\sqrt{K_U(l)}$。取 $\delta$ 为[物理复时间 (1)](complex.md)中的正幂，固定 $0<\zeta<\min(\delta/4,1/4)$。对正整数 $R$ 置
$$
 \rho_R=R^{-\zeta/2},\qquad
 t_R=\frac1{\rho_R R\,\sigma(\sqrt R)},\qquad
 Q_R(H)=\log E\exp\big(t_R A_R(\rho_R)\big).
$$
$t_R\to0$ 由上滑动幂 $b_*<3/4$。没有对全域读数再作非线性反馈。另取
$$
 M_R(H)=\log\sup_{\substack{0\le v\le1\\ |s|\le \rho_R}}
           \left|E\cos\big(v t_R A_R(s)\big)\right|
$$
其中 $s$ 可取复值，含义是配对的全纯延拓。结论为
$$
 \boxed{\begin{array}{cl}
     c'(0)=0
       &\Longrightarrow\quad 0\le Q_R(H),M_R(H)\le C R^{1-\zeta/2},\\
     c'(0)\ne0
       &\Longrightarrow\quad c_H R\le Q_R(H),M_R(H)\le C_H R .
 \end{array}}                                                      \tag{2}
$$
两式都对所有充分大 $R$ 成立。常数可依赖 $U,H,g$。而且无论哪种情形，都有
$$
                     \log E e^{t_R A_R(0)}\le C R^{1-\zeta/2}.     \tag{3}
$$
因此每条实际切线上有尺度律，等价于在每条切线上对每枚满足 (1) 的 $H$ 有
$$
                 \liminf_{R\to\infty}Q_R(H)/R=0                    \tag{4}
$$
或等价地对 $M_R$ 用同一条件。确实若有尺度律，则 $b_U=\Delta(p_U-d_U)$，两轴交换对称即给 $c'(0)=0$。若没有尺度律，由[终端稿 (1)](terminal.md)可选 $c'(0)=1$ 的 $H$。和主端的[首次退出](../plane/ratio.md#退出段只需一个负向聚点固定)候选链合用，(4) 也等价于 C。这里尚未证明对真实模型总有 (4)。

## 与宏观单位的关系

令 $d_R$ 为 $U(R\,\cdot)$ 的体高斯窗标准差，取 $X=U(R\,\cdot)/d_R$，$Y$ 用 $U'$ 作同样变换，$h=1/R$。于是 $X$ 是实际切线，微观单位 $a_h=1/d_R$，微观律恰好为 $U$。用[物理复时间](complex.md)中的 $V_h,P_h,W_h$，无需再校准 $H$，有
$$
 \begin{aligned}
        A_R(s)&=R^2d_R V_h(s),\qquad
        B_m=\sigma(R/\sqrt m)/d_R,\\
        u_R&=t_R R^2 d_R=\frac{R}{\rho_R B_R},\\
        P_h(s)&=c(s)X_s(g_h)-c(-s)Y_{-s}(g_h).
 \end{aligned}                                                     \tag{5}
$$
$\rho_R$ 只表示缩小后的时间参数半径，磨光 $g_h$ 可用任意固定非负光滑近似恒等核。$c(s)$ 在固定复邻域全纯。实轴部分只需其二阶导数一致有界，由固定光滑窗求导即可。

## 上盖

在 $|s|\le\rho_R$ 及 $m\le R$ 时，
$$
       |c(s)|+|c(-s)|\le C\rho_R,\qquad
       \epsilon_m(h)\le R^{-\delta/2}.
$$
由[物理复时间 (3)](complex.md)以 $n=R$ 得 (2) 的共同上盖。若 $c'(0)=0$，则系数和至多 $C\rho_R^2$。此时[复矩 (1)](complex.md)右端的 $|s|$ 可直接换成 $C\rho_R^2$，因为该因子完全来自 $P_h$ 的系数。取 $n=\lceil \rho_R R\rceil$，用 $B_n\le C B_R$，有
$$
             |u_R|B_n(\rho_R^2+\epsilon_n(h))\le C n .
$$
同样求和即得较小上盖。$s=0$ 时无需导数条件，证明 (3)。下盖零由翻号及 $v=0$ 得到。只证 $Q_R$ 和 (3) 时，全程可把复矩替换为[实矩 (2)](packing.md)及普通 Hölder，几何级数的求和完全相同。

## 单一实源的下盖

设 $c'(0)\ne0$。固定任意小常数 $\kappa\in(0,1]$，在 $s_1=\kappa\rho_R$ 上，对 $m\le 4R$，有
$$
       c_H s_1 B_m\le\|V_h(s_1)\|_{2m}\le C_H s_1 B_m              \tag{6}
$$
于充分大的 $R$ 成立。常数不依赖 $\kappa$，充分大门槛可依赖它。事实上 $P_h(s_1)$ 的一层系数绝对值至少为 $c_H s_1$，另一层独立且中心化，按 Jensen 可在下盖中舍去。该层窗由 $g_h$ 再作有界倍率的变换，具有一致的正平台、密度与支撑上盖。用[面窗高矩 (8)](terminal.md#面窗高矩的实际单位)，再扣去 $C B_m R^{-\delta/2}=o(s_1 B_m)$ 的零荷余项即得 (6)。上盖同理，且对 $|s|\le\theta s_1$ 的实点还有
$$
             \|V_h(s)\|_{2m}\le C_H\theta s_1 B_m                  \tag{7}
$$
只需 $0<\theta<1$ 也预先固定。

取 $\kappa=1$ 与 $m=\lfloor c_0 R\rfloor$，$c_0$ 充分小。下滑动比较给 $B_m/B_R\ge c(m/R)^{b_*/2}$，故
$$
              u_R\|V_h(\rho_R)\|_{2m}
                 \ge c R(m/R)^{b_*/2}\ge 4m .
$$
在实指数的期望中保留 $2m$ 次项。所有奇阶为零，偶阶非负，该项至少 $2^{2m}$。这证明 $Q_R(H)\ge c_H R$。若只需这个实下盖，上面无须将 $H$ 设计成正弦，任何有界奇局部读数且 $c(s)$ 在实零点可微、$c(0)=0,\ c'(0)\ne0$ 都够。

## 同步的有限频率组

为证明 $M_R$ 的下盖，令 $s_1=\kappa\rho_R$，以下先确定 $\kappa$ 再确定 $c_0>0$，取 $m=\lfloor c_0 R\rfloor$。写
$$
            w=\frac1{A s_1 B_m},\qquad
            T(s)=E\sin^{2m}\big(wV_h(s)\big),
$$
$A$ 充分大。由 (6) 在 $m,2m$ 的估计，用平方矩法得
$$
    \Pr\{c_1 s_1 B_m\le |V_h(s_1)|\le A s_1 B_m\}\ge e^{-C_1m}.
$$
具体地，先对 $|V_h(s_1)|^{2m}$ 下取其均值的一半，再由 $4m$ 阶上盖减去 $(C/A)^{4m}$。于是 $T(s_1)\ge e^{-C_2m}$。由 (7)，在 $[-\theta s_1,\theta s_1]$ 上有 $|T|\le(C_3\theta)^{2m}$。上述 $C_2,C_3$ 不依赖 $\kappa,\theta,c_0$。

$\sin^{2m}$ 是用 $0,2,\ldots,2m$ 频率的余弦组成的线性组合，系数绝对值和为一。只要 $2m w\le u_R$，则 $|s|\le \rho_R$ 上有 $|T(s)|\le\exp M_R(H)$。在零点取次数 $m$ 的 Taylor 多项式，以 $[-\theta s_1,\theta s_1]$ 为原区间，用[有限频率稿 (6)](frequency.md#从一段实轴恢复复上盖的下限)同一 Chebyshev 外推，得
$$
       e^{-C_2m}\le (2/\theta)^m(C_3\theta)^{2m}
           +2e^{M_R(H)}
                   \big[(2/\theta)^m(\theta\kappa)^{m+1}
                                      +\kappa^{m+1}\big] .
$$
先选 $\theta$ 充分小，再选 $\kappa<1/2$ 充分小。第一项至多是左侧的一半，第二项则迫使 $M_R(H)\ge c m$。最后选择 $c_0$ 充分小保证
$$
       \frac{2m w}{u_R}=\frac{2m B_R}{A\kappa R B_m}
                             \le C_\kappa (m/R)^{1-b_*/2}\le1 .
$$
此步所看的 $v$ 值只有 $2jw/u_R,\ 0\le j\le m$。证毕。

若只为比较有无相同量级的非零伸缩响应，可将 $\rho_R$ 改为一个充分小的常数，并任取大常数 $L$，用 $m_0=\lfloor(R/L)^2\rfloor$ 替代所有出现为矩阶的 $R$，$u_R=m_0/(\rho_R B_{m_0})$。只要 $L^{-\delta}\ll\theta\kappa\rho_R$，(6)–(7) 与上述下盖证明不变。此时 $m$ 可达 $c R^2$，在这个反向判据上无需把矩阶限制为 $\log R$。没有零导数时，固定 $L$ 的这个版本只说明量级，无法把较弱的二阶时间效应和一阶项自动分开，故 (2) 采用趋零的时间改动。
