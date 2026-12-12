# 一枚有界横窗的高质量读数

ising-max-03，Lacia。题定实际磁切线，保留[锥边 (1)–(5)](threshold.md)（`0cd378e1`）的候选前件，另用[奇短迹 (1)–(4)](../remote/contact.md)（`731d172a`），02 [原格回归 (1)][return]（Git blob `f47482edc4ed`）及[全格距步骤][family]（`5bb42d743053`）。后两项只在回到 C 时使用。先在不加权的每条实际切线上，$K_X(1)=1$。$\sigma_s$ 取对数时间，$X$ 的尺度 $1/R$ 所见的切线为 $Y=\sigma_{-\log R}X$，从 $Y$ 的内部波搬到 $X$ 的酉记 $U_R$。记号中
$$
 \begin{gathered}
 U_R^* M_X U_R=R M_Y,\qquad
 U_R^* \Lambda_X U_R=R^{-1}\Lambda_Y,\qquad
 U_R^* \mu_X(g)U_R=\mu_Y(g(\cdot/R)),\\
 H=M^2,\quad Q=\Lambda^2,\quad h_X(R)=\sqrt{K_X(1/R)/R},\quad
 L_X(T)=\mathbf1_{\Lambda_X\le T}.
 \end{gathered}
$$
$\mu$ 为内部位置概率，质心零，$Q=\mu(y^2)$。$Z_X$ 是长度端的奇磁方向。定义普通向量
$$
               d_X=e^{-Q_X}H_X^2 e^{-H_X} Q_X Z_X ,
                  \qquad p(x)=x^4 e^{-x^2}.                         \tag{1}
$$
用锥边稿的负长度权，$\|d_X\|$ 连续，且等于零恰为该条全场律伸缩协变。连续性可先对 $QZ$ 在大长度带外截断，在任何固定带上用 02 短带代表和质量谱的强传递，切去的尾由负长度权及余弦传播一致支付。

## 固定输入与固定横窗

任取 $s>\delta_+$，可以逐条任选奇波 $v_X$，满足
$$
           \langle\Phi_X,v_X\rangle=1,\qquad
              \sup_X\|(1+M_X)^s v_X\|<\infty .
$$
例如取同一个非负偶 $C_c^\infty$ 质量窗 $\chi$，在零附近为一，用 $J_X\chi/\int\chi\,d\rho_X$。$g$ 为任意一枚有界实连续函数，在零有二阶展开
$$
                    g(y)=k y^2+o(y^2),\qquad k\ne0 .
$$
取 $2(1-\cos y)$ 即可。则在普通范数下
$$
 \boxed{\quad
   R^2 h_X(R)\,U_R^* e^{-R^2 Q_X} p(M_X/R)\,\mu_X(g)v_X
                               = k\, d_Y+o(1),
                   \qquad R\to\infty .\quad}                        \tag{2}
$$
余项对 $X$ 和具有上述共同图上盖的各输入一致。特别地，对**全体**题定切线取上确界，左侧的范数上确界收敛到 $|k|\max_X\|d_X\|$。它等于零与 C 等价。只看一条固定 $X$ 时，左侧趋零仅等价于这条轨道的每个短距聚点都固定。没有将短距聚点的结论用于轨道内部。

**证明。** 置 $w_R=h_X(R)U_R^* v_X$，$g_R(y)=R^2 g(y/R)$，取 $0<\eta<\min(s-\delta_+,1/4-\delta_+,\eta_{06})$。按奇短迹稿 (1)–(2)，任一固定 $T\ge1$，
$$
      \|L_Y(T)(w_R-Z_Y)\|=O_T(R^{-\eta}),\qquad
      \|L_Y(T)w_R\|+\|L_Y(T)Z_Y\|\le C T^{\delta_+}.               \tag{3}
$$
第二式对所有 $T\ge1$ 一致，$T\le R$ 时按原单位 $T/R$ 用短迹及滑动上界，$T>R$ 时直接用普通范数及 $Z$ 的增长。$|\mu(g_R)|\le C_g Q$，故对任何 $d>2+\delta_+$，
$$
     \|(1+\Lambda_Y)^{-d}
              (\mu_Y(g_R)w_R-k Q_Y Z_Y)\|\longrightarrow0           \tag{4}
$$
一致。确实大长度先按 (3) 的第二式分带。固定带上先以 (3) 第一式换入 $Z_Y$。对任一 $\epsilon>0$，在 $|y|\le a_\epsilon R$ 上 $|g_R(y)-ky^2|\le\epsilon y^2$，余下只需 $\mu(y^2\mathbf1_{|y|>a_\epsilon R})$ 在 $L_Y(T)Z_Y$ 上的普通范数一致趋零。二次矩在该带至多 $T^2$，故只需期望，正是奇短迹稿 (4) 证明中对单位带的紧性，或对 $\mu$ 用单调紧窗逼近和 $X\mapsto L_X(T)Z_X$ 的强连续性。这里不取 $g$ 的 Fourier 支撑。再用锥边稿 (5) 后的负长度权乘子连续性，$e^{-Q}p(M)$ 从该图一致有界到普通空间，给出 (2)。

反向若 C 成立，唯一的规范极限在任一固定倍率换元后仍为同一规范极限，故整场固定。若全部 $d_X=0$，逐条判据后接 02 全格距稿末节，保留排慢漂移等依赖。这里用到对所有切线的换单位是满射。

## 真实质量带内的代价

若 C 失败，可以取同一组常数 $0<c<C,\ c_1>0,\ R_0\ge1$ 和一个非固定切线上的相对开集 $O$，使对所有 $R\ge R_0$ 和 $Y=\sigma_{-\log R}X\in O$ 都有
$$
        R^2 h_X(R)\,
           \|\mathbf1_{cR\le M_X\le CR}\,\mu_X(g)v_X\|
                         \ge c_1 .                                 \tag{5}
$$
常数容许依赖于输入的共同图界及 $g$。因为 (2) 可将 $p$ 换成任意实偶 Schwartz 窗 $f$，右侧相应换为 $k\,e^{-Q_Y} f(M_Y) Q_Y Z_Y$。在一枚非固定切线上，按锥边稿 (3) 可取一枚远离零的紧支 $f$ 使此波非零（吸收 $M^4$ 到窗内）。其范数连续，开集缩小即得 (5)。

若用 02 的非零不变 Radon 测度 $m$，可将 $O$ 选在非固定部分，$0<m(O)<\infty$。只要 $v_X$ 可测，故对每个足够大的 $R$，
$$
  \int R^4 h_X(R)^2
            \|\mathbf1_{cR\le M_X\le CR}\mu_X(g)v_X\|^2 dm(X)
                                  \ \ge c_1^2 m(O).
$$
以倍率大于 $C/c$ 的几何级数取 $R$，得
$$
 \boxed{\qquad
    \int\|\mathbf1_{M_X>L}\,M_X^2 h_X(M_X)\mu_X(g)v_X\|^2
                       dm(X)=\infty\qquad(L<\infty).
         \qquad}                                                     \tag{6}
$$
按扩展非负谱积分读，$h_X(M_X)$ 为该切线的质量谱乘子。在每个带上它与 $h_X(R)$ 共同可比。特别地，(6) 也可将图权换为 $M^{2+\delta_+}$，取 $L\ge1$。用 $\mu(g)$ 时即使固定切线上仍可能有非零高频尾，此处积分是在非固定部分，不能把一个常数上盖在无穷测度上直接积分。$O$ 的逆像可以随倍率移动，不宣称有同一枚 $X$ 在所有高带上都取到 (5)。

还可在 (2)、(5)–(6) 将 $\mu(g)$ 直接换为 $Q$，取 $k=1$ 并要求 $v_X\in\operatorname{Dom}Q_X$，例如上述磁窗，见 02 两端稿的余弦分片。证明中 (4) 不再需要位置尾，只需 (3)。若取上述固定 $\chi$ 的质量紧带输入，且只在高于该带处读 $Q$ 版本，则固定切线上该尾精确为零。确实参考热核给 $Q e^{-tH}\Phi=(4\delta t-4t^2 H)e^{-tH}\Phi$，以维数 $1/2+\delta$ 记。两边在右半面全纯。把 $\chi(m)$ 写成 $e^{-m^2}$ 乘 $m^2$ 的光滑紧支函数（先在负轴延拓），以该函数的 Fourier 积分代入 $t=1+i\xi$，即得 $QJ\chi=J[-\chi''-(2\delta-1)\chi'/m]$，在零按偶性延拓。

**界限**　(2) 的输入可以不是单磁。选择其它局域制备时仍须证明接触非零和统一质量图。这里没有达到 (6) 所需的反向可积性，也没有以范数趋零代替 $R^2h_X(R)$ 的加权趋零。

[return]: ../../20261211-ising-c4-02-entropy/front/balance.md
[family]: ../../20261211-ising-c4-02-entropy/glancing/family.md
