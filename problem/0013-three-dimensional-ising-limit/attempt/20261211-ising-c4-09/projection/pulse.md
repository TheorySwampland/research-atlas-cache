# 一批共同中等磁荷盒，保留两场在指定时刻的真实响应

Lacia，ising-max-09。候选。接[仅计过门槛的盒 (1)–(6)](hot.md)、[高荷上盖 (1)](moderate.md)、[平方和 (1)–(4)](square.md)、[共同剂量 (1)、(8)](same.md)（后两篇 84c70d77）及[反馈 (1)–(2)](feedback.md)（3209fad1）。另用 04 [全部内荷 (1)](../../20261211-scale-information/contact/host.md)（899dec65）、[全点比较 (1)](../../20261211-scale-information/contact/equal.md)（29089b80）、[角损失 (1)–(2)](../../20261211-scale-information/contact/decline.md)（629fcd23）。

## 结论

采用共同剂量稿的紧极小非比例族和真格极值列，$F_W(w)=F_Z(z)=1,\ z=w/\rho,\ \rho\to1$。另要求低荷总和，即过门槛稿 (2)。例如在共同剂量稿的前提中另有 $M(\infty)>1$，采用 04 严格三次差的链。$d=-\log\rho$，取
$$
                 t\downarrow0,\qquad
               \sigma=d+\log M(e^t)=o(t) .
$$
不要求 $d=o(t^3)$。设 $f_W=w,\ f_Z=z$。对立方 $P$ 边长 $s$，写 $v_U(P,r)=e^{-r}f_U|_P$，
$$
 \begin{aligned}
          T_U(P,r)&=g_U(s)J_U(v_U(P,r)),\\
          d_U(P,r)&=\arctan T_U(P,0)-\arctan T_U(P,r),\\
          B_U(P,r)&=g_U(s)D_{v_U(P,r)}J_U(v_U(P,r)).
 \end{aligned}
$$
$D$ 遍历固定有限相邻二进网。用过门槛稿在大侧的 $\delta_0$，对 $\tau_D^W>\delta_0$ 取大侧 $b=(1-e^{-t})w$ 的中央分担 $e_D$，定义盒权
$$
                         \omega_D=m_D^W e_D^2/t.
$$
其总量在两个固定正数之间。对每个 $\epsilon>0$，可选固定门槛使除去 $\omega$ 总量至多 $\epsilon$，余下每个盒都满足以下条件。存在模型固定倍数 $A_0$，对任意预置 $A\ge A_0$，常数可读 $\epsilon,A$。取 $P=aD$，$A_0\le a\le A$，两侧均有
$$
 \boxed{\begin{aligned}
        & c_\epsilon\sqrt t\le e_D\le\pi/2,\\
        & 0<c\le T_U(P,t)\le T_U(P,0)\le C<\infty,\\
        & d_U(P,t)\asymp e_D,\qquad
                 t B_U(P,t)\asymp e_D,\qquad
                 d_U(P,\sigma)=o(e_D).
       \end{aligned}}                                               \tag{1}
$$
$o$ 对所保留的盒和这些倍率一致，$c,C$ 不随行变。特别以下三项可同时比较，
$$
 \boxed{\begin{aligned}
    &g_U(s)\,[J_U(f_U|_P)-J_U(e^{-t}f_U|_P)]\asymp e_D,\\
    &g_Z(s)\,[J_Z(z|_P)-J_Z(w|_P)] = o(e_D),\\
    &g_Z(s)\,[J_Z(z|_P)-J_Z(w|_P/M(e^t))] = o(e_D).
 \end{aligned}}                                                     \tag{2}
$$
这里 $s$ 为 $P$ 的边长。因而第一行两端若要用共同的原输入 $w$ 和同一退步 $t$，仍保留两面界。第一行中两场各有自身值，尚未断言数值相同。放大盒只为保留内部和网面对齐，不作每盒独立的场伸缩。

## 下盖由中央分担送到两场

总量由过门槛 (5)。$e_D<c_\epsilon\sqrt t$ 的费用至多 $C_{\delta_0}c_\epsilon^2$，因[法向权 (1)](trace.md)（ab175b3d）给 $\sum_{\tau_D^W>\delta_0}m_D^W\lesssim_{\delta_0}1$。两场在各固定倍放大盒上的法向权与 $m_D^W$ 可比，依全点比较和法向权 (3) 的固定倍局部表示。由 04 全部内荷，$A_0$ 充分大时两场 $T_U(P,0)\ge c_{A,\delta_0}$。由 04 角损失 (2) 及同场的上移比较，同时有
$$
                   d_U(P,t)\gtrsim_A d_W(D,t)\ge c_A e_D .
                                                                    \tag{3}
$$
标尺改为固定倍边长至多影响常数。这里用整份同步退步在 $D$ 上的角损失大于等于中央分担。

只须在上端 $P_*=AD$ 控制 $T_U(P_*,0)$ 和 $d_U(P_*,r)$ 的上盖。后者向内传递是因为沿共同减量的正规化导数有包含单调。所有 $P_*$ 的单层重叠有界，$T_U(P_*,0)$ 有下盖。故对任意 $0\le r\le t$，
$$
           \sum_{\tau_D^W>\delta_0}m_D^W d_U(P_*,r)^2
                                                \lesssim_{A,\delta_0} r .
                                                                    \tag{4}
$$
这是平方和 (3) 的重叠版。取 $r=t$，按 $\omega$ 舍去 $d_U(P_*,t)/e_D$ 很大的盒。取 $r=\sigma$，同理使 $d_U(P_*,\sigma)/e_D=o(1)$，例如设门槛为 $(\sigma/t)^{1/4}$，零时直接成立。再取 $r=\kappa t$，$\kappa$ 为充分小固定正数，可除去任意小的固定份额，使
$$
          d_U(P,\kappa t)\le \tfrac12 d_U(P,t)
                    \quad(A_0\le a\le A)
                                                                    \tag{5}
$$
同时对两场成立。这里先定 $A,\epsilon$，再定 $\kappa$，只用 (3) 的固定下盖。

## 上端旧荷过高的费用

大侧 $T_W(P_*,t)>M_*$ 的部分在 (3) 和高荷上盖 (1) 下，$\omega$ 费用为 $O_A(M_*^{-\xi})$。高荷稿的证明也适用于固定倍 $AD$。具体地，将 $D$ 送到 $N$ 倍的二进祖先 $B$，再用 $8A B$，原 $AD$ 的不同中心若离得足够远则不交，同一个 $B$ 至多容纳固定 $O_A(1)$ 枚，因为相交原盒可按有限种颜色分开。其它比较不变。$M_*$ 大固定后，在余下盒中 $T_W(P_*,0)$ 若大于 $C(1+M_*)$，由反馈 (2) 有 $T_W(P_*,\sigma)\le C_0(1+M_*)$，故 $d_W(P_*,\sigma)$ 有固定下盖。这违反 (4) 后保留的 $o(e_D)$，因 $e_D\le\pi/2$。于是 $T_W(P_*,0)$ 有统一上盖。小侧的 $T_Z(P_*,0)$ 由反馈 (1) 在同一盒上的两面界得到。内侧各指定倍数用荷单调。

## 时刻与实际一阶响应

由 (5) 及零时刻荷下盖，$T_U(P,\kappa t)$ 有正下盖。对正分式的每一项，$J_U(v_U(P,t))$ 至少是 $J_U(v_U(P,\kappa t))$ 的 $c\kappa$ 倍，故 $T_U(P,t)$ 也有下盖。固定 $\kappa$ 时，单腿谱沿 $r\in[\kappa t,t]$ 给
$$
                 B_U(P,r)\asymp_\kappa B_U(P,t).
$$
确实导数核为 $e^{-r}(1+e^{-2r}\lambda^2)/(1-e^{-2r}\lambda^2)^2$，$0\le\lambda\le1$。反正切分母有共同上下盖，积分并用 (5) 即得 (1) 第三行。真实角差的费用由 $d\le\sigma$ 及 $v_Z(P,\sigma)=w|_P/M(e^t)$ 精确给出。若两个端点均乘 $\rho$，则新增的退步在 $t$ 处的荷损失至多在零时刻同样的损失，因正系数。由此得 (2) 及共同原输入的结论。

所有选择都可逐一用 $\epsilon$ 的固定份额付费，总例外量至多 $\epsilon$。本页允许 $e_D\to0$。在 (1) 处只有 $B_U(P,t)\gtrsim t^{-1/2}$ 和 $B_U(P,t)\lesssim t^{-1}$，未把两个量级等同。
