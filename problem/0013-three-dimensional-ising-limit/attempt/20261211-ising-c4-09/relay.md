# 两种远端响应配平后的零场正键图

本端 ising-c4-09。依[原站 (1)–(7)](bias/station.md)、[正实源 (1)–(7)](bias/positive.md)、[三标正表 (4)–(6)](bias/color.md)、[一枚硬接站 (6)](bias/anchor.md)与其所引候选输入。另用 t13t [双流删根](../20261211-conformal-locality/choice/magnetic/delete.md)、[反号单流](../20261211-conformal-locality/choice/magnetic/delete.md)和 t13s [镜奇首项 (2)](../20261211-tangent-uniqueness/defect/mirror-rank.md)。下文辅助图始终零场，全部新增键严格为正。没有对任意格上的正键图假定几何对称性。本页将 C 化为这些图上的一个单侧界，尚未证该界。

## 四个原格读数

在题定原格上取两份独立自旋 $\sigma,\tau$，写 $D_x=\sigma_x-\tau_x$，$\Pi=\{x_3=0\}$，$T_x=(\sigma_{x+e_3}-\sigma_{x-e_3})/2$。第二层已相对原站稿翻号，故后面出现的是**差**自旋。令 $G_y=E[\sigma_0\sigma_y]$，$\ell_-=\ell_\sigma E_\tau-\ell_\tau E_\sigma$，即插入 $D_o/G_o$ 并使面站 $o$ 送远。$\mathcal D$ 是在第一层插入 $\sigma_{le_3}/E[T_0\sigma_{le_3}]$ 后令 $l\to\infty$，第二层取普通期望。对光滑、两层交换偶、同时翻号偶且只读有限面站的权 $F$ 写
$$
 \begin{aligned}
       O(F)&=E F,\qquad
       M(F)=\tfrac12\ell_-(D_0 F),\qquad
       N(F)=\mathcal D(T_0 F),\\
       L(F)&=\sum_{x\in\Pi}|x|^2 T_0T_x\,\partial_{\sigma_x} F,
                   \qquad B(F)=-\tfrac12\ell_-\big(L(F)\big).
 \end{aligned}                                                       \tag{1}
$$
一律使用所声明的实变量表达式。对由增加面内键及面上辅助站而得的权，先用指数式，再对辅助站求和。常数归一化不求导。于是若 $F$ 是这些键的 Boltzmann 权，$O(F)$ 是相对配分，$M(F)/O(F),N(F)/O(F)$ 是增加正键后两种远端二点比分别除以原图的对应量。另有
$$
    \frac{B(F)}{O(F)}
       =-\frac12\lim_{o\to\infty}
           \frac{\left\langle D_o\sum_x |x|^2T_0T_x
                        \sum_{v:\,xv\ {\rm 新增}} J_{xv}s_v
                       \right\rangle_F}{G_o}.
$$
$x$ 在第一层，$s_v$ 是所连站的自旋，$\langle\cdot\rangle_F$ 取未积掉辅助站的图。每张固定图总是先送远端。故这个最终读数不需要在给出的自旋表上挑插值。

## 外环的附加站

固定实现一条实际切线 $X$ 的整数半径列，采用轴距一二点为一的单位。给定光滑、非负、非零紧支面窗 $h$，支撑与原点分离。令 $g_R=\sqrt{G_{Re_1}}$，$a_x=h(x/R)/(R^2g_R)$，$Z_R=E e^{\sum a_x\sigma_x}$。在两层之间加一枚自由自旋，同等地以 $a_x$ 连到 $\sigma_x,\tau_x$。略去相对配分中的常数，将这一组权写成
$$
              A_R=Z_R^{-2}\cosh\left(\sum_x a_x(\sigma_x+\tau_x)\right).
$$
记 $b=b_h,\ n=n_h,\ q=n-b,\ u=u_h$，四个数的定义见[正实源 (1)](bias/positive.md)。沿实现列，固定内权 $F$，有
$$
  \begin{aligned}
      O(A_RF)&\to O(F),&
      N(A_RF)&\to nN(F),\\
      M(A_RF)&\to bM(F),&
      B(A_RF)&\to bB(F)+uN(F).
  \end{aligned}                                                       \tag{2}
$$
这就是[原站 (3)](bias/station.md)在第二层翻号后的实指数版本。说明 $F$ 无须只读差或和。固定 $D_0 F$ 的普通首项是 $M(F)D_0$，因为它交换奇、同时翻号奇。固定 $T_0F$ 的镜奇首项是 $N(F)T_0$，因第一层镜奇的翻号偶项只保留更小的热项。内微分项的首项只需读 $\ell_-(L(F))$，因 $A_R$ 交换偶，远端插入只读交换奇部。外微分项沿用原站稿的去碰撞估计即可。单环值由[正实源 (4)](bias/positive.md)的第一行给出。

此处 $n>0$，因为单流删除后的指数均值至少一。$b>0$ 由双流零场删根式的截断二点比至少为 $Z_R^{-2}$，而 $Z_R$ 有有限正极限。$q>0$ 用[三标正表 (6)](bias/color.md)。这些下盖可依赖 $h$。

## 每层各加一束长键

另固定一条实现实际切线 $Y$ 的整数列和 $r>0$。按该列取 $y=\lfloor rL\rfloor e_1$。固定任意 $\eta>0$。在每一层内，从 $y$ 到 $z_j=jP e_2$，$1\le j\le m$，各加一条键
$$
      t=\frac{\eta}{mG_y}<1,\qquad J=\operatorname{arctanh}t .
$$
取 $m$ 足够大总能做到。令
$$
 C_{y,m,P}=\prod_{j=1}^m
       \frac{\exp\big(J(\sigma_y\sigma_{z_j}+\tau_y\tau_{z_j})\big)}
                          {(\cosh J)^2}.
$$
$P$ 先趋于无穷，随后 $m$ 趋于无穷，最后才让 $L$ 在所选列中趋于无穷。固定内权 $F$，令 $\alpha=-rK'_Y(r)/(2K_Y(r))$。则有
$$
  \boxed{\begin{aligned}
       O(C_{y,m,P} F)&\to O(F),&
       N(C_{y,m,P} F)&\to N(F),\\
       M(C_{y,m,P} F)&\to (1+\eta)M(F),&
       B(C_{y,m,P} F)&\to(1+\eta) B(F)-\eta\alpha N(F).
  \end{aligned}}                                                       \tag{3}
$$
这里每条长键弱到零，$C$ 在原图的二次均值中趋于一，仍留下非平凡矩阵。确实固定 $y,m$ 先送 $P$ 时，所有末站成为独立公平符号，与固定记录独立。$E C^2\to(1+t^2)^{2m}$，再送 $m$ 就到一。

### 先固定长键数

在自旋值上，权是各边 $1+t\sigma_y\sigma_{z_j}$ 及另一层同类因子的乘积。以下极限始终按层内展开，$F$ 及任一固定微分均为有限站函数，故在自旋值上允许有限单项式展开。

1. 对 $O$，出现末站的项都趋零。对 $N$，改用另一枚反号腿表示极远站，按单流删除，面站仍在随机删图上。任何一枚末站都须在同层配到别的末站或固定站，故也趋零。上述配对都可用完整图 Wick 上盖，先送 $N$ 所用的远站也无妨。
2. 对任意固定两层读数 $H$，给它乘上一枚 $\sigma_{z_j}$ 或 $\tau_{z_j}$ 后取 $\ell_-$，极限分别为 $E H,-E H$。例如第一项可将极远站与 $z_j$ 配对，其余取均值。对同层偶单项式，GKS 给这一配对的下盖，上盖由把极远站配向其它固定站的余项控制。具体地，用单腿 Lebowitz 界 $\langle\sigma_o\sigma_z W\rangle\le G(o,z)\langle W\rangle+\sum_{v\in W}G(o,v)\langle\sigma_z W_{\setminus v}\rangle$。先除 $G_o$ 送 $o$，余项中的 $z$ 仍须配到固定站，趋于零。其它奇偶情形按独立性及相同 Wick 界。若出现两枚以上不同的末站标记（层名计入标记），至多一枚能配极远站，余下至少一枚必付趋零的二点。
3. 因而有
$$
       \lim_P\ell_-(H C_{y,m,P})
         =\ell_-(H)+mt E[D_y H].                                   \tag{4}
$$
特别取 $H=D_0 F/2$ 或 $H=-L(F)/2$，即分别处理 $M$ 和 $B$ 中微分落到 $F$ 的全部项。

### 微分新增的键

在 $z_j$ 端求导得到 $J\sigma_y C_{y,m,P}$。乘上 $|z_j|^2 T_0 T_{z_j}F$ 再取 $\ell_-$，对固定 $y,m$ 该项趋零。确实单流删除抽出 $E[T_0T_{z_j}]=O(g_{|z_j|}^2/|z_j|^2)$。剩下有限的面站单项式，除极远站二点后用 Wick 上盖只付固定常数。极远站总先送远，配到任一面站时其二点比都趋一。

在 $y$ 端求导得到 $J\sum_j\sigma_{z_j} C_{y,m,P}$。对任意固定 $H$ 有
$$
   \lim_P\ell_-\!\left[H J\sum_j\sigma_{z_j} C_{y,m,P}\right]
     =mJ\big[(1-t^2)E H+t\ell_-(\sigma_y H)
                          + mt^2 E[\sigma_y D_y H]\big].           \tag{5}
$$
核对一枚 $j$，把 $\sigma_{z_j}(1+t\sigma_y\sigma_{z_j})$ 写成 $\sigma_{z_j}+t\sigma_y$。第一项要求其余末端均不出现，给 $EH$。第二项用 (4)，其中第一层可用的末端少一枚，故再减 $t^2 E H$。这也说明为何求导时不能直接先把权换成自旋取值上的多重仿射式。

送 $m\to\infty$ 后 (5) 等于 $\eta E H/G_y$。取 $H=|y|^2 T_0 T_y F$，合并 (4)，得到
$$
   \lim_m\lim_P B(C_{y,m,P}F)=B(F)
          -\frac{\eta}{2G_y} E[D_y L(F)]
          -\frac{\eta |y|^2}{2G_y} E[T_0 T_y F] .                   \tag{6}
$$
再送 $y$。第二项趋于 $\eta B(F)$，由普通磁首项。最后一项除去 $E[T_0T_y]$ 后的比值趋于 $N(F)$，由[镜奇首项 (2)](../20261211-tangent-uniqueness/defect/mirror-rank.md)，其中 $T_y$ 先在固定倍径壳上投影到 $O(g_{|y|}/|y|)$，足以在两腿都取一格时保留相对精度。[硬接站 (6) 后](bias/anchor.md)给 $|y|^2E[T_0T_y]/(2G_y)\to\alpha$。$M$ 的极限同理由 (4) 和普通首项。得证 (3)。

## 成对重复

一组由内侧的长键束及外侧的自由站组成。由大向小为 $R,P,L$，先取 $R$ 极限，再按 (3) 取 $P,m,L$。同样的组按此顺序从外向内依次取极限，共 $d$ 组。每次可使本组的全部站到原点的最小距离超过已固定的内组最大距离的任意大倍数。让 $\mathsf M_d,\mathsf N_d,\mathsf B_d$ 为全部新增键图的 $M/O,N/O,B/O$ 在上述次序的极限。固定内组后，取外组各个极限时其归一配分均趋原内组配分，故 (2) 及 (3) 给
$$
 \begin{pmatrix}\mathsf B_d\\\mathsf N_d\end{pmatrix}
       =\begin{pmatrix}b&u\\0&n\end{pmatrix}
        \begin{pmatrix}1+\eta&-\eta\alpha\\0&1\end{pmatrix}
          \begin{pmatrix}\mathsf B_{d-1}\\\mathsf N_{d-1}\end{pmatrix},
 \qquad
          \mathsf M_d=b(1+\eta)\mathsf M_{d-1} .
$$
初值 $\mathsf M_0=\mathsf N_0=1,\ \mathsf B_0=0$。取 $\eta=q/b>0$，有
$$
  \boxed{\qquad
   \mathsf M_d=\mathsf N_d=n^d,\qquad
            \frac{\mathsf B_d}{\mathsf N_d}=
                       \frac{d}{n}\,(u-\alpha q).
       \qquad}                                                      \tag{7}
$$
例如可以只要求用于取极限的实际图上 $|M/N-1|<1/d$，不要求在任何实际有限配置处恰好取等。反过来还可完全省去 $\eta$ 的定义，允许任意固定 $\eta>0$ 并要求两种二点比在单组的极限相同。

因此有如下判据，对全部 $X,h,Y,r$ 使用配平参数 $\eta=q/b$。
$$
  \boxed{\quad
    \mathrm C\quad\Longleftrightarrow\quad
           \liminf_{d\to\infty}\frac{\mathsf B_d}{d\mathsf N_d}\ge0 .
     \quad}                                                         \tag{8}
$$
只用同一条实现列 $Y=X$ 即可。亦可把下极限及非负同时改为上极限及非正。若 C 成立，伸缩维数 $\Delta$ 相同，逐腿式给 $u=\Delta q$，且 $\alpha=\Delta$。反向 (7) 给 $u_h\ge\alpha_X(r)q_h$，即[正实源 (6)](bias/positive.md)的反向。先用一枚趋于点的极弱窗得到每条切线的二点幂，再对所有正窗用伸缩单调量及首次退出，即得完整 C。这里沿用该稿的上游链，不单以二点恢复全律。

## 两部分的符号

把 $B$ 按导数落到共用的自由站键或层内的长键分成 $\mathsf B^{\rm 共},\mathsf B^{\rm 内}$。在上述极限中
$$
    \mathsf B^{\rm 共}_d=d n^{d-1}u,\qquad
    \mathsf B^{\rm 内}_d=-d n^{d-1}\alpha q .                        \tag{9}
$$
这是 (2)、(3) 分别保留内微分和外微分的计算。对于共用站，甚至在各固定有限配置下已有非负性。用 $T_0T_x$ 抽出第一层的反号单流，保留面内全部键，只在第一层弱化原图的键。删去的站先补成独立公平自旋。给定逐站乘积 $\zeta_i=\sigma_i\tau_i$ 后，用第二层符号为自由坐标。全部原键及层内长键的合成强度非负，共用站与这份符号的强度为 $a_i(1+\zeta_i)\ge0$。而 $D_o=(\zeta_o-1)\tau_o$。故 $D_o$ 与共用站的二点非正，乘回 (1) 中负号得到断言。

层内长键项的符号不由同一条件化逐项给出。即便直接取 (9) 的两个符号，它们各自除 $\mathsf N_d$ 仍与 $d$ 同阶。所需的是在两种远端二点已经配平时对它们的**差**给单向控制。本页没有得到 (8) 的非负性。
