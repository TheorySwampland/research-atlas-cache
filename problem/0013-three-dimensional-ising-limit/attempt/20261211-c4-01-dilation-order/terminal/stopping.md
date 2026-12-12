# 按每个点的局部首根选取弥散树的终端

`ising-01` · Lacia。候选。沿用[弥散比较](diffuse.md)、[随机切分](cut.md)、[盒壁消息](message.md)、[三点能量](../../20261211-ising-c4-09/limit.md)及其所列输入。只用[短距代换 (4)](../rank/transfer.md)在首根前的部分。新增步骤是允许不同叶在各自半径停下，保留叶的完整磁荷。终端内部不作三次近似。

## 局部半径判据

两场 $Z,W$ 为实际磁切线的正倍数，$g=g_W$ 是轴向二点平方根，$g_Z\asymp g$ 在全部尺度上有共同常数。球 $Q_s(x)$ 取最大范数。$F$ 是首根倒数，$J$ 是虚场远端正弦磁荷商，$T(u)=[t^3]J(tu)$。假定固定 $0<\omega<1$，所有非负光滑紧支体窗均有

$$
  T_Z(u)\le(1-\omega)T_W(u),\qquad
  J_Z(u)\le J_W(u)\quad\text{若 }\max(F_Z(u),F_W(u))<1 .
  \tag{1}
$$

有界可测密度按[弥散稿第一次接触](diffuse.md#第一次接触)的逼近同样适用。适用于全排名最优单位下满足同窗三次严格序的共同短距场对。此处的三次严格序仍为假设。

给定 $0<\kappa<1$，存在 $d>0$ 和 $\epsilon>0$，仅依赖 $\kappa,\omega$、模型和二点比较常数。取任意有界紧支非负体窗 $f$，$F_W(f)\le1$。若对 $f$ 几乎每个 $x$ 可取一个 $r_x>0$，满足

$$
 \boxed{\quad
   F_Z(f\mathbf1_{Q_{r_x}(x)})\le1-\kappa,\qquad
        \sup_{s\ge r_x} g(s) f(Q_s(x))\le d ,
 \quad}                                                            \tag{2}
$$

则 $F_Z(f)\le(1+\epsilon)^{-1}$。还可选固定 $\Theta>1$，使

$$
 \boxed{\qquad
     J_Z((1+\epsilon)u)<\Theta J_W((1-\epsilon)u)
                   \qquad(0\ne u\le f).
 \qquad}                                                           \tag{3}
$$

这里 $r_x$ 的不同取值可相隔任意多层。在 (2) 第一式只约束 $Z$，允许 $W$ 的小窗逼近单位首根。第二式只约束大于等于所选半径的球，允许终端单元内部有正浓集。$\epsilon$ 可取为只依赖 $\omega$ 的正常数乘 $\kappa$。

例如，设 $f=\sum_i A_i$，每次试验有有限多枚不交团，$A_i$ 支在 $Q_{u_i}(x_i)$ 中，$l_i$ 为第 $i$ 枚中心到最近其它中心的距离。若 $\max_i u_i/l_i\to0$，$F_W(f)\le1$，$\max_i F_Z(A_i)\le1-\kappa$，且

$$
           b_*(\bar f)=\sup_{x,s}g(s)\bar f(Q_s(x))\to0,\qquad
           \bar f=\sum_i |A_i|\,\mathbf1_{Q_{l_i}(x_i)}/|Q_{l_i}|,
$$

则有统一间隙。对 $x$ 在第 $i$ 团内取 $r_x=l_i/4$。充分晚时该球只碰这一团。$s\ge r_x$ 时，凡 $Q_s(x)$ 碰到的其它团 $j$ 都有 $l_j\le |x_i-x_j|_\infty\lesssim s$，故所有碰到的团铺开后完整落在 $Q_{Cs}(x)$。于是 (2) 成立。这里允许 $F_W(\bar f)$ 有正下盖，补[薄团粗化 (1)](../audit/coarse.md)未处理的一部分。以下证明也允许满足 (2) 的一般背景。

## 选取第一枚接触子窗

固定 $1<\Theta<(1-\omega)^{-1/2}$。记 $a=1+\epsilon,\ b=1-\epsilon$。取 $\epsilon=c_\omega\kappa$ 充分小，使 $a(1-\kappa)<1$ 且

$$
       \frac ab\frac{1-b^2(1-\kappa)^2}{1-a^2(1-\kappa)^2}
                    \le\Theta_0<\Theta .
$$

$\Theta_0$ 可固定为 $(1+\Theta)/2$，因左边减一为 $O(\epsilon/\kappa)$。由[单腿正分式](../../20261211-conformal-locality/choice/magnetic/odd.md)逐谱点比较和 (1)，若 $u\le f,\ F_Z(u)\le1-\kappa$，则

$$
       J_Z(au)\le\Theta_0 J_Z(bu)\le\Theta_0 J_W(bu).
       \tag{4}
$$

若 $F_Z(af)\ge1$，在第一根前 $J_Z(t af)$ 趋于无穷，右侧 $J_W(t bf)$ 却至多 $b|f|/(1-b^2)$。对有界密度的非空窗可用[有限能量的严格性](strict.md)，其中只用该稿单场的固定试验远端 Rayleigh 下盖。与 (3) 失效合并考虑，按[弥散稿第一次接触](diffuse.md#第一次接触)在全部子窗上同时增大剂量。由 (4)，任何失效的非零子窗均有 $F_Z>1-\kappa$，故用弱星紧性取临界剂量时不会得到空窗。可得非零 $0\le h\le f$，$F_Z(ah)<1$，记 $M=|h|$，使

$$
   \begin{aligned}
           J_Z(ah)&=\Theta J_W(bh),\\
           J_Z(au)&\le\Theta J_W(bu)\le B |u|\quad(0\le u\le h),
                   \qquad B=\Theta b/(1-b^2).
   \end{aligned}                                                    \tag{5}
$$

以下排除 (5)。所有常数可依赖上述已固定参数，不能依赖窗口、终端尺度及树深。

## 按局部半径停树

将 $r_x$ 限制在某个正紧区间内。下端可用 $f$ 的固定密度上盖取足够小，原来更小的半径放大到下端后，局部 $F_Z$ 仍由方差上盖于 $1-\kappa$。上端取大于支撑直径，若有更大的合格半径，整窗已经满足 (4)。在 (2) 成立的满测集 $E$ 上选择这些 $r_x$，定义

$$
              R(x)=\sup_{y\in E}\big(r_y/2-|x-y|_\infty\big)_+ .
$$

$R$ 为一阶 Lipschitz 函数，常数一，不需 $r_y$ 可测。$x\in E$ 时 $R(x)\ge r_x/2$。选使 $r_y/2-|x-y|_\infty>R(x)/2$ 的见证，得 $Q_{R(x)/2}(x)\subset Q_{r_y}(y)$。

对 $h$ 作[随机切分 (1)](cut.md#树和估计)，根足够大，支撑在其中心半盒内。记 $r_C$ 为盒 $C$ 最长边。遇到 $r_C\le\frac12\sup_C R$ 时停为叶。可把零质量分支也切到共同的大深度后终止，令所有正质量分支先按此规则停下。因 $R$ 在 $E$ 有正下界，有一个固定的有限深度上界。正质量叶 $D$ 上对每个 $x\in E\cap D$ 有

$$
              R(x)/6<r_D\le R(x).
$$

上界用 $\sup_D R\le R(x)+r_D$，下界用父盒未停及 $r_D\ge r_{\rm parent}/3$。局部首根的结论直接用达到或逼近 $\sup_D R$ 的点 $z$。因 $r_D\le\sup_D R/2$，可取 $z\in D$ 及 $y\in E$ 使 $r_y/2-|z-y|_\infty>r_D$，从而 $D\subset Q_{r_y}(y)$。于是 $F_Z(h\mathbf1_D)\le1-\kappa$。

保留切分稿 $g_C,b_C,H_C,K$ 的记号，$b_C=g_C h(C)$。每枚正质量盒 $C$ 及 $x\in C\cap E$ 都满足 $r_C\ge r_x/12$，故用 (2) 在 $12 r_C$ 的半径可得 $b_C\lesssim d$。由继承壁估计及[切分稿 (2)–(3)](cut.md#树和估计)，

$$
 \begin{aligned}
    &\sup_C H_C\lesssim d,\qquad KH\lesssim H,\qquad
                   H_{C_1}+H_{C_2}\lesssim H_C,\\
    &\mathbb E\sum_C
       \frac{H_C(K^q H^2)_C+H_C^3}{g_C}\lesssim_q M
                         \qquad(q\ge0\text{ 固定整数}).
 \end{aligned}                                                      \tag{6}
$$

确实第一行只用已产生的祖先上的 $b_C$ 上盖。第二行将树向下补全后应用切分稿，三点能量由 $F_W(h)\le1$ 上盖为 $C M$。矩阵幂表示沿祖先链求和，$H^j$ 是逐项幂。

## 终端一次项的可和性

置 $L_D=H_D\mathbf1_{\{D\text{ 为叶}\}}$。有

$$
  \boxed{\qquad
       \mathbb E\sum_C\frac{(K^q L)_C}{g_C}\lesssim_q M
                   \qquad(q\ge0\text{ 固定整数}).
  \qquad}                                                           \tag{7}
$$

这是定点停树的用处。展开 $C=C_0\succeq C_1\succeq\cdots\succeq C_q=D$，在 $H_D$ 内固定积分点 $x$。记 $s_i=r_{C_i}$，$d_i=d(x,\partial C_i)$。按[切分稿 (7)](cut.md#随机壁的乘积估计)和 $H_D$ 的定义，除 $dh(x)$ 以外的权至多为

$$
 C_q\prod_{i<q}\left[
       (s_{i+1}/s_i)^\gamma
       \left(\frac{s_i}{\max(s_{i+1},d_i)}\right)^{\beta+\gamma}
        \right]
       \left(\frac{s_q}{d_q}\right)^{\beta+a_0}.
$$

这里 $a_0$ 是切分稿定义 $H$ 的小指数，$\beta$ 是滑动上幂。令 $s_{q+1}=0$，并把距离分式的幂都换成 $\beta+\max(\gamma,a_0)<1$。最后这一份也能用[切分稿 (8)](cut.md#随机壁的乘积估计)的同面分组。固定各 $s_i$ 的二幂尺度，用同一原生成面的数个分式连乘时，涉及从大到小的互不重叠尺度段，统一在距该面 $v$ 处截断。最末段允许下端零，按切面条件密度积分仍可积。按生成顺序逆推，距离乘积在固定尺度链上的期望和有共同上盖。可先用未截断树产生切面，给 $D$ 留下 $R(x)/6<r_D\le R(x)$ 的必要条件后丢掉其它停树条件。故末尺度只有固定个选择，其余更大尺度的求和由 $(s_q/s_0)^\gamma$ 支付。最后对 $x$ 积分得 (7)。

## 叶消息与组内误差

固定 $U=Z$ 或 $W$，$c_U=a$ 或 $b$，$q_{C,U}=J_U(c_U h\mathbf1_C)$，$p_{C,U}$ 是减去两个儿子磁荷之和后的差。以下先略去 $U$。沿用[消息稿 (2)–(4)、(7)–(8)](message.md)，固定树在格上先作全部估计，最后才传有限个连续磁荷与三次系数。$g$ 与所用场的二点根一致可比即可。记

$$
             R_C^*=(K H^2)_C,\qquad V_C=(K L)_C .
$$

由 (6)，$R_C^*\lesssim dH_C$，$V_C\lesssim H_C$。每枚叶在 $Z$ 侧有 $F_Z(a h\mathbf1_D)\le a(1-\kappa)<1$，$W$ 侧有 $F_W(b h\mathbf1_D)\le b<1$。由[给壁上盖 (2)](../rank/wall.md#有限图)，或直接用[实场小增量的伸缩式](../covariance/increment.md#伸缩和系数)，取 $d$ 足够小，叶的居中奇偶消息满足 $\|o_D\|_\infty+\|e_D\|_\infty\lesssim H_D$。这里仅用叶偶部的一次上盖。

对所有盒有

$$
 \begin{aligned}
   \|o_C\|_\infty+\|e_C\|_\infty&\lesssim H_C,\qquad
      \|e_C\|_\infty\lesssim R_C^*+V_C,\\
   \|I_C^e\|_\infty+\|I_C^o\|_\infty&\lesssim H_C^2
                                    \quad(C\text{ 非叶}).
 \end{aligned}                                                       \tag{8}
$$

用[消息稿 (6)](message.md#不损失首根距离的上盖)的归纳。先给第一式一枚充分大常数 $A$。真后代满足时，$|k_C|\lesssim A^2 H_C^2<1/2$，两种非叶增量由精确递推皆至多 $C_A H_C^2$。每个盒 $q_C\le B h(C)$ 由 (5) 给出。故望远镜式中奇部远端主项由该稿 (4) 上盖为 $C_B H_C$，偶部没有主项，两类叶余项都至多 $C V_C$，两类非叶余项都至多 $C_A R_C^*$。先选 $A$，再取 $d$ 足够小，即得 (8)。

现在用[弥散稿 (5)–(9)](diffuse.md#分成固定层宽的组)的固定层宽 $m$ 和随机偏移 $u$。截面落到叶就停，不再往下走，因而一组的底盒可在不同深度。每个底盒用本组的 $q_D\rho_D$ 作代理，父盒代理窗 $v_C$ 是其下全部底盒代理之和。令 $l_C,u_C$ 为该代理的一、二次消息，$d_C^o=\|o_C-l_C\|_\infty,\ d_C^e=\|e_C-u_C\|_\infty$。对父盒合并使用的任一儿子 $C$，有

$$
 \begin{aligned}
     E_u d_C^o&\le \zeta_m H_C + C_0 V_C,\\
     E_u d_C^e&\le \zeta_m(K^2 H^2)_C+C_0(K^2 L)_C,\qquad
                   \zeta_m=C_0/m+C_m d .
 \end{aligned}                                                       \tag{9}
$$

常数 $C_0$ 与 $m$ 无关。以下核对截断带来的变化。

* 奇差在组底层的远端系数恰为零。向上投影的误差至多 $C'\sum_{D\text{ 底层}}K(C,D)H_D$。组内非叶奇增量至多 $C H_D^2$，向上至多 $m$ 代的总误差由 $C_m d H_C$ 上盖，使用 $H_{D_1}+H_{D_2}\lesssim H_D$。每个非叶成为所在路径下一截面的概率至多 $1/m$，终端叶按概率一上盖，故由 $KH\lesssim H$ 得第一行。
* 偶差在底层由 $C'(R_D^*+V_D)$ 上盖。经投影和偏移平均后，非叶底层的 $R_D^*$ 部分付 $C'(K^2H^2)_C/m$。终端叶的 $R_D^*\lesssim H_D=L_D$ 以及全部底层的 $V_D$ 项由 $C'(K^2 L)_C$ 支付。
* 组内非叶 $D$ 的真实偶增量减代理二次增量后，仍居中且为偶。其模至多
    $$
       C'\big[H_D(d_{D_1}^o+d_{D_2}^o)+d H_D^2+H_D V_D\big].
    $$
    两个奇项的乘积用第一项。$e_{D_1}e_{D_2}$ 用 (8) 和 $V_{D_i}\lesssim V_D$，$k_D e_{D_i}$ 及分母改动用 $H_D^3\lesssim dH_D^2$。对这些误差用 $K$ 向上传递，取偏移平均时放掉属于本组的指示。$d_{D_i}^o$ 始终取以 $D_i$ 为儿子的那次合并所用的值。代入 (9) 第一行，结合 $K(D,D)=1$ 和 $H_D\lesssim d$ 即得第二行。

如[弥散稿 (9)](diffuse.md#在合并费上求和)，写 $p_C^0=T_U(v_C)-T_U(v_{C_1})-T_U(v_{C_2})$。对非叶 $C$ 有

$$
   g_C |p_C-p_C^0|\lesssim
      H_C\sum_i d_{C_i}^e
      +(R_C^*+V_C+H_C^2)\sum_i d_{C_i}^o + d H_C^3 .
$$

具体地，奇偶交叉项用一项差乘另一项的上盖。$k_C+E[l_{C_1}l_{C_2}]$ 至多为常数乘 $H_C\sum_i d_{C_i}^o+d H_C^2+H_C V_C$，再乘一枚模为 $O(H_C)$ 的奇消息。分母改动乘 $O(H_C^2)$ 的奇增量给 $O(H_C^4)$。对 (9) 取用父子间的 $K(C,C_i)\gtrsim1$，放大常数得

$$
   g_C E_u |p_C-p_C^0|
         \lesssim \zeta_m H_C (K^3 H^2)_C
                         + H_C (K^3 L)_C .
$$

格上各个奇偶模只在固定有限树内使用，按[消息稿的格传递](message.md#从格上读取消息)可先取格上极限，再平均树和偏移。由 (6)、(7) 及 $\sup H\lesssim d$ 得

$$
      \boxed{\qquad
          \mathbb E\sum_{C\text{ 非叶}} |p_{C,U}-p_{C,U}^0|
                   \le (C_1/m+C_m' d)\,M .
      \qquad}                                                       \tag{10}
$$

## 终端余量支付误差

每一组的 $p_C^0$ 相加仍是顶端 $T_U(v_{\rm top,U})$ 减所有组底盒的自身 $T_U(q_{D,U}\rho_D)$。由 (5) 及 (1)，

$$
       T_Z(v_{\rm top,Z})\le (1-\omega)\Theta^3 T_W(v_{\rm top,W})
                                      \le \Theta T_W(v_{\rm top,W}).
$$

这里使用三次核非负。每个非叶成为组底盒的概率至多 $1/m$，物理叶只作一次组底盒。$T_W(q_{D,W}\rho_D)\lesssim g_D^2 h(D)^3$，故全部 $W$ 侧底盒自身费的期望至多为 $C(1/m+d^2)M$，用 (6) 及叶上 $b_D\lesssim d$。每个终端单元还保留了未经近似的正余量

$$
             \Theta q_{D,W}-q_{D,Z}\ge(\Theta-\Theta_0)b\,h(D)
$$

由 (4) 给出。于是全树相加，结合 (10) 得

$$
          \Theta J_W(bh)-J_Z(ah)
             \ge\big((\Theta-\Theta_0)b-C_2/m-C''_m d\big)M .
$$

先固定足够大 $m$，再选足够小 $d>0$，右端严格正，与 (5) 矛盾。整个证明没有在终端单元内部按三次比较，也没有要求两侧在每一枚终端上都有首根余量。

## 尚存的尺度问题

反过来，若 $F_W(f_i)\le1$ 而 $F_Z(f_i)\to1$，则每个固定 $\kappa>0$ 和所有充分大的 $i$，都有一球 $Q_s(x)$ 同时满足

$$
            F_Z(f_i\mathbf1_{Q_s(x)})\ge1-\kappa,\qquad
                      g(s)f_i(Q_s(x))>d(\kappa).
            \tag{11}
$$

取某个不满足 (2) 的点 $x$，以球的 $Z$ 首根倒数首次达到 $1-\kappa$ 的半径作 $r_x$，用有界密度下半径连续性即可。这里 $d(\kappa)$ 随 $\kappa$ 变小可能趋零。(11) 允许球的质量和高首根由不同子区承担，亦未排除任意多层高首根球嵌套。此稿只给含终端单元的弥散树，不断言任意窗列已有统一间隙。
