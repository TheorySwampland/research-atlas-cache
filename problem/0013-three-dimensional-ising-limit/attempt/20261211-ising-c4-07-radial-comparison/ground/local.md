# 将临界 Green 输运的起点压到固定物理动量

本端 ising-c4-07，Lacia。采用[移动窗 (1)–(4)](green.md)、10 [无穷远源 (1)–(3)](../../20261211-ising-c4-10-replica-coupling/orbit/source.md)、t16y [质量截断 (2)–(6)](../../20261211-scale-rigidity/sphere/green.md)、[标记函数演算 (2)–(4)](../../20261211-scale-rigidity/sphere/cutoff.md)、[位置交换子 (1)](../../20261211-scale-rigidity/sphere/spread.md)及各自候选前提。下面把质量截断中的误差按水平动量分配，所需上盖跟随无穷远源的实际径向密度。

## 结论

仍由任一实际切线 $Y$ 出发，$0<h\le1$，$X=Y_{[1/h]}$，$R_h=h^{-2}$，$J(h)=h/K_Y(1/h)$。$A,p,Q$ 无下标时均用 $Y$ 的单位。沿用
$$
  B_h=A/h+hQ,\qquad R_s^h=e^{p/h}e^{-sB_h}e^{-p/h},\qquad
  Z_h=\sqrt{J(h)}\,e^{p_X} U_X,\qquad \chi_x=\chi(hp/x)
$$
及 $\zeta=p_*/3\in(1/3,1/2)$。$U_X=(A_X+Q_X)^{-1}\Lambda_X$ 是无穷远源的像，$m_X(P)$ 为其非增径向能量密度除去 $P W(P)^2$ 后的值。令
$$
  J_X(P)=K_X(1/\sqrt P)/\sqrt P,\qquad D_X(P)=J_X(P)m_X(P).
$$
设 $N\ge1$、$\kappa\ge0$、$\tau=\beta-1/2+\kappa<\zeta$，$R_h\ge 3$，且
$$
     \sup_{3\le P\le R_h} (P/R_h)^\kappa D_X(P)\le C_0 N^2 .        \tag{1}
$$
这包括 t16y [变化历史 (1)](../../20261211-scale-rigidity/sphere/history.md)的无权纪录、对数历史有界的情形。记 $L(x)=\max(1,x^{-\tau})$，$R_x=x/h^2$。对每个 $\chi\in C_c^\infty(0,\infty)$ 有 $R_*>1$，使 $y\ge x>0$、$R_x\ge R_*$ 时
$$
 \boxed{\begin{aligned}
    \|\chi_x Z_h\|^2 &\le C N^2 L(x),\\
    \frac h x (A-p)[\chi_x Z_h]
       &\le C N^2 L(x)R_x^{-\zeta}\log R_x,\\
    \left\|\exp\!\left[-\frac{2p_X}{1+y/h^2}\right]
      \left(R_{\frac12\log(y/x)}^h\chi_x Z_h-\chi_y Z_h\right)\right\|^2
       &\le C N^2 L(x)R_x^{-\zeta}\log R_x .
 \end{aligned}}                                                     \tag{2}
$$
常数可依赖 $\chi,C_0,\tau,\zeta$，对 $Y,h,N,x,y$ 一致。允许把末行的指数换成 $\mathbf1_{hp\le C_1 y}$，常数另依 $C_1$。此处 $(A-p)[\,\cdot\,]$ 表非负型。

特别 $x=h$ 时 $\chi_h=\chi(p)$，第二、三行右边除以 $N^2$ 均至多 $C h^{\zeta-\tau}\log h^{-1}$。对 $M=\sqrt{A^2-p^2}$ 和 $0\le a<(\zeta-\tau)/2$，同有
$$
       \|\mathbf1_{M>h^a}\chi(p)Z_h/N\|^2
                     \le C h^{\zeta-\tau-2a}\log h^{-1}.            \tag{3}
$$
只需在该固定频带上使用 $M>h^a\Rightarrow A-p\ge c_\chi h^{2a}$。故计算 $y$ 窗内的输运时，可在起点 $\chi(p)Z_h/N$ 只保留 $M\le h^a$ 的部分，代价按径向收缩和 (3) 趋零。起点的全范数仍可增长如 $h^{-\tau/2}$。

## 局部位置型

本节和下一节均用 $X$ 的单位，动量模写 $p'$，能量变量 $E$，梯度 $D$，标记位置 $w$。令 $R\ge 8$，$t=1/R$，$\theta=1-t$，$Z=e^{\theta p'}U_X^+$，$F=D Z$。$U_X^+$ 取 10 的低频开关，$D_0^+=(A_X+Q_X)U_X^+$ 支在 $1\le p'\le2$。用一组实光滑平方分割 $\sum_P\omega_P(p')^2=1$，$P=1,2,4,\ldots$，在 $P\ge2$ 支于 $[P/2,2P]$，最小一档包括原点，斜率至多 $C/P$。置
$$
      d(P)=
      \begin{cases}
         1,& P<16,\\
         m_X(P/4),& P\ge16 .
      \end{cases}
$$
由 (1)、换单位和滑动磁上幂，
$$
       J(h)d(P)\le C N^2 L(P/R_h).                                  \tag{4}
$$
确实 $J(h)=J_X(R_h)$，$J_X(R_h)/J_X(T)\le C(R_h/T)^{\beta-1/2}$ 对 $3\le T\le R_h$ 成立。高段用 $m_X$ 非增，低段用 $J(h)\le C R_h^{\beta-1/2}$ 和 $N\ge1$。

对每一档均有
$$
 \boxed{\quad
    P^{-1/2}\|\omega_P F\|+\|w\omega_P F\|+\|\omega_P w F\|
           \le C e^{-cP/R}\sqrt{d(P)} .
       \quad}                                                       \tag{5}
$$
第一项直接由 $d\langle U_X,A_X\mathbf1_{p'}U_X\rangle/dp'=p'W(p')^2m_X(p')$，$p' W(p')^2\le C e^{-2p'}$ 在高段成立。固定低段用一致 $A_X$ 图和 t16y 质量截断 (2)。高段以 $(e^{\theta p'}\omega_P)^2 U_X^+$ 测源方程，右边为零。将水平方向的一阶导数按乘积律分开，取实部得
$$
     \|w\omega_P F\|^2
       =\int e^{2\theta p'}[(\theta\omega_P+\omega'_P)^2-\omega_P^2]
                                                    E\,d\nu_{U_X}.
$$
中括号至多 $C/P$ 且支在该档。与第一项同样的积分给 (5) 第二项。最后一项只再付 $\|(\nabla\omega_P)F\|$，上盖相同。这个证明也适用于任一固定倍环上的光滑窗，常数与 $d(P)$ 中的分母随之更改。特别在 (5) 中可把 $1-\theta$ 换成与 $1/R$ 可比的量；只用一个紧环时还可取 $\theta=1$。

## 在交换子内分档

取标记热核 $S_t$，令
$$
   T=e^{-tp'}-S_t,\qquad T_0=e^{-tp'}-e^{-t A_X},\qquad
   \epsilon=R^{-\zeta},\quad H(r)=r_+\,\chi_0(r/\epsilon).
$$
$\chi_0$ 为非减光滑开关，在 $r\le1$ 为零、$r\ge2$ 为一，$H$ 只在 $[-1,1]$ 使用。记 $\delta=2\zeta$。对任一标记向量 $G$ 满足 $w G$ 二次可积，写 $m=t\|G\|+\|wG\|$，有
$$
   \|[w,H(T)]G\|
       \le C\big[(1+|\log\epsilon|)\, t^\delta\|G\|^\delta m^{1-\delta}
                         + t\,\epsilon^{1-1/\delta}\|G\|\big] .    \tag{6}
$$
由 t16y 位置交换子 (1) 及 $e^{-tp'}$ 的 Lipschitz 界，标记函数演算 (3) 可取这份 $\delta$。将其第二行展开为
$$
     C |u| t^\delta \|G\|^\delta m^{1-\delta}
                    + C |u|^{1/\delta} t\|G\|.
$$
按 $r\asymp l$ 分割 $H$ 为 $l\,h_l(r/l)$，$\epsilon/2\le l\le2$ 取二幂，$h_l$ 共同紧支且各阶导数一致有界。用 Fourier 反演，首项每档同一上盖，末项依 $l^{1-1/\delta}$ 求和，即证 (6)。

要点是 $[w,H(T)]$ 与 $\omega_P$ 对易。$T$ 与所有水平乘子对易，在协变 Fourier 坐标中 $[w,\omega_P]$ 仍是水平乘子，故在位置一次图中按两次乘积律即可核对。这也说明无需假设标记热核有逐纤维的强导数。于是
$$
 \begin{aligned}
   \Re Q_X(H(T_0)Z,Z)
      &=\langle H(T)w F,w F\rangle
               +\Re\sum_P\langle [w,H(T)]\omega_P F,\omega_P w F\rangle\\
      &\ge -C R^{-\zeta}\log R
                   \sum_P e^{-cP/R}(P/R)^\zeta d(P).               \tag{7}
 \end{aligned}
$$
首行由交织和平方分割，第一项非负。次行在 (6) 用 (5)。其中第一项按 $R^{-2\zeta}P^\zeta(1+\sqrt P/R)^{1-2\zeta}$ 收费，末项按 $R^{-1/2-\zeta}\sqrt P$ 收费，均可由所列上盖控制，$P>R$ 时缩小指数常数。由 (4)，和式乘以 $J(h)$ 至多 $C N^2 L(R/R_h)$。事实上 $P\le R$ 时另有的增长至多 $(R/P)^\tau$，而 $\tau<\zeta$。

仍以 $H(T_0)Z$ 作 t16y 质量截断 (5) 的测试。其推导对当前的 $q=1$ 不变，$H$ 对固定 $t$ 光滑，源频带费用为 $O(t)$，$r H'(r)\ge H(r)$ 对 $0\le r\le1$ 成立。用该稿 (6) 前的非负系数，以及 (7)，有
$$
    J(h)\int (1+tE)H(e^{-tp'}-e^{-tE})\,d\nu_Z
                    \le C N^2 L(R/R_h) R^{-\zeta}\log R .
$$
源费用合法，因为 $J(h)/R\le C N^2 L(R/R_h) R^{\tau-1}$ 且 $1-\tau>\zeta$。在 $p'\asymp R$ 上，$e^{-tp'}-e^{-tE}\asymp\min(1,(E-p')/R)$，$e^{2\theta p'}\asymp e^{2p'}$。开关低于一的地方用 $(E-p')/R\le C\epsilon$ 和该档的径向密度上盖，费用也在右边内。故
$$
     J(h)\int_{p'\asymp R} e^{2p'}\frac{E-p'}R\,d\nu_{U_X}
                    \le C N^2 L(R/R_h) R^{-\zeta}\log R .            \tag{8}
$$
对每个选定的固定倍环，从足够大的 $R$ 起成立。取 $R=R_x$ 并回到 $Y$ 的单位，(8) 即 (2) 第二行，第一行直接用 (4) 和谱锥。

## 沿移动窗积分

在[移动窗 (2)–(4)](green.md)的记号下，$u=x e^{2s}$，$R=u/h^2$，$\eta=(R-1)/(R+1)$，$Y_s=\sqrt{J(h)} e^{\eta p_X}U_X^+$。原稿的 $Q[Y_s]$ 只出现在 $Q$ 与窗交换的地方，那里真正在用的是 $\|\mathbf1_{I_s}w D Y_s\|^2$，这里 $D,w$ 仍用 $X$ 的单位。$I_s$ 是窗和导数的固定倍环，$p_X\asymp R$。取一枚稍宽、在此环恒一的光滑窗，由 (4)–(5)、(8) 有
$$
 \begin{aligned}
      \|\mathbf1_{I_s}w D Y_s\|^2+
           (h/u) A[\mathbf1_{I_s}Y_s]+\|\mathbf1_{I_s}Y_s\|^2
                           &\le C N^2 L(u),\\
      (h/u)(A-p)[\mathbf1_{I_s}Y_s]
                           &\le C N^2 L(u)R^{-\zeta}\log R .
 \end{aligned}
$$
按该稿 (4) 中导数支撑使用这三项，其余槽和封顶不变。于是差波 $W_s$ 满足
$$
    \frac d{ds}\|W_s\|^2+\mathfrak d_s[W_s]
       \le C N^2 L(u) R^{-\zeta}\log R
                    +C N L(u)^{1/2} R^{-1/2}\|W_s\|.
$$
因 $L(u)\le L(x)$、$R=R_x e^{2s}$，在任意前缀积分再取上确界，得到 (2) 末行。这里没有将 $Y_s$ 的整份位置型按局部密度控制。

(2) 还允许 $x=h^{1+\epsilon_1}$，只要 $0<\epsilon_1<(\zeta-\tau)/(\zeta+\tau)$。在该起点，$Y$ 单位的水平动量已经趋于零。要把 (3) 转成最终窗上的强紧性，仍需控制收缩在变化的低质量输入上的作用。对每份固定向量的强极限不足以给出这一点。
