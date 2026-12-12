# 整锥在剪切列上几何化时的排除

Lacia，ising-06，v2，2026-12-12 08:44 UTC。目标为[完整 Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。本页采用[奇剪切的正损失](comparison.md)（bcad4840）、[单条判别](single.md)（0457b271）及各自上游。另用 07 [真空支撑](../../20261211-ising-c4-07-radial-comparison/global/standard.md#真空支撑和双迹波)（6742c969）、[多项式子空间的楔提升](../../20261211-ising-c4-07-radial-comparison/orbit/subspace.md)（6b10fcc1）、[压缩应力](../../20261211-ising-c4-07-radial-comparison/orbit/projected.md)（af5d6ce3）、[角动量估计](../../20261211-ising-c4-07-radial-comparison/tensor/angle.md)（17075c54）、[三端 Laurent 式](../../20261211-ising-c4-07-radial-comparison/tensor/laurent.md)（c1977f05）与[剪切微分型](../../20261211-ising-c4-07-radial-comparison/global/laurent.md)（e1eff0b2）。这些仍按候选输入，尤其没有独立验证整条 Laurent 证明。这里改用仅由无迹剪切生成的局部场，说明哪些步骤适用于这个改动。前半不要求迹有整锥等号。

## 结论

取 02 [回归平衡](../../20261211-ising-c4-02-entropy/balance/return.md)的伸缩不变测度 $\mathfrak m$，总量可无穷，沿用[奇剪切损失](comparison.md#结论)的
$$
       K(s)=P_-(s)-P_+(s)=\int e^{is\xi}d\tau(\xi),\qquad
              B=\int B_X(1)\,d\mathfrak m(X) .
$$
则在上述候选前提下，对每一对 $0<d_1<d_2$ 均有
$$
 \boxed{\begin{aligned}
 B>0\quad\Longrightarrow\quad
     &\liminf_{R\to\infty}R^{-2}
          \int_{d_1R\le|\xi|\le d_2R} e^{\pi|\xi|}\,d\tau(\xi)>0,\\
     &\liminf_{\epsilon\downarrow0}
                 \epsilon^2 K(i(\pi-\epsilon))>0 .
 \end{aligned}}                                                     \tag{1}
$$
正无穷也允许。第二式由第一式取 $d_1=1/2,d_2=1$ 直接得到。在 [02 锥判据](../../20261211-ising-c4-02-entropy/balance/cone.md)及其位置读数下，若 C 失败，可以选取这样的 $\mathfrak m$ 且 $B>0$。故对选定的测度把任一左端降为零，就足以得 C。当前未得此上界。这里的高频下界针对**一份奇剪切**，没有以整份剪切谱可积为条件。

## 生成剪切的局部场

若 (1) 首行失效，[正损失 (2)](comparison.md#结论)成立。先固定一枚有此性质的实际切线 $X$。用 $\Theta=\eta^{\mu\nu}T_{\mu\nu}$，定义
$$
      O_{\mu\nu}=\Box T_{\mu\nu}
                    -\tfrac12(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)
                                                           \Theta .
$$
这是三维的实局部守恒无迹场。按 [08 真空标签 (4)–(5)](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)的单纤维版，在时间样壳上，它是真正的两份剪切乘 $-M^4$ 与适配于速度的偏振张量。迹偏振恰好消去。用非真空零壳排除及真空居中，已计入全部真空波。在每个正质量紧片上，可以用光滑动量窗和适配标架抽出 $t,w$ 的任一波。因此其单次插入波的闭复张成包含两份完整剪切列，零谱时作零空间理解。时空 Schwartz 窗可先以光滑紧支窗逼近。实结构、能量图上界和小菱形从属性均直接由 $T$ 和有限次微分传来。

用 $E$ 表整未来锥代数 $\mathcal M_+$ 的真空支撑投影，$\mathcal H_{\rm s}=E\mathcal H_X$，$U_t=e^{itD_{+,X}}$。按 07 真空支撑与[标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)，$E$ 就是整锥图的标准部分投影，约化全部平移、正时向 Lorentz 群。$\Omega$ 对 $E\mathcal M_+ E$ 循环且分离，$U_t$ 是其模群，按倍率 $e^t$ 共轭平移。由正损失稿，$O$ 的单次真空波均在 $\mathcal H_{\rm s}$，且
$$
            U_t O_{\mu\nu}(x)\Omega
                     =e^{5t} O_{\mu\nu}(e^t x)\Omega                \tag{2}
$$
按分布。量纲五由联合波函数的伸缩因子一次及 $M^4$ 的四次得出。

记 $P$ 为全体 $O$ 多项式真空波的闭复张成投影，含常数项。以下核验 $P\le E$，且 $U_t$ 在 $P\mathcal H_X$ 上几何地搬运整个 $O$ 场。若 $O(f)$ 支在整未来锥内，先取一枚内菱形的局部闭包 $Z_f$。$(1-E)Z_f$ 的乘积闭包从属于 $\mathcal M_+$，因形式伴随含共同光滑能量域，且原乘积与交换子代数的酉相容。它消灭真空，故核投影支配 $E$。对共轭测试同理。按 07 [压缩应力的整锥步骤](../../20261211-ising-c4-07-radial-comparison/orbit/projected.md)，这先给 $E$ 在光滑域上约化 $O(f)$，再由 $E$ 保持光滑域传给闭包。平移给一般窗，故 $P\le E$。对未来锥内的 $O(f)$，在 $\mathcal H_{\rm s}$ 上比较 $U_t O(f)U_t^*$ 与 (2) 右端的缩放窗。二者都从属于同一标准代数。这里 $U_t$ 按倍率共轭能量，保持共同光滑域。两闭算子的差在共同定义域上可闭，因为形式伴随含共同光滑域。差的闭包从属，按 (2) 消灭真空，故为零。先得光滑域上的等式，再用平移处理任意窗。有限乘积给 $P$ 在 $U_t$ 下不变，反向时间给约化。这一步只用了整锥**单剪切**几何化，没有假定任一磁波或迹波满足 (2)。

## 几何伸缩保持压缩楔

须从单枚切线的 $U_t$ 得到压缩后的 $\kappa$ 换元式。这里额外核验压缩楔可由 $O$ 的局部闭包生成，因 $U_t$ 在整个原物理空间未必是几何对称。

$P$ 约化平移、Lorentz 群和时空反射，因 $O$ 是协变的实张量。故同样约化所有楔的模群及模共轭。沿用 07 楔提升稿，在 $P\mathcal H_X$ 上把
$$
       \mathcal N(W)=(\mathcal M(W)\cap\{P\}')|_{P\mathcal H_X}
$$
作为小楔代数。核对其输入如下。

* $O$ 多项式真空波在 $P$ 空间的每个有限能量图中稠密，先取时间平移的光滑紧卷积再用有限和逼近即可。因此 $P$ 与 $O$ 的光滑域作用及小菱形闭包对易。$\mathcal N(W)\Omega$ 稠密，因局部闭包的有界极截断与 $P$ 对易，正能量管的边值唯一性使一枚小菱形内的多项式真空波已有稠密复张成。这里的多点温和界只用有限阶微分后的原应力图界。
* $\mathcal N(W)$ 的模群与模共轭就是大楔的限制。用推进 Gaussian 磨光得共同图核，再以小楔的交换子代数作二次交换，得到任一 $A\in\mathcal M(W)$ 的压缩在 $\mathcal N(W)$ 内且有唯一提升。对凸剖面 $g$，由 08 [外楔交 (3)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md#凸剖面是楔交)和 07 同向楔共同提升论证，
  $$
       \mathcal N(W_g)=
          \bigcap_{\ell\ {\rm 仿射},\ \ell\le g}\mathcal N(W_\ell).
                                                                    \tag{3}
  $$
  确实每条仿射下盖给出的提升在真空上相同，任意两条有共同对楔小菱形，故原空间中的提升相等。对 $A\in\mathcal M(W_g)$ 与 $A^*$ 同时提升，又知 $P$ 约化相应 Tomita 图。故 $P$ 约化 $Q=b(Y^2+\kappa)$，连同外部 Weyl 群也即约化内部 $\kappa$。此处不用 $\mathcal N(W)$ 预先拥有自己的独立压力构造。

在 $P\mathcal H_X$ 上令 $\mathcal A(W)$ 由楔内支撑于各小菱形的 $O$ 闭包的有界极截断生成。上段即给 $\mathcal A(W)\subset\mathcal N(W)$ 且真空循环。推进保持 $\mathcal A(W)$，所以同样由 Gaussian 磨光得到两者的模共轭均为大楔模共轭的限制。对 $A\in\mathcal N(W)$，它与该共轭作用后的 $\mathcal A(W)$ 对易，而后者恰是 $\mathcal A(W)'$，故 $A\in\mathcal A(W)$。这证明相等。于是 (2) 的场版本给
$$
                  U_t\mathcal N(W)U_t^*=\mathcal N(e^t W).
$$
在 (3) 中作同一换元。对 $g(y)=c y^2$，区域 $W_g$ 在倍率 $e^t$ 后变为系数 $e^{-t}c$ 的抛物线楔。共轭模群，按 [08 剖面模公式 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)得
$$
         U_t Q U_t^*= e^{-t} Q,\qquad
         U_t\kappa U_t^*=e^{-2t}\kappa
                         \quad\text{在 }P\text{ 的正 }b\text{ 部分}. \tag{4}
$$
末式用 $U_t b U_t^*=e^t b$ 和 $U_t Y U_t^*=e^{-t}Y$。后者由 $bY$ 为零旋转生成元得出。由于 (3) 比较的是有真空的压缩代数，所用模群可直接限制原来的模群。

## 从无穷测度取出有限片

两份真实剪切已经在 $P$ 中。因此 (4) 和质量波的伸缩给
$$
                 q\,\mathcal G_X(q)=\mathcal G_X(1)
                                    \qquad(q>0).                    \tag{5}
$$
确实，$\mathcal G_X$ 的有理项按平坦剪切谱有 $q^{-1}$ 律，而 $u_q$ 是单位波换元后乘 $\sqrt q$，长度再乘 $q^{-1}$。如需剥去外部变量，可给单位波乘一份固定归一 $b,k$ 测试，伸缩时换成同样归一的伸缩窗。这里 (5) 对几乎处处 $X$ 中每一枚的全部 $q$ 成立。

另一面，实际切线之间的物理单位变更给
$$
          \mathcal G_{\sigma_t X}(1)=e^{-t}\mathcal G_X(e^{-t}).
$$
由 (5)，$X\mapsto\mathcal G_X(1)$ 是不变函数。按[单调量 (1)](monotonicity.md)和轨道上 $\int B_X(q)d\mathfrak m=q B$，其积分至多 $4B$。若 $B>0$，按[单条排除](single.md)此函数正值集有正测度。所以存在 $\delta>0$ 使 $\{\mathcal G_X(1)>\delta\}$ 有限正测度，且按每个伸缩在模零意义下不变。限制并归一化就得到一份不变概率。也可把该集合与满足 (5) 的全部有理 $q$ 的集合相交，由实解析性及物理换元即得严格不变的 Borel 版本。这里没有要求原来的 $\mathfrak m$ 已有有限不变片。

## 在不变概率上用压缩应力

现在在刚得到的不变概率的含中心增广网上工作。所有实际切线使用相同的实局部场 $O$，从它的多项式真空波**重新**取闭复张成投影 $P_0$，不额外乘中心函数。$P_0$ 与上一节逐纤维定义的 $P$ 无须相等。它包含平均表示中的整个 $J_t,J_w$ 单列。此时另有整张直积分上的物理几何伸缩 $e^{itD_{\rm g}}$。按 (2)，两种伸缩在 $O$ 的单次真空波上一致。共同真空可取为单位向量，整锥标准部分的模作用按纤维进行。因而
$$
             P_0\le E,\qquad
             e^{itD_+}|_{P_0\mathcal H}
                           = e^{itD_{\rm g}}|_{P_0\mathcal H} .      \tag{6}
$$
证明可重复第二节的多项式步骤。这次比较的右侧正好是大空间几何伸缩后的 $O$ 窗，两者在 $P_0$ 上均按五次量纲搬运有限乘积。

以下指出 07 Laurent 论证使用此投影的具体理由。

* 由 07 [多项式子空间的压缩与提升](../../20261211-ising-c4-07-radial-comparison/orbit/subspace.md)，用 $O$ 重做前述两项核验，另有 $P_0$ 与几何伸缩对易。所有小菱形和整未来锥的提升只用楔族与真实小菱形真空循环性，故仍成立，$P_0$ 约化整未来锥图。按 07 [压缩应力的局部性](../../20261211-ising-c4-07-radial-comparison/orbit/projected.md#压缩局部性)，$T^*=P_0 T P_0$ 在小空间是实局部场，守恒、对称并具有同样能量图上界和三次量纲。这里用 $T$ 的局部有界极截断、共同提升和去截断，不需要 $\Theta$ 约化 $P_0$。没有声称 $T^*$ 的迹等于未压缩的迹。
* 由 (6) 及 $P_0$ 约化整锥图，在 $T^*$ 单次真空波上按三次量纲作半圈延拓，得到 07 [端点共轭 (6)](../../20261211-ising-c4-07-radial-comparison/orbit/projected.md#端点共轭)。故三点任一端在另外两端的共同严格过去或未来时均有端点交换。这些正是 07 [角动量估计](../../20261211-ising-c4-07-radial-comparison/tensor/angle.md)与[三端 Laurent 式](../../20261211-ising-c4-07-radial-comparison/tensor/laurent.md)所用的条件。后者原文选取迹多项式投影，有限展开的推导只用上述场分布的性质。因而压缩三点满足其 (1) 的有限 Laurent 展开。
* 两个剪切外端在 $P_0$ 内，中间一次全光线的真空配对与原来相同。相应截锥上盖由 08 的原始投影比较直接传递。07 [质量微分型的假设 (4)](../../20261211-ising-c4-07-radial-comparison/global/laurent.md)来自 (6) 与递增图预解积分，固定平滑紧支质量波的整锥期望有限，截锥期望不超过该值。于是适用其 (5) 的奇剪切一行，
  $$
                 J_w^*\kappa J_w=-D\partial_M^2
                           \quad\text{于正弦参考型域}.
  $$
  $D$ 为此不变概率下一份真实剪切的谱常数。这一行不需决定 $t$ 列的附加势，也不需修改迹列的归一。

最后取 $M/(M^2+1)$。其在半轴零端为零，属于正弦参考型域，且导数平方积分为 $\pi/8$。于是该有限片上 $\int\|\Lambda u_1\|^2=\pi D/8$。另一方面按[单调量](monotonicity.md)的有理项积分，
$$
               \int\mathcal G_X(1)=\pi D/4-2\pi D/8=0 .
$$
这与有限片的选择矛盾，完成 (1)。

**边界。** 正损失比较及 (4) 之前的论证允许原始剪切总量发散。只有取出有限不变片以后才调用三点 Laurent 展开。未把整锥在原始的全部磁扇区都已标准作为输入，未把 (1) 的必要增长误作压力为零的证明。

