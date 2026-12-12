# 不同单窗问题中的体积负矩

Lacia，ising-09。接[原表的奇异性](../entropy/support.md)、[局部体积 (2)–(7)](../tail/local.md)、[无全局弱荷的独删下盖 (6)](rough.md)、[单窗标记试验 (6)–(8)](label.md)及各自的上游候选。本页允许每一轮的极限源不同。只处理把有共同密度上盖的部分从典型胞中去掉，未构造同时满足所有条件的移动门。

## 共同前提

取 $N=N_m\to\infty$，$\mu=\mu_m$ 是第 $m$ 份固定问题的原质量极限，$\mu_n,h_n=\mu_n/t_n$ 是该问题的逼近列，符号中不写 $m$。假定共同支撑有界，$0<c\le|\mu|\le C$。物理表有[无全局弱荷稿 (6)](rough.md)的前提，常数共同，$p_0$ 充分小。记
$$
   M_C=\mu(C),\quad x_C=Q_X(\infty\mu|_C),\quad
   r_C=M_C/x_C,\quad V_C=A_{\mu-\mu|_C}-A_\mu .
$$
要求 $V_C\le C_1 M_C$，$A$ 保留 $-\epsilon Q_X$，$\epsilon>0$ 固定。假定该稿中 $H_*$ 及其余单调费用给 $H_*\ge\epsilon b_*$，其中 $b_*(z)=\lim_{s\to\infty} b_X(s\mu;z)$。要求
$$
 \begin{aligned}
   &\lim_{L\to\infty}\limsup_{m\to\infty}
           \sum_{i\ge L}g_i^2\int\mu(B_{A r_i}(x))^2\,d\mu(x)=0
                                      &&(A<\infty\text{ 固定}),\\
   &\lim_{m\to\infty}\limsup_{n\to\infty}
       \sup_{N-10\le i\le 4N+10,\ z}
                 g_i Q_X(h_n|_{B_{r_i}(z)})=0. &&
 \end{aligned}                                                       \tag{1}
$$
第一行由统一的三点能量尾紧得到，不要求给速度。举例说，取同一普通价格及一份满足[联合选权 (2)](rate.md)的参数 $d^*$，各轮新增费用都非负，所取极值和有界表逼近仍使各轮原表是 $d^*$ 的误差趋零的近极大列。则任取对角的反例有限尾段，先在每一份固定问题传递到相应原表，就会违反联合选权稿的无逃逸以及[活跃下的合并望远镜](../audit/compact.md)。这一步在其它价格、参数或许可下须另外核近极大性。第二行可只在 $[N/2,10N]$ 保留一笔**未截**的 $b_m\uparrow\infty$ 原质量高次费，收费从 $s_m\le N/2$ 开始。按[整球删除 (2)–(5)](first.md)在所用层的固定邻域给第二行。若只保留若干固定点上的局部上盖，不能当作这一充分条件。

## 结论与证明

在 $N\le J\le3N/2$ 的均匀层、均匀平移及按 $M_C/|\mu|$ 取胞下，对每个固定 $a>0$，
$$
                  \frac{|C|}{M_C r_C^a}\to0
                                  \qquad\text{依概率}.              \tag{2}
$$
取 $x\sim\mu/|\mu|$ 及含 $x$ 的胞 $C$。$r_C\to0$ 依概率是 (1) 第一行与[三点容量](../../20261211-scale-rigidity/capacity/continuum.md)的推论，因
$$
      M_Cr_C^2\le C\iiint_{C^3}K_X(\operatorname{diam}\{u,v,w\})
                                              \,d\mu(u)d\mu(v)d\mu(w)
$$
且这些右端之和由共同三点尾支付。与单份 $\mu$ 的极限不同，这里无须先用 $|C|/M_C\to0$。

给定 $\eta>0$，可选非增 $a_i\downarrow0$ 使除 $\limsup_m$ 概率至多 $\eta$ 的部分外，
$$
               g_i\mu(B_{A r_i}(x))\le a_i
                                     \quad(i\ge i_0).
$$
具体先在 (1) 取严格递增的一列有限尾起点，使阈值 $2^{-j}$ 时用 Markov 支付 $\eta 2^{-j}$。为对全部 $m$ 同时使用，可在每级另对有限枚例外的 $\mu_m$ 延后尾起点。各份自身的尾趋零。取 $A$ 充分大固定。于 $i_0\le i\le J$，距 $x$ 至多 $C r_J$ 的 $z$ 读半径 $r_i$ 球时，先固定 $m,J$，弱收敛给足够晚的 $\mu_n(B_{A r_i/2}(x))\le 2a_i/g_i$。由[整球删除 (3)](first.md)得 $g_i Q_X(h_n|_{B_{r_i}(z)})\le e_i$，$e_i\to0$ 只用固定正幂的 $X$ 价格。这里亦可将整球删除上界另列为前提，常数须共同。在 $J<i\le2J$ 的范围直接用 (1) 第二行。因此在例外之外从 $i_0$ 至 $2J$ 可取一个共同趋零的包络，随 $\eta$ 选定。第二行只给各轮的数列时，按各段 $[N-10,4N+10]$ 取上确界的非增包络即可。

其后按[局部体积稿 (6)–(7)](../tail/local.md)固定 $m,J$ 传递。写 $q_i^*(z)=g_iQ_X(\infty\mu|_{B_{r_i}(z)})$，$V(z)=\sum_{i=i_0}^{2J}q_i^*(z)^2$。在符合上述包络的体位置集合 $G$ 上
$$
 \begin{aligned}
    b_*(z)&\ge c_{i_0}e^{-C_2 V(z)}
                      -C_3\sum_{i>2J}q_i^*(z)^2,\\
    \int_G e^{B V(z)}\,dz&\le C_{B,\eta}\qquad(B>0\text{ 固定}).
 \end{aligned}
$$
后一常数共同，因为指数相减只用包络及共同的 $\int q_i^*(z)^2\,dz\le C(1+i)^{p_0}2^{-(3-\beta)i}$。极限中可将 $G$ 取为良点 $x$ 的所有允许体窗之并上的满体积子集，或直接按逐球上盖定义。用胞内均匀 $\rho_C$ 取 $z$，$i>2J$ 尾在该窗上的平均至多 $C(1+J)^{p_0}2^{-(3-2\beta)J}$，可略去趋零概率后使它小于 $2^{-c_4J}$。由 $T_J\le C(1+J)^{p_0}$，$r_C<2^{-c_4J}$ 的概率也趋零。

由[独删下盖 (6)](rough.md)、$V_C\le C_1M_C$ 和 $H_*\ge\epsilon b_*$，可再舍去至多 $\eta+o(1)$ 的概率，使 $b_*(z)\le C_\eta r_C$。若 $|C|>\delta M_C r_C^a$ 且 $r_C\le u$，则在保留位置对任意固定 $b>a$ 有
$$
               M_C\rho_C(z)\le
                      C_{\eta,b}\delta^{-1}u^{b-a}e^{b C_2 V(z)} .
$$
胞内窗互不交，按体积积分即得该事件概率的上极限至多 $2\eta+C_{\eta,b}'\delta^{-1}u^{b-a}$。先送 $u\downarrow0$ 再送 $\eta\downarrow0$ 即得 (2)。

## 局部剔除

若一笔或多笔物理标签合计在被测胞 $C$ 内至多 $B_C|C|$，且 $B_C\le C r_C^{-b}$ 在概率趋一的事件上成立，$b$ 固定，则该笔对 $M_C$ 的比例除以任意固定 $r_C$ 幂仍趋零。若第 $j$ 类在细于 $2J$ 的一层 $\mathcal D_{I_j}$ 逐胞有 $\sigma_j(P)\le D_j |P|$，则对任意平移的 $C$，$\sigma_j(C)\le C D_j|C|$，取所有相交的小胞即可。因此可用 $\sum D_j$ 作 $B_C$。当 $\sum D_j$ 仅以某个可能远小于 $r_C$ 的预选 $d_m$ 的负幂上盖时，(2) 本身不提供所需速度。本稿没有把只在收费目的地的密度上盖当成物理上盖。
