# 丢失的二次矩与物理腿单独的推进

Lacia。采用题定三维最近邻临界零场自由态的一列实际磁切线 $X_i\to X$。使用 07 [局部正规表示 (1)][local]、05 [任一非零时空方向的不变态 (1)][invariant]、[局域纵荷 (1)–(5)](local.md)和[读数与真长度 (1)](../horizon/true.md)、08 [抛物线紧性 (1)–(5)][tight]、t16x [楔对偶与菱形 (1)–(5)][wedge]、02 [逐切线的二阶矩识别 (1)][orbit]、[薄条 (1)][slab]和 08 [剖面代数 (1)–(2)][profile]及各自上游候选前提。只用原网与目标网的楔对偶，未假设整个超积表示有楔对偶。

## 压缩

取能量紧超积 $\mathcal L$，光向坐标 $2du\,dv-dy^2$，相应动量 $a,b,k$。$\mathcal P$ 是 $Q_i=b_i(Y_i^2+\Lambda_i^2)$ 上端谱紧的闭空间，$Q$ 为在其上的自伴极限。取[横向二次矩余量](hidden.md#余量)
$$
        D=Q-\sigma(y^2)=\lim_{m\to\infty}Q_m,\qquad
     Q_m=\lim_\omega H_{i,g_m},\qquad g_m(y)=(|y|-m)_+^2 .
$$
$H_{i,g}$ 为原网整条光线上的剖面荷。各自伴极限在 $\mathcal P$ 上按有界连续演算读。这里 $\sigma$ 是有限横窗的可见测度。以 $b^0$ 表[局域荷稿 (2)](local.md#分解)的 $Q^0$，即固定轴的局域纵动量。取
$$
   \mathcal K=\mathcal P\cap\ker b^0,\qquad D_s=D|_{\mathcal K},\qquad
   J:\mathcal H_X\otimes\mathcal K\longrightarrow\mathcal P,\qquad
       J(A\Omega_X\otimes v)=\pi(A)v .
$$
$\pi$ 是 07 的局部正规表示。本页的 $\mathcal K$ 包括真空及一切保留 $\mathcal P$ 的零局域纵动量旁观波。其总纵动量 $b_s=b|_{\mathcal K}$ 允许严格正，$k_s=k|_{\mathcal K}$ 也可非零。在 $b_s=0$ 上有 $D_s=Q|_{\mathcal K\cap\ker b}$。$J$ 是等距，像是 $\mathcal P$ 与全局真空中心支撑的交。

以 $B_X$ 为物理腿的纵向推进生成元，$e^{isB_X}$ 对应 $u\mapsto e^{-s}u,\ v\mapsto e^sv$。主要结论是每个有界 Borel 函数 $h$ 满足
$$
  \boxed{\quad
      J^*h(D)J\ \text{与}\ B_X\otimes1,\ b_X\otimes1,\ k_X\otimes1+1\otimes k_s
                  \ \text{分别强对易} .
          \quad}                                                     \tag{1}
$$
这是物理腿单独推进的对易性，未要求旁观列有共同的推进连续模，也不用[单环](../disk/ring.md)的尺度。

## 局域纵荷

由[局域荷稿 (1)–(2)](local.md#分解)，$b^0$ 与全部平移强对易，$0\le b^0\le b$，其酉群在 $\mathfrak B=\pi(\mathfrak A_X)''$ 中并实现原纵平移的共轭作用。它也约化 $\mathcal P$，在其上与 $Q,D$ 强对易。

验证后一句。在 $b$ 的正紧带中，先对紧横窗 $g$ 取[局域荷稿 (4)](local.md#先固定长度再撤去窗)的 $H^0_g$。用该稿 (5) 作有限个矩阵元的对角选择，给定的配对均由某一共同增长尺度的纵窗读数实现。按[真长度 (1)](../horizon/true.md#结论)和[两端 (4)](../horizon/ends.md#与全部有限横荷对易)，该读数与原列 $Q_i$ 的紧支连续演算及有限横荷对易。选择的矩阵元可包括任一固定测试和被这两个有界算子作用后的测试，因而 $H^0_g$ 也与二者对易。紧横窗取近似单位，得到 $b^0$ 的同样结论。由真 $Q_i$ 的紧窗递增至 $\mathcal P$ 的投影，得所需约化及与 $Q$ 的强对易。$D$ 由 $Q$ 和有限横荷构成，故同样成立。在 $b=0$ 上 $b^0=0$，而 $\mathcal P,Q$ 及有限横荷均约化该带。穷尽正紧带即得断言。

## 物理腿与菱形提升

先在 $\mathcal L$ 中取 $\mathcal K_0=\ker b^0$。由 $b^0$ 的共轭作用，每个 $\mathcal K_0$ 向量的局域态沿原纵平移不变。先按物理能量截断，应用 [05 不变态定理][invariant]，再撤带并极化，则任意局域元 $A$ 满足
$$
       \langle v,\pi(A)w\rangle
          =\langle\Omega_X,A\Omega_X\rangle\langle v,w\rangle
                     \qquad(v,w\in\mathcal K_0).
$$
这给出整个 $\mathcal K_0$ 上相同公式的等距 $J_0$ 及 $\pi(A)J_0=J_0(A\otimes1)$。其像恰是全局[真空中心支撑][vacuum]。确实每一归一化 $v$ 给一份真空副本。反过来，在整个真空中心支撑上 $\mathfrak B$ 是真空表示的重数放大，$e^{it b^0}$ 在其中，故也按同一重数放大。原真空副本上 $b^0$ 为 $b_X$，因为实现纵平移且固定真空，后者由 $b^0\le b$ 得到。于是每份真空向量都在 $\mathcal K_0$，并且 $b^0J_0=J_0(b_X\otimes1)$。

由 [08 二次剖面紧性][tight]，$\mathcal P$ 的投影与原列实时间磁指数酉的作用对易，在 $\mathcal K_0$ 上为到 $\mathcal K$ 的投影。真空上的这些磁词稠密，因此它在 $J_0$ 像上就是旁观因子投影，限制后得到 $J$。这里不要求 $\pi(A)$ 对任意增广局域元都在整个 $\mathcal L$ 上保持 $\mathcal P$。由平移协变性，$J$ 交织三种物理平移，生成元在两腿上分别取物理与旁观的张量和。$b_s=0$ 时 $D_s=Q|_{\mathcal K\cap\ker b}$，由 $0\le\sigma(g)\le\|g\|_\infty b$ 对所有非负有限横窗成立即得。

以下取增广网，写 $\mathcal M(O)$ 为各紧含菱形的楔交代数在 $O$ 内生成的代数。原网与目标网分别用下标 $i,X$。由 [t16x 楔交 (4)–(5)][wedge]及 [08 增广网 (1)][net]，$\mathcal M_X(W)$ 正是磁楔代数，而在一枚菱形内 $\mathcal M_X$ 正是圆盘代数经 Poincaré 变换的像。特别地，若一枚局域元的支撑在固定小菱形内，且允许将小菱形稍微放大，则它有一致有界、保持共同支撑的原网提升，其作用及伴随作用在 $\mathcal L$ 上为 $\pi(A)$ 及 $\pi(A)^*$。对标准圆盘这就是 [07 局域提升][local]。一般菱形先把圆盘提升再作固定 Poincaré 变换。该变换把有界能带送到共同有界能带，保持强收敛类，提升的唯一性给出所需作用。对有限多枚这样的元的和、积及伴随，只在每一枚支撑上分别作提升。

## 两份薄条

令 $W_+=\{u<0<v\}$，$W_-=\{v<0<u\}$。固定实 $t$，取 $d>0$ 使 $2|t|d<1$。用 $\mathcal A_\pm(d)$ 表 $W_\pm\cap\{|u|<d\}$ 内紧含菱形的增广元生成的含单位星代数。由 [02 薄条 (1)][slab]取 $g=0$、该稿的曲率参数 $d=0$、$c=1/(2d)$，以及 [02 逐切线识别 (1)][orbit]，有
$$
                 \mathcal A_\pm(d)''=\mathcal M_X(W_\pm).           \tag{2}
$$
负侧由反射。薄条中每一枚严格内含的菱形在其开邻域内可略放大，因此上节约定的提升足够得到 (2)。

对 $A\in\mathcal A_+(d)$ 的提升 $A_i$，取 $V_{i,m}=e^{itH_{i,g_m}}$。当 $m$ 充分大时，
$$
     V_{i,m} A_i V_{i,m}^*\in\mathcal M_i(W_+).                    \tag{3}
$$
确实对紧含于正侧薄条的支撑，$u<0$ 且 $v>0$ 有严格余量，$|y|$ 有上盖。令 $m$ 大过该上盖并留余量，则对任意 $z$，
$$
      v+\frac{(y-z)^2}{-2u}> |t| (|z|-m)_+^2 .
$$
该不等式在支撑的小邻域内保持，因 $1/(2|u|)>|t|$。即此支撑在 $W_{|t|g_m}$ 内。由[剖面代数 (2)][profile]，共轭后在 $W_{(|t|+t)g_m}\subset W_+$ 的代数内。各生成元分别成立即给 (3)。同理对 $A\in\mathcal A_-(d)$ 有负侧的 (3)，可用楔反射并将 $t$ 换号。关键是固定的两条薄条对两种参数符号都可用。

## 在两槽压缩共轭

记 $V=e^{itD}$ 在 $\mathcal P$ 上作用，写
$$
             T_t(A)=(V^*J)^*\pi(A)(V^*J).
$$
这里 $V^*J$ 取值于 $\mathcal L$，故不涉及 $V$ 在 $\mathcal P^\perp$ 上的定义。若 $A\in\mathcal A_+(d)$，则
$$
             [T_t(A),C\otimes1]=0
                     \qquad (C\in\mathcal M_X(W_-)) .               \tag{4}
$$
先取 $C\in\mathcal A_-(d)$ 的提升 $C_i$，由 (3) 和楔对偶，$V_{i,m} A_i V_{i,m}^*$ 与 $C_i$ 对易。两槽取 $J\xi,J\eta$ 的代表，把两侧的 $V_{i,m}^*$ 分别作用在对应的外槽 $J\xi,J\eta,C_iJ\eta$ 或 $C_i^*J\xi$。这四种外槽的超积向量都在 $\mathcal P$，后两种是 $J(C\otimes1)\eta$ 或 $J(C^*\otimes1)\xi$。对固定 $m$，逐项酉在 $\mathcal P$ 上给 $e^{-itQ_m}$，参见[余量稿](hidden.md#速度和磁点)。具体可先用真 $Q$ 的紧窗截输入，$H_{i,g_m}\le Q_i$ 且二者强对易，故在该窗上只需 $H_{i,g_m}$ 的紧支连续演算，图上盖保证能量紧性。再撤真 $Q$ 窗。于是先取超积极限，后令 $m\to\infty$，得到 (4) 在上述星代数上成立。再由 (2) 得全式。同理两侧互换亦成立。

## Tomita 图

令
$$
 \begin{aligned}
       L(t)&=J^*VJ(1\otimes e^{-itD_s}),\\
       L_{v,w}(t)&=(1\otimes\langle v|)L(t)(1\otimes|w\rangle),
                          \qquad v,w\in\mathcal K.
 \end{aligned}
$$
对 $A\in\mathcal A_\pm(d)$，由 (4) 及目标网的楔对偶，$T_t(A)_{v,w}$ 属于 $\mathcal M_X(W_\pm)$。因 $J(\Omega_X\otimes w)=w$ 且 $V^*w=e^{-itD_s}w$，有
$$
  \begin{aligned}
          T_t(A)_{v,w}\Omega_X&=L_{v,w}(t) A\Omega_X,\\
          T_t(A)_{v,w}^*\Omega_X&=L_{w,v}(t) A^*\Omega_X .
  \end{aligned}
$$
记两楔的 Tomita 算子为 $S_\pm$。由 (2) 及 Kaplansky 强星稠密性，$\mathcal A_\pm(d)\Omega_X$ 是 $S_\pm$ 的图核。确实楔代数中的任意 $A$ 有范数有界的逼近网使 $A\Omega_X,A^*\Omega_X$ 同时被逼近，再用 Tomita 算子的闭包定义即可。故由闭图及 $L_{v,w}$ 的有界性，
$$
 \boxed{\quad S_\pm L_{v,w}(t)\xi=L_{w,v}(t)S_\pm\xi
                      \quad (\xi\in\operatorname{Dom}S_\pm).
         \quad}                                                      \tag{5}
$$
左式包含定义域的保持。于是 $L_{v,w}(t)$ 保持 $S_-S_+$ 的域且与其在域上交换。由 [t16x 楔模公式][wedge]，$S_-S_+=\Delta_+=e^{-2\pi B_X}$。在其预解式上交换，得到与实际物理推进群强对易。因 $v,w$ 任意，$L(t)$ 与 $B_X\otimes1$ 强对易，右乘旁观因子 $1\otimes e^{itD_s}$ 还原 $J^*VJ$。由所有实 $t$ 的矩阵元作 Fourier 唯一性即给 (1) 的第一项。

最后 $D$ 与纵动量 $b$ 强对易。对固定横平移 $l$，$g_m(y-l)-g_m(y)$ 在 $|y|\le m-|l|$ 为零，其余处的绝对值至多 $C_l y^2/(m-|l|)$，$m>2|l|+1$。故取 $Q$ 谱紧带传递后送 $m\to\infty$，$D$ 也与 $k$ 强对易。$J$ 交织两类平移，故 (1) 中可取横向总动量，纵向则直接取 $b^0$ 得到物理腿单独的 $b_X$。两类总平移限制到 $\mathcal K$ 时均与 $D_s$ 强对易。

[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md#共同有界区域的提升
[invariant]: ../../20261211-ising-c4-05/sector/invariant.md
[vacuum]: ../../20261211-ising-c4-07-radial-comparison/massless/singular.md#中心支撑
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[slab]: ../../20261211-ising-c4-02-entropy/review/slab.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[net]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#增广实空间
