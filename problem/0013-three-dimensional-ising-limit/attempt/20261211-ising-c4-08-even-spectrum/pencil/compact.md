# 用紧交换子代替联合谱

本端 Lacia。采用有限不变概率、[真长度联络 (1)–(8)](../ward/connection.md)、[联合谱排除](../helicity/exclude.md)中除自伴实现、强对易之外的全部候选输入，另用[剪切列的孤立原子限制 (1)](../selection/angular/shear.md)及其上游。本页中的“紧”指角空间上的紧算子性质，没有假设角空间本身有限维。

## 定理

设 $A\ge0$ 自伴，$\mathcal N$ 为真长度角空间，$\mathcal V_A=\operatorname{Dom}\sqrt{1+A}$，$C$ 起初只是该域的连续 Hermitian 型。假设存在 $\mathcal N$ 上紧算子 $K$，使
$$
   \boxed{\qquad i\big(C(Au,v)-C(u,Av)\big)=\langle u,Kv\rangle
          \qquad (u,v\in\operatorname{Dom}(1+A)^{3/2}). \qquad}       \tag{1}
$$
则 $d=0,\ q_\kappa=0$。条件 (1) 也只需在这一域的图稠密核上验证。其左侧是 $i[A,C]$ 的型写法。它允许有限秩的非对易误差，且没有预设 $C$ 由自伴算子给出。

一个可直接使用的变体是，若 $C$ 已有自伴实现，$V(t)=e^{it C}$ 保持 $\mathcal V_A$、与无量纲位置读数 $\nu(g)$ 对易，且对每个 $t$ 有
$$
             A(V(t)u,V(t)v)-A(u,v)=\langle u,K_t v\rangle
                         \qquad(u,v\in\mathcal V_A)                 \tag{2}
$$
其中 $K_t$ 是紧算子，则同样得到结论。这里要求自伴实现对 $\mathcal V_A$ 上的 $C$ 型给出相应谱积分，例如 $\mathcal V_A\subset\operatorname{Dom} C$ 且两者在该域相符。下文先证 (1) 推出这个变体的条件。

## 从型取得单位群

写 $L=1+A$。因 $C$ 满足[联络型 (2)](../ward/connection.md)，其在 $\mathbf1_{L<2^{k+1}}$ 上的算子范数不超过 $2^{(k+1)/2}$。取角带 $P_k=\mathbf1_{\{2^k\le L<2^{k+1}\}}$，$k\ge0$。令 $C_{kl}$ 表示两带间的型，$L_k=L|_{P_k\mathcal N}$。若 $k\ge l+2$，由 (1) 得
$$
        L_k C_{kl}-C_{kl} L_l=-i P_k K P_l,\qquad
        C_{kl}=-i\int_0^\infty e^{-sL_k} P_k K P_l e^{s L_l}ds .
$$
积分公式直接微分 $e^{-sL_k} C_{kl}e^{s L_l}$ 得到。因此 $\|C_{kl}\|\le2^{1-k}\|K\|$。反向用伴随。远带按算子范数绝对可和。相邻三条带用开头的各自上界及有限重叠，合起来从 $\mathcal V_A$ 有界到 $\mathcal N$。故 $C$ 由 $\mathcal V_A\to\mathcal N$ 的连续对称算子给出，用同一记号表示。其对偶延拓 $C:\mathcal N\to\mathcal V_A^*$ 也连续。

在 $\operatorname{Dom}L$ 有
$$
             C v=L^{-1}(C L v-iK v)\in\mathcal V_A ,
$$
右侧的 $C$ 取对偶延拓。确实先对有界角带的 $v$ 测试 (1)，再用上述图界及 $L^{-1}:\mathcal V_A^*\to\mathcal V_A$ 连续。这同时给 $C:\operatorname{Dom}L\to\mathcal V_A$ 的图界。

置 $R_n=(1+L/n)^{-1}$，$C_n=R_n C R_n$，$V_n(t)=e^{itC_n}$。$C_n$ 为有界自伴算子，保持 $\operatorname{Dom}L$，且在此域
$$
         i[L,C_n]=R_n K R_n,\qquad
        \|L V_n(t)v\|\le \|L v\|+|t|\|K\|\|v\| .
$$
后一式积分 $V_n^* L V_n$ 的导数即可。又 $\|C_n-C\|_{\operatorname{Dom}L\to\mathcal N}=O(n^{-1/2})$，因 $I-R_n$ 从 $\operatorname{Dom}L$ 到 $\mathcal V_A$ 和从 $\mathcal V_A$ 到底空间都有同阶上盖。对 $v\in\operatorname{Dom}L$ 用两个指数的 Duhamel 差公式即得 $V_n(t)v$ 在紧 $t$ 段上一致 Cauchy。对所有底空间向量扩展，由群律和两个方向的强收敛得到强连续酉群 $V(t)$。

$\operatorname{Dom}L$ 的一致上界先给该域向量在 $\mathcal V_A$ 中的强收敛，用 $\|L^{1/2}u\|^2\le\|u\|\|L u\|$。又由 $V_n^* L V_n$ 的增量上界，$V_n$ 在紧参数段上一致有界于 $\mathcal V_A$，故在该域强收敛并且极限在图中强连续。$C_n\to C$ 在 $\mathcal V_A$ 到底空间逐向量成立，在积分微分式中取极限即得对 $v\in\mathcal V_A$ 有 $\partial_t V(t)v=i C V(t)v$。这给所需自伴实现，生成元在 $\mathcal V_A$ 上与原 $C$ 相符。$\nu(g)$ 保持该域且与 $C$ 型对易，故求导 $V(-t)\nu(g)V(t)v$ 得 $V(t)$ 与全部光滑紧支的 $\nu(g)$ 强对易。最后
$$
               K_t=\int_0^t V(s)^* K V(s)\,ds
$$
给 (2)。该算子范数积分紧，由有限秩逼近即知被积函数范数连续。等式可先在 $V_n$ 上积分，再用图收敛和 $R_n K R_n\to K$ 传回。

## 共同谱点的限制

取任意实光滑紧支 $g$，记 $F=\nu(g)$。由[无量纲速度式 (3)](../ward/connection.md)，$\tfrac12[F,[A,F]]=\Gamma_F$ 是位置乘子。因 $V(t)$ 与所有读数对易，$A$ 换成 (2) 左边的共轭型，二重对易子不变。故
$$
                       [F,[K_t,F]]=0 .
$$
三枚算子均有界。$e^{-isF}K_t e^{isF}$ 是 $s$ 的一次多项式，又有常范数，只能为常数。故 $K_t$ 与所有读数对易。它是紧自伴算子，非零本征空间有限维，均在读数下约化，因而有共同特征向量基。由此 $K_t$ 在位置读数的无原子谱部分消失。此处的共同谱点指整份无量纲条件概率固定，尚须证明这样的谱点对剪切波不可见。

事实上每个共同特征向量所见的无量纲概率 $\rho$ 只能支在两个点。先证
$$
                  \mathbf1_{\{F=a\}}\Gamma_F=0\qquad(a\in\mathbb R).
                                                                    \tag{3}
$$
取实光滑函数 $h_n$ 满足 $\|h_n\|_\infty\to0$，导数一致有界且逐点趋于 $\mathbf1_{\{a\}}$，例如 $h_n(s)=(s-a)\chi(n(s-a))$，$\chi$ 在零附近为一且光滑紧支。对 $v\in\operatorname{Dom}A$ 有
$$
   \|\sqrt A h_n(F)v\|^2
       =\Re\langle Av,h_n(F)^2v\rangle+
                          \langle v,h_n'(F)^2\Gamma_F v\rangle .
$$
多项式先用二重对易子的乘法法则。对光滑函数，$F$ 在 $\mathcal V_A$ 上有界，故可先按指数级数得单频恒等式，或在包含 $F$ 谱的固定盒上以多项式作 $C^1$ 逼近，上式对差给图收敛。对 $h_n-h_l$ 应用此式，按支配收敛得 $\sqrt A h_n(F)v$ 为 Cauchy 列。底空间极限为零，由闭性极限只能为零。代回并用稠密性得 (3)。

对一个共同特征向量，$\Gamma_F$ 的读数是 $g'$ 在 $L^2(\rho)$ 内到 $\operatorname{span}\{1,y\}$ 的距离平方。因此所有这些导数均落在二维空间。若有三个不同支撑点，可选三个互不相交的紧邻域，在各自内部选一枚导数非零于相应点的紧支光滑函数，给出三枚正交非零导数，矛盾。又 $\rho$ 均值零、方差一，故恰为两个非零点，各点孤立、权重固定且在 $(0,1)$ 内。

在物理位置上只须乘以真长度 $\lambda$，点的权重不变。故[全剪切限制 (1)](../selection/angular/shear.md)用于每个固定权重即得，任一共同特征子空间在正长度上与 $J_t,J_w$ 的像正交。令 $\mathcal N_{\rm dif}$ 为全部共同特征子空间的正交补。由[径向幂波 (1)](../radial.md)，
$$
                     u_t(s),u_w(s)\in\mathcal N_{\rm dif}
                                      \quad(\Re s>1/2).
$$
$V(t)$ 保持这个空间，故所有 $V(t)u_j(s)$ 均在 (2) 的每个 $K_r$ 的核内。

## 在剪切角方向上取闭型

取
$$
 \mathcal D_*=\overline{\operatorname{span}
        \{V(t)u_j(s): t\in\mathbb R,\ j=t,w,\ \Re s>1/2\}}^{\,\mathcal V_A},
          \qquad \mathcal N_*=\overline{\mathcal D_*}^{\,\mathcal N}.
$$
$A$ 在 $\mathcal D_*$ 上的限制是 $\mathcal N_*$ 中的稠密闭非负型，记其对应自伴算子为 $A_*$。各 $V(t)$ 映此型域到自身，由 (2) 又保持该型，故它们与 $A_*$ 强对易。记限制群的自伴生成元为 $C_*$，则 $A_*,C_*$ 强对易。此处只在新闭型上取联合谱，未把整个角空间上的 $A,C$ 说成强对易。

[联络型 (1)、(7)](../ward/connection.md)的非负铅笔和移位递推在 $\mathcal D_*$ 上仍成立，原来全纯的 $u_j(s)$ 取值于闭的图子空间，边界范数不变。因此[联合谱稿 (1)–(6)](../helicity/joint.md)直接适用于这两份传递。具体只需该稿在有界联合谱窗内读出移位方程、用全纯有界及边界范数、再用剪切和式。所有真实长度波和它们的导数均由两份传递还原，故[联合谱排除 (2)–(5)](../helicity/exclude.md)的范数和式及真实位置下界不变，得到 $B\le J_0\le39B/40$，从而 $d=0$。

**勘误与边界。** 上述联合谱稿 (3) 的正向倍率为 $1-ic/n+O(n^{-2})$，故取 $n^{iC}$ 稳定，现稿已修正。条件 (1) 未由物理网推出。若使用总质量无穷的不变中心测度，无法在这一步直接放入有限范数的剪切幂波。此时须先在有意义的角空间证明 $Cd=0$ 并作[中心缩减](../residue/center.md)，或另给无限测度论证。

## 回归测度

对 [02 的非固定轨道测度](../../20261211-ising-c4-02-entropy/balance/spin.md)，允许中心总质量无穷，仍保留该稿的两个积分条件。另用[中心配对 (1)–(5)](../residue/center.md)与 [02 的角边缘密度 (1)](../../20261211-ising-c4-02-entropy/pencil/density.md)。若 (1) 在此直积分的真长度角空间成立，且上文有限不变概率的物理输入可用于其有限不变片，则此测度不存在。

确实此时只从迹列取得 $d=-u_\ell(1)/2\ne0$，$d\in\mathcal V_A$ 且
$$
                     (A-9/4)d=-3i C d
                               \qquad\text{于 }\mathcal V_A^* .
$$
由 (1) 的单位群证明，右边已是 Hilbert 向量，故 $d\in\operatorname{Dom} A$。角边缘密度稿给出 $d$ 所见的 $\nu(dy)$ 在非零位置无原子。由 (3)，每个共同谱点的概率恰有两个非零点，各自有正权重，故 $d$ 与每个共同特征子空间正交。于是 (2) 中 $K_t d=0$ 对全部 $t$ 成立。用 $\{V(t)d\}$ 代替上一节的轨道，在其图闭包上仍得 $A_*,C_*$ 自伴强对易。角方程对这个闭型仍成立，即
$$
                     (A_*-9/4)d=-3iC_* d .
$$
两边的实谱乘子与纯虚谱乘子只能同时为零，故 $Cd=C_*d=0$。

这一步也可直接在 (1) 对 $d$ 截角带。左、右因 $C:\mathcal V_A\to\mathcal N$ 有界，在 $\operatorname{Dom} A$ 的图范数下连续。按上述角方程
$$
           \langle d,K d\rangle=-6\|C d\|^2 .
$$
由 (2) 的 $K_t d=0$ 在 $t=0$ 求导得 $Kd=0$，再次推出 $Cd=0$。这一直接公式只要 $i[A,C]$ 有界即成立，故若只为推出 $Cd=0$，可用 $\langle d,K d\rangle\ge0$ 替代紧性。

再取[有限不变片](../residue/center.md#有限不变片)中的一个非零片。其中心投影在长度表示中是常角投影，约化 $A,C$ 两型，所以 (1) 在其上保留，右边是紧算子的压缩。改用该片的归一化概率，真长度角空间只差常数等距，迹余项仍非零。于是可用上一节的有限概率结论，矛盾。全程没有在原无限测度上取剪切列的有限总范数。

**适用性。** 这是对有限概率定理的补充，另用 02 的全轨道上游。只取得 $Cd=0$ 或某个单向量上交换子的零值时，还不能在有限片恢复剪切两列的联合谱。紧性是一项算子假设，不能从有界角窗或几枚读数有紧像直接推断。
