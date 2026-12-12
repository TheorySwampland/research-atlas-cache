# 用受控的真实子窗放大磁荷比较

ising-01 · Lacia。候选。采用[线性门槛](linear.md)、[首根前退步](retreat.md)、[组底退薄条 (1)](trimming.md)及其上游。用[总质量谱端 (2)](../rank/mass.md)与同窗三次严格差时，可把线性门槛中的小常数换成**任意固定常数**。无需外层三点能量有额外上盖，也不使用[全正外壁反测](phase-test.md)所述待证的无条件相位上盖。

## 条件与结论

沿用[线性稿](linear.md#判据)的场对 $Z,W$，$g=g_W\asymp g_Z$。$F$ 表首根倒数，$J$ 表虚磁荷商，$T(u)=[t^3]J(tu)$。假定对非负紧支体窗有
$$
 \begin{aligned}
     &T_Z(u)\le\gamma T_W(u),\qquad 0<\gamma<1,\\
     &J_Z(u)\le J_W(u)\qquad(\max(F_Z(u),F_W(u))<1),\\
     &\lim_{\kappa\downarrow0}\sup_{F_W(u)\le1,\ u\ne0}
                     \kappa J_Z((1-\kappa)u)/|u|=0 .
 \end{aligned}                                                      \tag{1}
$$
第三项要求对给定场对族一致，包括 $F_Z(u)\le1$。在[总质量谱端稿 (1)–(4)](../rank/mass.md#量词与结论)的范围内后两项已有候选证明。第一项仍是条件。可用有界可测密度，见[弥散稿的逼近](diffuse.md#第一次接触)。

固定 $1<\Theta<\gamma^{-1/2}$。存在只依赖 $\Theta$ 的 $c_0>0$ 使以下结论成立。给定任意固定 $L<\infty$，令 $\kappa\downarrow0$，$F_W(f)\le1$，在 $f$ 几乎每个 $x$ 有半径 $r_x>0$ 使
$$
       F_Z(f\mathbf1_{Q_{r_x}(x)})\le1-\kappa,\qquad
         \sup_{s\ge r_x} g(s) f(Q_s(x))\le L\kappa .
                                                                    \tag{2}
$$
则在充分晚的试验中，取 $a=1+c_0\kappa,\ b=1-c_0\kappa$，有
$$
 \boxed{\begin{aligned}
          &F_Z(af)<1,\qquad
             J_Z(au)<\Theta J_W(bu)\qquad(0<u\le f),\\
          &\sup_{0<u\le f}\kappa J_Z(au)/|u|\longrightarrow0 .
 \end{aligned}}                                                     \tag{3}
$$
第二行的极限对满足上述条件的全部试验一致。以下的 $o(1)$ 均以 $\kappa\downarrow0$ 解释，另有小参数时注明先后。

## 两种首次接触

写 $q(u)=J_Z(au),\ w(u)=J_W(bu)$。取 $\Theta_0=(1+\Theta)/2$，$c_0$ 按[终端稿 (4)](stopping.md#选取第一枚接触子窗)选得充分小。只要 $0\le u\le f,\ F_Z(u)\le1-\kappa$，就有
$$
           q(u)\le\Theta_0 w(u),\qquad
                 q(u)\le \rho(\kappa)|u|/\kappa,\qquad \rho(\kappa)\to0 .
                                                                    \tag{4}
$$
第二项由 (1) 和[退步稿 (8)](retreat.md#磁荷用较小系数归一)给出。

固定一个稍后取小的 $\nu>0$。若 (3) 第一行或 $q(u)<\nu|u|/\kappa$ 在某枚非零子窗上失效，按[终端稿 (5)](stopping.md#选取第一枚接触子窗)同时使用两种比较函数，得非零 $h\le f,\ F_Z(ah)<1$，满足
$$
    q(u)\le \Theta w(u),\qquad q(u)\le\nu |u|/\kappa
                     \quad(0\le u\le h),\qquad
    Q:=q(h)=\min\{\Theta w(h),\,\nu |h|/\kappa\}.
                                                                    \tag{5}
$$
因 (4) 及 $\rho(\kappa)<\nu$，接触子窗不会退化。下文对 (5) 的任意非零子窗也作同样分析，这时重新把它记作 $h$，只要求两个上盖，不要求最后的等号。记 $M=|h|$，$q_C=q(h\mathbf1_C)$，$w_C=w(h\mathbf1_C)$。

## 在有界费用内保留叶插值

先说明[线性稿 (4)](linear.md#叶奇部的一份插值)所需的一项扩展。沿用那里的单场记号，$F(v)\le1-c\kappa$，
$$
       B=g(r)J(v),\qquad
       L_D=\kappa^{-1}\int_D g(d_D(x))(r/d_D(x))^{a_0}\,dv(x).
$$
若 $L_D\le L_*<\infty$，$B/L_D$ 充分小，$\kappa$ 充分小，则在整个剂量段有
$$
        \|o_D\|_\infty+\|e_D\|_\infty^{1/2}
                         \lesssim B^\zeta L_D^{1-\zeta},
       \qquad \zeta=a_0/(2+\beta+a_0).
                                                                    \tag{6}
$$
小量门槛允许依赖 $L_*$。确实取 $\tau=(B/L_D)^{1/(2+\beta+a_0)}$。在[线性稿 (6)](linear.md#薄层)选定薄层时，内壁还可要求
$$
       \int_{\{d_D>t_0\}}
           g(d_D-t_0)\left(\frac r{d_D-t_0}\right)^{a_0}dv
                                                \lesssim\kappa L_D .
$$
用 $\beta+a_0<1$ 在 $[2\tau r,3\tau r]$ 平均，距外壁至多 $6\tau r$ 的部分由原带幂费用上盖，余下距离可比。故内核满足[退步稿 (1)–(2)](retreat.md#剂量接近一时的相位)，在自身壁上的全段相位及归一消息减一都充分小。此处只需任意固定的小门槛，由反设 $\kappa\to0,\ B/L_D\to0$ 的序列即可得到统一取值。薄层费用仍为 $O(\tau^{a_0}L_D)$。按线性稿的外壁小片证明，外壁奇部为 $O(\tau^{a_0}L_D+\tau^{-2-\beta} B)$，再用[小相位递增 (4)](monotone.md#条件虚场的奇部本身递增)给偶部二次界，即得 (6)。整个论证只用固定试验后的格极限上盖。

## 用较小一侧统一计价

按[终端稿停树](stopping.md#按局部半径停树)，采用[薄条稿](trimming.md#记号)的 $q_C,\mu_C,S,\Delta,p_C$，**全部取 $Z$ 侧**。于是
$$
            g_C h(C)\lesssim L\kappa,\qquad
            q_C\le \nu h(C)/\kappa,\qquad \Delta\lesssim L\nu .
$$
在[线性稿三份壁权](linear.md#终端使用第三份壁权)中用上述 $\mu_C$，仍记 $X,Y,U$ 为三种壁积分，$V=U^\zeta Y^{1-\zeta}$，$H=X+V$。切面同时满足三种费用上盖。则
$$
 \begin{aligned}
          &\sup(X+U)\lesssim L\nu,\quad \sup Y\lesssim L,\quad
                        \sup H\lesssim L\nu^\zeta,\\
          &K X\lesssim X,\quad K V\lesssim V,\quad
              X_{C_1}+X_{C_2}\lesssim X_C,\quad
              V_{C_1}+V_{C_2}\lesssim V_C,\\
          &E\sum_C X_C(K^j X^2)_C/g_C\lesssim_j S,\qquad
                                     \sum_C q_C V_C\lesssim L\nu^\zeta Q .
 \end{aligned}                                                       \tag{7}
$$
前两行和第三行首项用[磁荷稿 (4)](threshold.md#证明加权树估计)。末项用[线性稿 (9)–(11)](linear.md#按当前磁荷比例分组)，按 $\kappa q_C/h(C)$ 分档时只从 $2^{-n}\lesssim\nu$ 开始，故多得 $\nu^\zeta$。物理叶满足 (4)，$B/L_D\lesssim\nu$，故 (6) 给真实消息的奇部与偶部平方根以 $C V_D$ 为上盖。于是[线性稿 (8) 后的归纳](linear.md#终端使用第三份壁权)对 $Z$ 一侧成立，$H$ 为上盖权。奇部主项只需一倍 $\mu_C$，与 $L,\nu$ 无关。

按[薄条稿](trimming.md#记号)宽度 $m$ 分组，代理 $v_B$ 在每组底盒按 $q_D$ 全额计。令 $A=E\sum_B T_Z(v_B)$。充分大的 $m$、充分小的 $\nu$、再充分小的 $\kappa$ 下，
$$
          S\le C Q,\qquad A\le C Q .
                                                                    \tag{8}
$$
而且给定任意 $\xi>0$，按同样先后次序选参，若只保留从根开始、在若干组底提前停下的组，记 $\mathcal B$ 为保留组，$\mathcal P$ 为其最终叶，$P=E\sum_{D\in\mathcal P}q_D$，则
$$
               \left|Q-P-E\sum_{B\in\mathcal B}T_Z(v_B)\right|
                                                      \le\xi Q .
                                                                    \tag{9}
$$
此处 $C$ 不依赖 $\xi,m,\nu$。提前停树仅在分好组后作，原树与代理均不变。

具体地，[对数稿 (6)–(8)](logarithm.md#分两类盒处理组内误差)与[线性稿最后的替换](linear.md#结论的传递)只对 $Z$ 侧使用，给全部合并的绝对误差上盖
$$
           C(1/m+1/A_0+C_m L\nu^\zeta) S
                  +C_m A_0 L^2\nu^{2\zeta} Q,\qquad A_0\ge1 .
$$
这是将分界取为 $X_C^2=A_0 L\nu^\zeta V_C$，用 (7) 的末项计第一类费用。第二类用 $K^j V^2\lesssim_j L\nu^\zeta V$。所有组底自身三次费用至多 $C S/m+C\Delta^2 Q$，非物理叶的截面概率为 $1/m$ 或零。全树先取 $P$ 为物理叶磁荷和的期望，故 $A\le Q$ 加上述两份误差。另由[磁荷稿 (9)](threshold.md#用组顶三次项支付局部磁荷的三次和)有 $S\le C A+C(m+1)\Delta^2 Q$。先取 $m,A_0$ 大，再取 $\nu$ 小，得 (8)。将全树绝对误差用于任何保留组，即得 (9)。

## 每组重新选取真实子窗

固定 $K_0<\infty$，考虑
$$
                 1/\Theta\le \tau\le K_0\nu^{-1/3}.
$$
每组的底盒 $D$ 及其 $D^-,t_D$ 按[薄条稿](trimming.md#记号)。若 $w(h\mathbf1_{D^-})\ge\tau t_D$，取
$$
             u_D=s_D h\mathbf1_{D^-},\quad 0\le s_D\le1,
                          \qquad J_W(bu_D)=\tau t_D .
$$
这是实标量的连续选择，$t_D=0$ 时取零。否则取 $u_D=0$。记 $t'_D=J_W(bu_D)/\tau$，其值为 $t_D$ 或零，$v'_B=\sum_{D\in\mathcal D(B)}t'_D\rho_D$。令组内各盒 $C$ 的真实源为其下各 $bu_D$ 之和，在这些真实源上计算 $W$ 侧的合并增量 $\widehat p_C$，令 $\widehat p_C^0$ 为按 $\tau t'_D\rho_D$ 所作三次代理合并增量。不同组的真实源不要求在接口一致。关键有
$$
    0\le\widehat p_C\le w_C-w_{C_1}-w_{C_2},\qquad
    E\sum_{C\text{ 非叶}}|\widehat p_C-\widehat p_C^0|
           \le \tau^3\big(C_\delta/m+C_{m,\delta}(\tau L\nu)^2\big) S .
                                                                    \tag{10}
$$
第一式逐节点来自 $J_W$ 的正混合系数，真实源在本组每处都不超过 $b h$ 的对应限制。这里避免对归一消息直接作随机混合。独立混合后再用父盒配分归一会改变儿子分量的权重，若无额外论证，这种混合不能直接下盖真实磁荷增量。

### 底盒消息

对非空的 $u_D$，在 $D$ 内向内平移各面 $\delta r_D/2$ 作内壁。其源距内壁至少 $\delta r_D/2$，$F_W(bu_D)\le b$，带幂壁积分除以 $\kappa$ 后至多 $C_\delta L$。内壁尺度的真实磁荷乘 $g$ 至多 $C\tau\Delta\lesssim K_0 L\nu^{2/3}$。由[退步稿 (1)–(2)](retreat.md#剂量接近一时的相位)，内壁全段消息与一充分接近，且奇部递增。按[小片投影 (7)](linear.md#外壁小片)由内壁投至 $D$ 外壁，全段有
$$
               \|o_D\|_\infty+\|e_D\|_\infty^{1/2}
                                     \lesssim_\delta g_D\tau t'_D .
                                                                    \tag{11}
$$
确实两壁间无源，固定 $\delta$ 后以 $O_\delta(1)$ 枚小片上盖外壁相位。再对外壁使用[小相位递增 (4)](monotone.md#条件虚场的奇部本身递增)及偶部居中。空源两项都为零，特别物理叶两项均为零。这里不要求 $W$ 侧自己的全窗满足无原子条件。

### 组内估计

写 $Y'_C=\tau X_C$，$R'_C=(K(Y')^2)_C$，$\lambda=\sup Y'\lesssim\tau L\nu$。本小节隐常数允许依赖 $\delta$，除明确下标外不依赖 $m,\tau$。用[消息稿 (2)–(3)、(7)–(8)](message.md)，真实与代理消息分别为 $o_C,e_C$ 和 $l_C,u_C^{(2)}$。在本组底盒 $D$，(11) 给 $C_\delta Y'_D$ 的奇部及偶部平方根上盖，且 $o_D-l_D$ 的远端系数为零。代理的线性项 $\|l_C\|_\infty\lesssim Y'_C$，因为各底盒磁荷 $\tau t'_D\le\tau\mu_C(D)$。代理二次项 $\|u_C^{(2)}\|_\infty\lesssim R'_C$。真实消息满足
$$
       \|o_C\|_\infty\lesssim_\delta Y'_C,\qquad
       \|e_C\|_\infty\lesssim_\delta R'_C,\qquad
       \|I_C^o\|_\infty\lesssim_\delta\lambda^2 Y'_C
                        \quad(C\text{ 非底盒}).
$$
说明此处无需上盖组内真实磁荷。假设真后代上奇部由大常数 $A_1$ 乘 $Y'$ 控制，偶部由 $A_2 R'$ 控制，$R'\lesssim\lambda Y'$。取 $\lambda$ 足够小，偶部亦至多 $A_1Y'$。则[精确合并](message.md#逐点合并)的偶增量至多 $C A_1^2(Y'_C)^2$，分母有固定正下界。由居中偶部投影和望远镜可在选定 $A_1$ 后选 $A_2$。奇增量至多 $C_{A_1,A_2}\lambda^2 Y'_C$。从底部把 $o_D-l_D$ 的零磁荷差投影上来，至多 $C_\delta(KY')_C\lesssim_\delta Y'_C$。组内所有奇增量投影只用一致范数收缩、至多 $m$ 代以及 $Y'_{C_1}+Y'_{C_2}\lesssim Y'_C$，至多 $C_{m,A_1,A_2}\lambda^2Y'_C$。故 $A_1,A_2$ 可与 $m$ 无关，最后使 $\nu$ 依赖 $m,\delta,K_0,L$ 充分小即得。

于是逐行采用[弥散稿 (6)–(9)](diffuse.md#细盒替换的误差)的差上盖，以 $Y'$ 代 $H$，最底误差 $\tau_n$ 取零。具体地，合并所用儿子的奇偶差在随机偏移平均后至多为
$$
       (C_\delta/m+C_{m,\delta}\lambda^2)Y'_C,\qquad
       (C_\delta/m+C_{m,\delta}\lambda^2)(K^2(Y')^2)_C .
$$
在偏移取平均前，奇差的底盒费用由 $C_\delta Y'_D$ 支付，偶差由 $C_\delta R'_D$ 支付。指定的非物理叶成为本组底盒的概率至多 $1/m$，物理叶两种差都为零。内部偶增量差仍由 $C_\delta$ 乘 $Y'_C$ 乘两儿子奇差之和，再加 $C_\delta\lambda^2(Y'_C)^2$ 上盖。故没有物理终端的附加层误差。按弥散稿 (9) 及 (7) 的加权三次和，得 (10) 第二式。所有组先在各自的真实删减源上用有限树格极限，故无需把壁条件律直接传到切线。

## 一次放大

记 $\Gamma=1/\gamma>1$。给定任意小 $\xi>0$，可使下式与 (8)–(9) 同时成立。对任意保留组及其最终叶，若保留组中所有因 $w(h\mathbf1_{D^-})<\tau t_D$ 而改成空源的底盒都满足 $t_D\le\theta q_D$，则
$$
 \boxed{\quad
     w(h)\ \ge\ E\sum_{D\in\mathcal P} w_D
              +\tau^3\big\{\Gamma(Q-P)-(\xi+C\theta)Q\big\}.
 \quad}                                                            \tag{12}
$$
顺序为先固定 $\xi,K_0$，再取 $\delta$ 充分小，$m$ 充分大，$\nu$ 充分小，最后 $\kappa$ 充分小。$C$ 与 $\theta,\tau,\nu,\kappa$ 无关。证明如下。

在完整 $W$ 窗的望远镜中，最终叶保留真值，每个合并用 (10) 下盖。组内代理增量相加为 $\tau^3 T_W(v'_B)$ 减本组底盒的三次项。所有组底自身费用至多 $C\tau^3(S/m+\Delta^2 Q)$。用[薄条稿 (1)、(4)](trimming.md)并注意 $T_W\lesssim T_Z$ 由三点核双向上盖和下盖给出，故
$$
      E\sum_{B\in\mathcal B}T_W(v'_B)
        \ge \Gamma E\sum_{B\in\mathcal B}T_Z(v_B)
                      -C\delta S-C_{m,\delta}\Delta^2 Q-C\theta A .
$$
取 (9) 的误差小于 $\xi/(4\Gamma)$。由 (8)，其余各项与 (10) 的误差在上述取参次序下均可合入 (12)。特别 $C_\delta/m$ 在 $\delta$ 固定后可变小，$\tau L\nu\le K_0 L\nu^{2/3}$，故允许整个 $\tau$ 区间。所有保留组的条件均逐棵树、逐偏移检验，$P$ 和右侧首项最后取期望。

## 放大到超过总质量上盖

取 $\tau_0=1/\Theta$，由 $\Theta<\gamma^{-1/2}$ 得 $\Gamma\tau_0^2>1$。固定 $\xi>0$ 足够小，使 $(\Gamma-3\xi)\tau_0^2>1$。用 (5) 首个上盖于全部内核，取 $\tau=\tau_0$，没有供给不足的内核，故 (12) 可取 $\theta=0$。使用全部组，最终叶均为物理叶，按 (4) 有
$$
           w(h)\ge P/\Theta_0+\tau_0^3[\Gamma(Q-P)-\xi Q]
                                                    >\tau_0 Q .
$$
最后一步另取 $\xi$ 使 $\tau_0^3\xi<1/\Theta_0-\tau_0$。故首次接触只可能是 $Q=\nu M/\kappa$。

以下对这枚接触窗的所有子窗同时使用 (12)。取常数 $0<\sigma<1$ 十分接近一，使
$$
                 H_0=(\Gamma-2\xi)\sigma^3,\qquad H_0\tau_0^2>1 .
$$
若 $\tau_0\le t\le K_0\nu^{-1/3}$ 且全部子窗上已有
$$
           w(u)\ge t\, q(u)-r(\kappa)|u|/\kappa,\qquad r(\kappa)\to0 ,
                                                                    \tag{13}
$$
则在 $\sigma t\ge\tau_0$ 时把 $t$ 换成 $H_0t^3$ 后仍有 (13)，误差可更换。证实时可把 $r$ 增大到严格正。取任一子窗重新记为 $h$。自顶向下保留组，在组底 $D$ 若 $q_D\le\sqrt r\,h(D)/\kappa$，则不再向下保留，且在本组可直接令该底盒的代理和真实删减源都为零。这样做在 (12) 中另付 $o(1)M/\kappa$，具体见下段。其余组底用 $\tau=\sigma t$。若内核供给不足，(13) 施于该内核给
$$
      t_D\le \frac{r\, h(D)}{(1-\sigma)t\,\kappa}
                     \le \frac{\sqrt r}{(1-\sigma)t}\,q_D .
$$
这使 (12) 中 $\theta$ 可取趋零的量。

对上述提前停下的组底，若原本供给充分，直接保留其正常的删减源即可。若供给不足或选择将它置零，代理三次的损失在除去 $\tau^3$ 后至多为 $C_m\Delta^2\sum q_D$，用[薄条稿 (2) 后](trimming.md#分开两种损失)固定一腿的密度估计。提前停下的这些底盒互不交，故 $\sum q_D\le\sqrt r\,M/\kappa$。可在 (10) 中对所有组仍用原选源，把这些额外损失只在三次下盖处支付。由 (4) 得
$$
                   P\le(\rho(\kappa)+\sqrt r)M/\kappa .
$$
故 (12) 右侧去掉最终叶的非负贡献后至少为 $H_0 t^3 Q-o(1)M/\kappa$。$t,\nu,m$ 此时已固定，误差对所有子窗一致。由此证明放大。初次用 $t=\tau_0$ 时无加法误差，不必缩为 $\sigma t$，直接由 (12) 得 (13) 于 $H_0\tau_0^3$。可预取 $\sigma$ 足够接近一，使 $\sigma H_0\tau_0^3>\tau_0$，以后的放大都可用上述缩量步骤。

最后 $w(h)\le C_b M/\kappa$，$C_b$ 是只依赖 $c_0$ 的常数，由正分式即可。预取 $K_0$ 使
$$
                          H_0 K_0^3>2 C_b .
$$
从 $\tau_0$ 起迭代 $t\mapsto H_0 t^3$，直至即将越过 $K_0\nu^{-1/3}$。越过后只把 (13) 中的系数降至 $K_0\nu^{-1/3}$，再放大一次，得到系数 $H_0 K_0^3/\nu$。取 $\nu$ 足够小保证上限大于 $\tau_0/\sigma$。固定 $\nu$ 后总共只需有限次，故最后误差仍为 $o(1) M/\kappa$。在接触窗上代入 $Q=\nu M/\kappa$ 与 $w$ 的上盖矛盾。

因此 (5) 不存在。对每个充分小的固定 $\nu$ 都可在充分小的 $\kappa$ 下排除两种接触，即得 (3)。

## 可用范围

若 $1-F_Z(f)=o(\kappa)$，则任何满足 (2) 第一式的可测半径选法都必须使第二式左侧对 $x$ 的本质上确界除以 $\kappa$ 趋向无穷。特别地，将 (2) 的余量换成 $\kappa/2$，用[终端稿 (11)](stopping.md#尚存的尺度问题)的首次达到半径，存在球同时满足
$$
           F_Z(f\mathbf1_{Q_s(x)})>1-\kappa,\qquad
                          g(s)f(Q_s(x))/\kappa\longrightarrow\infty .
$$
这里相对 [退步稿 (7)](retreat.md#末端有余量时的粗能量判据)去掉了粗能量限制，代价是使用同窗三次严格差且只保留固定比例的首根余量。仍允许归一质量比 $\kappa$ 大很多却趋零，也未排除这些球全部逐层嵌套。
