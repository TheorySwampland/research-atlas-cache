# 放大后分离质量的联合密度

本端 ising-c4-07，Lacia。取[逃逸导子 (2)–(8)](escape.md)、[多乘子转动 (1)](power.md)、[线性读数自旋二次矩 (1)](../wave/second.md)及[有限散度秩判据 (1)](rank.md)的候选前提。固定伸缩不变概率和多次取样的任意共同子列。仍记 $E=\mathbb R^\times$、$\eta_v=v^2\rho|_E$，$\Pi$ 为非零极限样本的控制测度。本页允许极限样本同时有非原子部分。

## 结论

若对 $\Pi$ 可测地选出 $\eta$ 的 $n$ 枚互异孤立原子 $x_i$，则在有这些原子的可测部分，
$$
   \boxed{\quad
        (x_1,\ldots,x_n,\eta(\{x_1\}),\ldots,\eta(\{x_n\}))_*\Pi
                  \ll \operatorname{Leb}_{2n} .
          \quad}                                                     \tag{1}
$$
此处 $\eta$ 不带总质量一或质心零的约束。无需另留一枚原子。更一般地，在若干两两相距为正的紧区间中，若每个区间在其两端有空隙且区间内有正质量，则这些区间的总质量联合分布绝对连续。后一结论不要求区间内部纯原子。仅取位置时，[样本稿 (1)](sample.md)已不要求孤立。

## 旋转的两部分

记
$$
 D_v=(1+M^2/v^2)^{1/2},\qquad
       T_{g,v}=\eta_v(g),\qquad b(g,h)=xg'h'-(gh)'.
$$
取有限个实光滑紧支于 $E$ 的测试。对始端柱函数 $P=\Phi(\eta(h_1),\ldots,\eta(h_k))$，仍假设 $\Phi$ 在原点邻域为零且各阶至多多项式增长。记 $P_v=P(\eta_v)$。在[逃逸稿的空间](escape.md#一个有界算子空间)中用实内积，即原内积的实部。置
$$
    C_g=[2v^{-2}D_v^{-1}J T_{g,v} Z_v],\qquad V(P)=[D_v P_v Z_v].
$$
前者一致有界由[线性自旋二次矩](../wave/second.md)，后者由[原子方向稿 (2)](normal.md)的质量型。则
$$
 \boxed{\quad
   (C_g,V(P))=\int\sum_i\Phi_i\,\eta(b(g,h_i))\,d\Pi .
       \quad}                                                       \tag{2}
$$
核对实部。固定 $v$ 时，两次乘子配对的实部给半份双对易子，未乘剖面的 $JZ_v=2ivZ_v$ 在实部不贡献。对任意 $n\ge3$ 枚实因子 $F_i$，令
$$
  l_i=\Re\langle J F_i Z_v,\prod_{j\ne i} F_j Z_v\rangle,\qquad
  b_{ij}=\mathbb E_v\big[B(F_i,F_j)\prod_{k\ne i,j}F_k\big],
$$
$B$ 表[幂稿](power.md)的双对易子。对右侧的 $n-1$ 个因子施以 $J$ 并用链式法则，得
$2l_i=\sum_j l_j-\sum_{j<k}b_{jk}+\sum_{j\ne i}b_{ij}$。求和得 $\sum l_j=\sum_{j<k} b_{jk}$，所以 $2l_i=\sum_{j\ne i}b_{ij}$。这与[压力稿 (4)](../wave/pressure.md)的零参数计算一致，这里只取实部，未送 $v$ 到零。故 (2) 在有限 $v$ 的相应式中，右端用 $\mathbb E_v$ 并将 $\eta(b(g,h_i))$ 换为
$$
    \eta_v(b(g,h_i))
       +v^{-2}\big(\eta_v(g')\eta_v(h_i)+\eta_v(h_i')\eta_v(g)\big).
$$
先对多项式，再在固定 $v$ 的有界读数盒中连同足够多阶导数逼近，保留常数项零。各 $\Phi_i$ 在原点邻域为零，用多次稿的紧矩和加权收敛即可取极限。于是 (2) 成立。

沿用[逃逸稿 (5)–(8)](escape.md#带权收缩)的实收缩 $T:\mathcal Y\to P_\infty\mathscr H$，它满足 $P_\infty V(P)=T\partial P$。由该稿 (8)，$T$ 消灭支在原子上的全部场，所以
$$
   e_g=T^*P_\infty C_g\in\mathcal Y,\qquad
   e_g(\eta,x)=0\quad\text{在每枚原子上，}\Pi\text{ 几乎处处}.
$$
因而
$$
   ((1-P_\infty)C_g,V(P))
      =\int\sum_i\Phi_i\, d_g(h_i;\eta)\,d\Pi,\qquad
   d_g(h;\eta)=\eta(b(g,h))-\int e_g(\eta,x)h'(x)\eta(dx).           \tag{3}
$$
未对 $J$ 的整个函数演算与极限样本的任意事件作交换。

## 有限散度逼近

固定 $h_i$，令 $y=(\eta(h_i))_{i=1}^k$。除了 (3) 的行，还用下列质量行的修正版本
$$
                  a_g(h;\eta)=\eta(g'h') .
$$
主张在 $y\ne0$ 且下文 (4) 的 $\widetilde a_g$ 与 (3) 的 $d_g$ 两组方向联合满秩的层上，$y_*\Pi$ 的相应限制绝对连续。这里可以只取一份固定可数的 $g$ 表。

在 $y$ 空间取非负光滑紧截断 $\chi$，支撑离开原点，在给定紧盒上为一。用 $\Pi$ 在 $\{y\in\operatorname{supp}\chi\}$ 上乘 $1+\eta(K)$ 后推至 $y$ 得有限测度 $\tau$，其中 $K\Subset E$ 包含全部 $h_i$ 的支撑。因为该集合中 $\eta(K)$ 有严格正下界，有限性由紧集前两阶矩保证。取[逃逸稿](escape.md#一个有界算子空间)的有界柱函数 $A\in\mathcal C$，在 (3) 中用
$$
                   P(\eta)=A(\eta)\chi(y)\varphi(y),\qquad
                         \varphi\in C_c^\infty(\mathbb R^k).
$$
按 (2) 后的图范数，$\|V(P)\|=\|\partial P\|_{\mathcal Y}\le C_{A,\chi}\|(\varphi,\nabla\varphi)\|_{L^2(\tau)}$。导数落在 $A$ 上时用该代数的梯度平方逐样本有界。将 $(1-P_\infty)C_g$ 先限到 $M/v\le L$ 的光滑窗，即在 $R=[D_v^{-1}]$ 上取支离零的连续窗。随着 $L$ 增大，误差在 $\mathscr H$ 中趋零。截断后的配对至多是 $C_{L,g}\|P\|_{\mathcal X}$，因为窗上 $D_v$ 有界，普通范数极限为 $\|P\|_{\mathcal X}$。这给 $\varphi$ 对一份有限测度的积分，按 $L^2(\tau)$ 连续即可。右端凡微分未落在 $\varphi$ 上的项也都是有限测度，$e_g$ 项用 Cauchy、其余用紧集矩。

因此将 $A\chi(d_g(h_i;\eta))_i\,d\Pi$ 推至 $y$，所得向量测度的 $\tau$ 密度可在 $L^1(\tau)$ 用散度有限的方向逼近。具体地将前述趋零的配对误差以 Riesz 表示为对 $(\varphi,\nabla\varphi)$ 的二次可积系数，减去导数系数即可，见[密度稿 (5)](density.md#在读数空间逼近散度)。对质量行，改将第一槽取成 $\eta(g)$ 的近零截断极限，使用如下修正质量行
$$
       \widetilde a_g(h;\eta)=
               \int \big(g'(x)-(T^*Tg')(\eta,x)\big)h'(x)\eta(dx).
                                                                    \tag{4}
$$
即由[逃逸稿末段](escape.md#固定剖面)的 $V_*$ 代替 (3) 的 $C_g$，原式的第一项由质量型实极化给出。$T^*Tg'$ 同样在原子上消失。由同一有限质量窗逼近可知 (4) 也给散度有限的逼近行。

取 $A$ 的可数生成代数，应用[秩稿 (1)](rank.md)及[联合密度稿 (5) 后](density.md#在读数空间逼近散度)的消除条件平均方法。具体在 $\tau$ 奇异部分取单位向量湮灭全部推前行，外面补零。经任意 $A$ 测试给出它逐样本湮灭两组修正行。于是在联合满秩层不可能有奇异部分。穷尽所有离零盒即可。

## 孤立原子及分离的块

对有限个有间隙的块取光滑紧窗 $h_i$，在对应块上为一，其余支撑上为零，且 $h_i'$ 在整个样本支撑上皆为零。取 $g_i$ 在块上导数一，支撑仍在该块稍大邻域。则
$$
             d_{g_i}(h_j;\eta)=-\delta_{ij}\eta(h_i).
$$
因此正质量块的质量向量联合绝对连续。可用可数份有理邻域和固定光滑窗覆盖全部空隙宽度。

若各块各含一枚孤立原子，另读 $k_i(x)=x h_i(x)$。因 $k_i'$ 在样本支撑上就是对应原子的指标，(4) 的修正不贡献，故
$$
         \widetilde a_{g_i}(k_j;\eta)=\delta_{ij}\eta(h_i),\qquad
         \widetilde a_{g_i}(h_j;\eta)=0 .
$$
两组方向合起来满秩。于是 $(\eta(h_i),\eta(k_i))_{i=1}^n$ 联合绝对连续，在每份质量为正的开集上将第二项除以第一项，得 (1)。这里 $g_i$ 可从固定的可数表选取，所有 $e_{g_i}$ 的满测断言可共同使用。

**限制。** 未处理密集小原子或漫散背景紧贴被选点的质量坐标。位置本身没有该限制，见[样本稿](sample.md)。
