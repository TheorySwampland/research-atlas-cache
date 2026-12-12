# 非可加树权和端点附近的两套消息

**ising-05，Lacia，条件证明。** 沿用[端点复原 (1)–(5)](restore.md)。本页给 01 端[确定切分 (1)–(10)](../../20261211-c4-01-dilation-order/rank/forest.md)在本处所需的改动。每个胞都可用自己的 $\mu_C$，不把 $q_C$ 认作可加质量，也不要求沿每条路径有统一平方和。

## 在根壁附近求和

沿用 01 的 $s(A,D)=r_D+d(D,\partial A)$、$R(A,D)=g(s(A,D))/g_D$ 和 $K_j(A,D)=R(A,D)^j(r_D/s(A,D))^\gamma$，只在 $D\preceq A$ 时非零，$\gamma>0$ 取该稿允许的固定小数。以下 $H,b$ 均用[复原稿](restore.md)中的极限量。对某代以下的全部 $A$ 有
$$
 \begin{aligned}
       &b_A\lesssim H_A\lesssim\epsilon,\qquad
                         H_{A_1}+H_{A_2}\lesssim H_A,\\
       &(K_j H^j)_A\lesssim H_A^j\quad(j=1,2),\qquad
                         (R H^3)_A\lesssim\epsilon^2 H_A,\\
       &\sum_{D\in\mathcal D}R(A,D)b_D\lesssim H_A
          \quad(\mathcal D\text{ 为 }A\text{ 下的任一反链}).
 \end{aligned}                                                      \tag{1}
$$
这里 $A_1,A_2$ 为儿子，矩阵求和遍历所有后代含自己。首式取自 (2) 及选壁条件，具体核对如下。

一张新面来自节点 $E$，其在后代 $D$ 的费用至多
$$
     (r_D/r_E)^a h_{E,D},\qquad
        h_{E,D}=\int_D g(d(x,S_E))(r_E/d(x,S_E))^a\,d\mu_E(x).
$$
这用 $\mu_D\le\mu_E|_D$。同代 $h_{E,D}$ 的和至多 $C_0 b_E$。在以 $A$ 为根的局部估计中，原来 $A$ 的各面同理共用 $C H_A$。一代只多一张新面，首行的儿子式成立。由[复原条件 (2)](restore.md)，从某代起 $b_E\le\epsilon$。沿链三代缩短一个固定比例，故深处继承的各面贡献按代差几何衰减。此前有限代产生的全部面及根外壁，在足够深处合计亦至多 $\epsilon$。因此在某个固定粗代以下 $H_A\lesssim\epsilon$。

把 $H_D^j$ 展为各面贡献的 $j$ 次幂之和乘固定常数。对 $D\preceq E\preceq A$ 有
$$
     R(A,D)\lesssim R(A,E),\qquad
         r_D/s(A,D)\lesssim r_E/s(A,E).
$$
故先按 $D$ 离 $E$ 的代差作几何求和，(1) 第二行只余估计 $(K_j b^j)_A$ 和 $(R b^3)_A$，原壁另付 $C H_A^j$ 和 $C H_A^3$。$K_1 b$ 项由以下逐点和及 $\mu_D(D)\le\mu_A(D)$ 支付，
$$
      \sum_{D\ni x,\ D\preceq A}
              g(s(A,D))(r_D/s(A,D))^\gamma\lesssim g(d_A(x)).
$$
在 $r_D\gtrsim d_A(x)$ 时用滑动下幂，其余用 $\gamma$。再用 $g(s(A,D))q_D\lesssim H_A$ 得 $K_2 b^2$ 项。反链式同样由不交性得出。

对 $R b^3$，将所有后代分成两类。

* 若 $d(D,\partial A)\le r_D$，则 $R(A,D)b_D^3\lesssim\epsilon^2 g_D\mu_A(D)$。对每个固定 $x$，这些含 $x$ 的盒都有 $r_D\ge d_A(x)/2$，故 $g_D$ 的和至多 $C g(d_A(x))$。
* 其余后代按首次 $d(I,\partial A)>r_I$ 的祖先 $I$ 分组，$I$ 可以是自身。这些 $I$ 构成反链，由父盒未满足该条件及一代缩短不超过三倍，$d_A(x)\asymp r_I$ 对 $x\in I$ 成立。该组 $s(A,D)\asymp r_I$，合计费用至多
  $$
        Cg_I\sum_{D\preceq I}g_D^2 q_D^3
                  \le C\epsilon^2 g_I q_I .
  $$
  对 $I$ 求和由 $\mu_A$ 的壁距积分支付。

这证明 (1)，只在第二类用整份子树预算。特别地，对固定 $A$，
$$
         \sum_{D\in\mathcal D_k,\ D\preceq A}R(A,D)b_D^3
                           \longrightarrow0 .                      \tag{2}
$$
这是无穷级数的尾，允许末层最大 $b_D$ 不趋零。

## 真实与重铺的叶

固定 $T=100$。将上述粗代盒作为有限份根 $A$，以下截在 $\mathcal D_k$。取任一 $0\le u\le v_i$，令 $u_D=u\mathbf1_D$，$p_{i,D}=J_i(u_D)$。对 $0\le t\le1$，将 $u_D$ 沿射线乘 $s_D(t)\in[0,1]$，使磁荷恰为 $t p_{i,D}$。非零源时逆存在、唯一、递增，用[磁荷的正分式](../../20261211-conformal-locality/choice/magnetic/odd.md)。等于零时取零源。参照叶取 $t p_{i,D}\varphi_D$，可在 $|t|\le T$ 使用。记两套叶给壁的归一指数为 $1+E_D+i_{\mathbb C} O_D$，奇偶部分按翻号分，$\mathfrak l$ 为远端磁泛函除原格磁单位。在对应参数域上，
$$
 \begin{aligned}
       &\|O_D\|\le C_T H_D,\qquad \|E_D\|\le C_T H_D^2,\\
       &|\mathfrak l(O_D)-t p_{i,D}|\le C_T b_D^2 q_D .
 \end{aligned}                                                      \tag{3}
$$
上式及下文的不等式先按**逐表原格极限上盖**，再按**固定 $k$、$i\to\infty$ 的上极限**理解，故第二行是把差的模取上极限。每次允许任意选择 $u=u_i$。

* 真叶在 $t=1$ 的任意壁费由 $H_{i,D}$ 支付，因换成子窗使该盒的均分磁荷测度变小。由[壁距传递](../zero/limit.md)和[任意壁 (10)](../zero/wall.md)得第一行，第二行在取原格极限后差为零。参数为实数，从零到一均为子窗，固定表上可一致传递。取格时去掉所有选定壁上的源，含靠壁的窄条格胞。固定 $k,i,u$ 后才沿原格取限。
* 参照叶的平滑密度与本胞同尺度。其零场自旋读数的 $p$ 次范数至多 $C\sqrt p\,g_i(r_D)p_{i,D}$，$p\ge2$。任一给壁图样下亦然，使用[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)，必要时在定义中将中心小立方统一缩小一个固定倍。故在固定盘内叶配分离一的距离至多 $C_T b_D^2$，归一的奇偶部由幂级数得第一行。远端奇部的线性项为 $t p_{i,D}$，余项用局部磁泛函的一次范数上盖 $C/g_D$ 即得第二行。这里 $g_i(r_D)\to g_D$ 且 $\limsup_i p_{i,D}\le q_D$，按 (1) 只须取 $\epsilon$ 充分小。

(3) 的极限约定不产生零质量例外。若 $q_D=0$，则 $H_D=0$，连同全部后代，(3) 的上极限均为零。对有限树上的乘法、投影及分母带严格余量的除法，先按通常范数不等式处理，再逐式取上极限。特别是分母与一的距离在上极限若小于 $1/2$，则固定树上充分晚的 $i$ 及每张表充分晚的格已有余量。以下仅对取过上极限的量除以非零 $H_C$。不在 $p_{i,D}$、$q_D$ 或 $\mu_D$ 中人为补质量。

## 内部估计和比较

把叶权沿树相乘并逐胞除以零场均值后投影到父壁。按[确定树 (8)–(10)](../../20261211-c4-01-dilation-order/rank/forest.md#递推及其稳定性)，每棵粗树有
$$
       \|O_C\|\lesssim_T H_C,\qquad
       \|E_C\|\lesssim_T H_C^2 .                                  \tag{4}
$$
逐次合并分母离一小于 $1/2$。核对递推，叶奇部远端项用反链式和 (3)，误差用 $K_1 H$。在儿子已按 $A_o H,A_e H^2$ 控制时，奇部合并减线性投影余项的范数至多 $C(A_o,A_e)H_C^3$，偶部至多 $C(1+A_o^2)H_C^2$，后者先要求 $A_e^2\sup H^2$ 小。对所有内部奇部余项用 $R H^3$，偶部用 $K_2 H^2$，(1) 遂容许依次选定 $A_o,A_e$，再选小 $\epsilon$。这套估计对参照族在 $|t|\le T$ 成立。每一固定有限树的所有叶配分和合并分母有正下界，有限个因子相乘后仍有正下界，故粗盒参照配分在该盘内无零。取 $i$ 的门槛可以依赖 $k$。

对实 $0\le t\le1$ 比较两族，在每枚固定粗盒 $A$ 有
$$
     \lim_{k\to\infty}\limsup_{i\to\infty}
       \sup_{u\le v_i,\,0\le t\le1}
       \big(\|\Delta O_A\|+\|\Delta E_A\|\big)=0 .                 \tag{5}
$$
范数仍先在固定试验上取原格极限上盖。确实，叶奇部的远腿差由 (3) 及 (2) 付清，两个主项都用 $t p_{i,D}$，它可以随 $i,u$ 变动。叶的投影余项按 $K_1H,K_2H^2$ 的无穷级数去尾。内部按[确定树 (10)](../../20261211-c4-01-dilation-order/rank/forest.md)逐项相减，奇部非线性项仍含 $H_C^3$，偶部中乘偶差的非线性项含 $H_C^4$。令 $a_*,e_*$ 分别为各固定节点上奇差除以 $H_C$、偶差除以 $H_C^2$ 后先取上述两重上极限再取节点上确界，零分母处两者置零。由 (4) 二者有限。内部各项按 (1) 有可和支配，故可先截有限代取限再去尾，得
$$
         a_*\le C_T \epsilon^2(a_*+e_*),\qquad
         e_*\le C_T(a_*+\epsilon^2 e_*).
$$
再缩小 $\epsilon$ 即得 (5)。任意变动的 $u_i$ 都可作此论证，故有写出的上确界。此处只比较了归一的给壁读数。整窗分母能否离开零，另见[端点恢复](restore-end.md)。
