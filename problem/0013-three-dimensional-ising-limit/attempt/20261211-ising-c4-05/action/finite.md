# 接触波的有限点分支与紧窗的一次转动差

**ising-05，Lacia，条件证明。** 采用[单点排除引理 (1)–(6)](isolate.md)及其上游。另取 07 [多乘子转动 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)在零参数接触波上的向量版、06 [零参数图收敛 (1)](../../20261211-c4-06-exterior-response/limit/endpoint.md)、02 [单纤维调和近似](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)。这里先逐切线作论证。若仅采用 07 在不变概率上的原版，则下文也先限于这种情形。对 $\sigma$ 有限的回归测度，额外使用 02 [有限中心窗](../../20261211-ising-c4-02-entropy/pencil/density.md#带号转动式的中心窗)列明的图传递前提，须保留多乘子式到任意图测试的一步。

## 结论

令 $Z$ 为正长度的接触波，$F_g=G(g)=\mu(g)$，$J=MS$。实 $g$ 光滑紧支在严格正半轴，且 $\int g=0$。置
$$
      k_g(x)=xg(x)-2\int_0^x g(t)\,dt,\qquad
                  \mathcal L_g=2J(F_g Z)-M^2(F_{k_g} Z).
$$
$k_g$ 同样紧支在正半轴，$k'_g=xg'-g$。假设
$$
        \boxed{\qquad \mathcal L_g\in\mathcal H
                       \quad\text{对所用的 }g .\qquad}             \tag{1}
$$
下文只要可数表内成对的 $g=\chi,x\chi$。则在 $Z$ 非零时，其共同谱上的位置概率 $\rho$ 的支撑点数不能有有限统一上界。更局部地，不存在下文 (4) 所述的单独位置和非零的 $PZ$。这未排除支撑点数有限而无共同上界的分布。

在 08 [重权稿 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/crest/weight.md#相位微分消项)的附加条件
$$
             (1+m^2)Y_1(m)=e+E(m),\qquad
                      E,\ m\partial_m E\in L^2(dm)
                                                                    \tag{2}
$$
下，(1) 成立。故该稿的条件加上本页角波输入排除纯二原子分支，也排除任一有限统一点数上盖。没有另要求 $Cd=0$ 或 $Cd$ 有普通向量代表。仅有 $E\in L^2$ 时该稿给 $\mathcal L_g\in\mathcal H^{-\delta}$，$\delta>0$，尚不能直接用作 (1)。

## 两种乘法公式

写 $\mathcal V=\operatorname{Dom}M$，图范数含普通范数，$\mathcal D=\mathcal V\cap\operatorname{Dom}((1+M^2)^{-1/2}J)$。取有限枚 $g_i\in C_c^\infty(\mathbb R^\times)$，$F_i=G(g_i)$。对有界谱盒上的光滑函数 $P$，用 $P_i,P_{ij}$ 记各偏导数代回 $F$ 的结果。记
$$
  \Gamma_{ij}=\rho(g_i'g_j')-\rho(g_i')\rho(g_j'),\qquad
  B_{ij}=\rho(xg_i'g_j'-(g_i g_j)')+
                       \rho(g_i')F_j+\rho(g_j')F_i .
$$
若 $P$ 在全零点消失，使用
$$
  \boxed{\begin{aligned}
    PZ&\in\mathcal D,\\
    J(PZ)&=\sum_i P_i J(F_i Z)-\tfrac12\sum_{ij}P_{ij}B_{ij} Z,\\
    M^2(PZ)&=\sum_i P_i M^2(F_i Z)-\sum_{ij}P_{ij}\Gamma_{ij} Z .
  \end{aligned}}                                                     \tag{3}
$$
后两行在 $\mathcal V^*$。其中 $B_{ij}Z,\Gamma_{ij}Z$ 都是普通向量，乘子在短长度为 $O(\Lambda^2)$，长端有界。$F_i$ 和其光滑函数保持 $\mathcal V$，由质量型链式法则，故亦可作用在图对偶上。

第二行的采用范围说明如下。在 07 的正参数式先固定各窗和各光滑函数，再令源参数趋零。$F_i Z_r\to F_i Z$ 于 $\mathcal D$ 用 06 零参数图收敛，$B_{ij}(Z_r-Z)$ 在普通范数由 $v_r$ 的 $O(\sqrt{|r|})$ 去掉。$2irZ_r$ 只在已有消去零点的乘子时使用，项趋零。多项式传光滑函数用 07 的 $C^3$ 逼近。此处与 08 [零参数乘子极化](../../20261211-ising-c4-08-even-spectrum/rotation/radius.md#乘子极化)的向量步骤一致，未只采用两槽均为位置读数的压缩型。有限中心窗时先在窗内取任意测试的向量式，再用中心分解，借伸缩不变测度和有限中心穷尽拆回几乎每条切线。只需可数表、光滑函数固定后及相位参数取有理数。全域所用的普通向量条件 (1) 同样可逐切线拆回。

第三行取 02 的 $Z_\epsilon$，它在 $\Lambda>C\epsilon$ 等于 $Z$，$M^2Z_\epsilon$ 支在 $\Lambda\le C\epsilon$，范数 $O(\epsilon^{-5/2})$。各 $F_i$ 和 $P$ 在该带为 $O(\epsilon^2)$。先对 $Z_\epsilon$ 用型上的乘法公式。若 $P$ 没有常数及一次项，$P$ 为 $O(\epsilon^4)$，而 $P_i$ 为 $O(\epsilon^2)$，所以 $P M^2Z_\epsilon$ 及 $P_i F_i M^2Z_\epsilon$ 在普通范数为 $O(\epsilon^{3/2})$。对一般 $P$ 先扣一次项。用调和近似的 $F_i Z_\epsilon\to F_i Z$ 于 $\mathcal V$ 及 $\Gamma_{ij} Z_\epsilon\to\Gamma_{ij}Z$ 于普通空间即得。$PZ_\epsilon\to PZ$ 在图内也可由 $P=\sum_i F_i\int_0^1P_i(tF)\,dt$ 看出。这样未把 $Z$ 本身放入质量图。

## 单独位置的条件

取一枚 $\chi\in C_c^\infty(0,\infty)$，$\int \chi=\int x\chi=0$。令 $F_0=G(\chi)$，$F_1=G(x\chi)$，同时允许 $P$ 用其余若干枚紧支离零读数。取 $P$ 在全零点邻域为零，令 $u=PZ$。要求对 $u$ 的共同谱几乎处处存在正位置 $x_*$，使
$$
 \begin{gathered}
     w=\rho(\{x_*\})\ge w_0>0,\qquad
     \chi=1\text{ 在 }x_*\text{ 的邻域},\\
     \chi(x)=\chi'(x)=0\qquad
               \text{对 }\rho\text{ 几乎所有 }x\ne x_* .
 \end{gathered}                                                       \tag{4}
$$
则 $F_0=w,F_1=wx_*$。令 $X$ 等于 $F_1/F_0$ 于 $F_0\ge w_0$ 的邻域，并作光滑有界延拓。变分剖面在此为
$$
                h(x)=\frac{(x-X)\chi(x)}{w}.
$$
$h=0$ 于条件概率几乎处处，$h'=\mathbf1_{\{x_*\}}/w$ 于同一意义。因此 $\Gamma_X=1/w-1$，$B_X=X/w$，得到[单点引理 (2)](isolate.md)的首式。将 (3) 用于 $e^{isX}P$，立即得该引理 (1) 的二阶展开。以下验证一次项。

## 质量交换子的零梯度

对实紧窗 $f$ 和 $T=G(f)$，若 $\Gamma_{TT}u=0$，则
$$
                        [M^2,T]u=0\quad\text{于 }\mathcal V^* .     \tag{5}
$$
用 02 [零角梯度引理](../../20261211-ising-c4-02-entropy/seam/connection.md#一个角型引理)的同一论证，换成内部质量型。具体对非负二次型 $e^{-itT}M^2e^{itT}$ 取判别式，代入 $u+\epsilon e^{i\theta}v$ 再令 $\epsilon\to0$，得
$$
      |\langle v,[M^2,T]u\rangle|
                              \le\|Mu\|\|\sqrt{\Gamma_{TT}}v\| .
$$
$H_s=\exp(-s\Gamma_{TT})$ 保图且 $H_su=u$。$[H_s,[M^2,T]]u=2\Gamma(H_s,T)u=0$ 由混合方差的 Cauchy。用 $H_s v$ 替代 $v$ 不改变左端，右端趋零，故得 (5)。

令 $k_i=k_{g_i}$，$g_0=\chi,g_1=x\chi$，$K_i=G(k_i)$。由 (4) 在 $u$ 的支撑上，
$$
     g_0'=\chi'=0,\qquad
     k_1'=x^2\chi'=0,\qquad
     k_0'+g_1'=2x\chi'=0
                        \quad(\rho\text{ 几乎处处}) .
$$
由 (5) 有
$$
    [M^2,F_0]u=[M^2,K_1]u=[M^2,K_0+F_1]u=0 .
                                                                    \tag{6}
$$

## 一次项抵消

以下记 $\equiv$ 表示两份图对偶之差属于普通 Hilbert 空间。此关系可左乘固定的光滑读数乘子。由 (3) 对乘积展开，
$$
 \begin{aligned}
       2[J,F_i]u&\equiv 2P J(F_i Z)
                    \equiv P M^2(K_i Z)
                    \equiv [M^2,K_i]u,\qquad i=0,1,\\
       [J,X]u&\equiv \sum_{i=0,1}X_i[J,F_i]u,\qquad
       [M^2,X]u\equiv\sum_{i=0,1}X_i[M^2,F_i]u .
 \end{aligned}                                                       \tag{7}
$$
中间第二个等价使用 (1)，其余舍去的只有固定光滑系数乘 $B_{ij}Z$ 或 $\Gamma_{ij}Z$。由 (6)，
$$
      2[J,X]u-X[M^2,X]u
                  \equiv -(X_0+X X_1)[M^2,F_1]u .
$$
右端实际上为零。确实 $X_0+X X_1=0$ 在 $F_0\ge w_0$ 的邻域，取一枚 $F_0$ 的光滑函数 $\zeta$ 在这个谱段为一，支在上述邻域。因 $\zeta u=u$，且 $[\zeta,[M^2,F_1]]u=2\Gamma(\zeta,F_1)u=0$，可在交换子左侧插入 $\zeta$。这一步使 (4) 只用于普通向量的共同谱，未给图对偶上的分布直接逐点赋值。于是[单点引理 (2)](isolate.md)次式也成立，故 $u=0$。

## 有限点数的推论

若 $Z$ 非零且 $\rho$ 的支撑点数有有限统一上盖，取正测度的最大点数 $n$。在正长度上，零质心和二阶矩 $\Lambda^2>0$ 要求两侧均有位置，故 $n\ge2$。按可数有理紧窗及权重下盖，选出一组 $n$ 个互离的离零开区间，每个区间有严格正的光滑内窗读数，且同时满足此条件的事件在 $Z$ 的谱测度下为正。这里零点原子由 06 [位置零集 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md)排除。取 $P$ 为各读数在这些正下盖处的光滑截断乘积，可使 $PZ\ne0$，又在其支撑上每一内窗恰有一个位置。固定其中一枚正半轴内窗，令 $\chi$ 在它的支撑上恒一，在其它窗支撑邻域为零。于全部区间之外的正半轴另加两枚中心不同、支撑紧且互离的补偿窗，解两行非奇异矩方程使 $\int\chi=\int x\chi=0$。在 $PZ$ 的支撑上这些补偿窗均无质量，故有 (4)，与上节矛盾。

在回归测度上用可数表同时选窗即可，$\chi,x\chi$ 均可事先随有理盒列表固定。对 (2) 的使用只在从 08 取得 (1)；若只知某个正支持事件上 $P\mathcal L_{g_i}$ 为普通向量，(7) 的论证仍然适用。当前尚未从一般候选输入得到这些局部普通向量条件。
