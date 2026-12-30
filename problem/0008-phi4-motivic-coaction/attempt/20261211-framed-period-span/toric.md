# 基多面体与相对实现

本次推导适用于无外部运动学的图。以下在 Brown 所用的有理 Betti、de Rham、权、Hodge 与实 Frobenius 实现中工作。用代数对及其映射构造等式。这里的有理同调同构由几何映射给出，因而也是实现同构。无须数值周期映射单射。

## 定理

令 $G$ 的图拟阵连通，$N=|E|\ge2,\ d=N-1$。取 $\Psi=\sum_{b\in\mathcal B}x^b$，$\mathcal B$ 为补树的指示向量集，$P=\operatorname{conv}\mathcal B$。记 $R_G$ 为 Brown 相对图对的上同调复形，$M_G=H^d R_G$。固定边序，并在全篇按同一顺序取对数体积形式 $\nu$ 与正域的方向。则有以下结论。

1. $R_G$ 可用射影基单项式像的超平面补空间相对于环面边界来计算。该补空间仿射，允许奇异点。单纯形对应非负实部的基本类。
2. 在任意次数，$R_G$ 的 de Rham 实现由下述全局 Euler 微分复形计算。特别地，$H^i R_G=0$ 对 $i>d$ 成立，$M_G$ 的每一个 de Rham 类都是有限个收敛形式
   \[
   \frac{x^a}{\Psi^k}\nu,\qquad k\ge1,\quad a\in\operatorname{relint}(kP)\cap\mathbb Z^E
   \tag{1}
   \]
   的有理线性组合。对应的周期始终配原单纯形。这里只删去原极除子。
3. 拟阵对偶给出全部次数的相对实现同构。在串联或并联扩张下相对上同调次数整体加一，且无 Tate 扭转。正单纯形标架相容，图周期空间相同。
4. 若有多个拟阵连通分支，则另有紧支撑环面因子，单纯形标架下的图周期空间恰为各分支图周期空间的乘积张成。此时第 2 项对全对象的断言不照搬。

这里的图周期允许所有相对 de Rham 类。第 2 项解决了本范围内的全局代表问题。它给出的分母幂 $k$ 不固定。原题要求的物理类恰落在特殊的 $k=2$ 层，另有顶点度约束。

## 单项式映射

取 $T=\mathbb G_m^E/\mathbb G_m$，字符格 $L=\{u\in\mathbb Z^E:\sum u_e=0\}$，令
\[
 X=\overline{\{[x^b]_{b\in\mathcal B}:x\in T\}}\subset\mathbb P^{|\mathcal B|-1},
 \quad U=X\cap\{\textstyle\sum_b z_b\ne0\},\quad D=U\cap\{\textstyle\prod_b z_b=0\}.
\]
对拟阵同一回路中的 $i,j$，将该回路去掉 $i$ 后延拓为基，则换入 $i$ 可换出 $j$。故基差生成整个 $L$，给出稠密环面的同构，$P$ 在次数超平面内满维。对偶的连通分支划分相同。上述论证也适用于非图的基单项式集，不必假定 $X$ 光滑。

记 Brown 的光滑射影坐标爆破为 $B$，全环面边界为 $D_B$，极除子为 $Y_B$。由 [Brown §5–6](https://arxiv.org/abs/1512.06409v3)，$Y_B$ 避开闭正单纯形。每条环面轨道都含其上的非负实点，故任何轨道都不包含在 $Y_B$ 中。

将 $B$ 的扇与 $P$ 的法扇取共同光滑射影细分，所得环面簇记为 $\widetilde X$。也可先对单项式映射的图闭包正规化再作环面解消。两个映射在开环面上均为同构。在 $X$ 上超平面 $\sum z_b=0$ 不含任何环面轨道，因各面多项式均非零。两侧极除子的拉回都没有边界分量，因为边界素因子的像是轨道闭包，其一般点避开极除子。两拉回在开环面上一致，故在 $\widetilde X$ 上一致，记为 $Y$。两边的全环面边界的约化逆像也都是同一全边界 $\widetilde D$。

若 $f:(U',D')\to(U,D)$ 适当，在 $U\setminus D$ 上为同构，且 $D'=f^{-1}D$（按集合），则相对上同调拉回是同构。确实，记相应开嵌入为 $j',j$，适当基变换给出 $Rf_*j'_!\mathbb Q=j_!\mathbb Q$，在 $D$ 上逐点为零。对两个映射同时使用这一论证得到第 1 项。正域的推前在内部次数为一，新增各层都在相对边界中，故得标架相容性。更具体地，$X$ 的非负实部通过 $[z_b]\mapsto(\sum b z_b)/(\sum z_b)$ 与 $P$ 同胚。在每个面内部，这是限制到有效实对数坐标后严格凸的 log-sum-exp 的梯度。减去内点给出的线性函数后函数趋于正无穷，故解唯一且存在。紧性给出闭包上的同胚。

## 全局微分复形

设 $W=\widetilde X\setminus Y,\ D_W=\widetilde D\cap W$。由相对 de Rham 比较，
\[
 R_{G,\mathrm{dR}}\simeq R\Gamma(W,\Omega_W^\bullet(\log D_W)(-D_W)).
\]
可直接用边界各分支交的交错限制复形证明。局部在 $D_W=\{t_1\cdots t_s=0\}$ 处，把正则微分形式按 $dt_I$ 分解。含有 $dt_i$ 的项在第 $i$ 个分支上自动为零，其余要乘 $t_i$。每项的增广限制复形由坐标超平面的容斥正合性给出，核正是所写的对数复形扭转。此论证也说明其顶形式代表带零边界分量的相对类。

环面不变对数形式给出
\[
 \Omega^p_{\widetilde X}(\log\widetilde D)(-\widetilde D)
   =\mathcal O_{\widetilde X}(-\widetilde D)\otimes\bigwedge^p L_\mathbb Q,\qquad
 \mathcal O_{\widetilde X}(-\widetilde D)\cong K_{\widetilde X}.
\]
$Y$ 是射影超平面丛的拉回，故 nef，且因映射双有理而 big。对每个 $k>0$，Kawamata–Viehweg 消没给出 $H^{i}(\widetilde X,K_{\widetilde X}(kY))=0$（$i>0$）。可参看 [Mustaţă 的环面消没定理](https://arxiv.org/abs/math/0001142)。去掉有效 Cartier 除子是仿射开嵌入，允许沿 $Y$ 任意有限极阶的直极限与上同调可交换，故各项在 $W$ 上无高阶上同调。这里既没有要求 $Y$ 光滑，也没有把 $W$ 当成仿射簇。

写
\[
 A^\circ=\sum_{k>0}\sum_{a\in\operatorname{relint}(kP)\cap\mathbb Z^E}
 \mathbb Q\,x^a/\Psi^k .
\]
这是有理函数空间中的和，不是自由和。固定 $b_0\in\mathcal B$，用 $f=x^{-b_0}\Psi$ 作 Laurent 多项式。射线 $v$ 上 $f$ 的阶为 $\min_{b\in\mathcal B}\langle v,b-b_0\rangle$，其中不可能有不同字符在一般点相消。要求 $x^{a-kb_0}/f^k$ 在全边界各分量的阶至少一，就是
\[
 \langle v,a-kb_0\rangle> k\min_b\langle v,b-b_0\rangle .
\]
法扇各基准射线已给出严格内部条件，其余射线自动满足。乘回 $f^k$ 得环面上的正则 Laurent 多项式，各字符逐项满足阶条件。这证明全局复形是
\[
 A^\circ\otimes\bigwedge^\bullet L_\mathbb Q,\qquad
 d(g\eta)=\sum_{i=1}^d \theta_i(g)\,\ell_i\wedge\eta ,
\]
其中 $\ell_i=d\log t_i$ 为一组环面字符坐标对应的基，$\theta_i=t_i\partial_{t_i}$。Euler 导数保留内部空间，因为 $\operatorname{relint}(kP)+P\subset\operatorname{relint}((k+1)P)$。特别地，
\[
 (M_G)_{\mathrm{dR}}\cong A^\circ/\sum_i\theta_i A^\circ
 \tag{2}
\]
（乘定向体积形式）。这是全部相对上同调的表示，尚未取单纯形的最小商。正域上 (1) 绝对收敛，可由闭单纯形附近的正则性直接看出，也可由对数坐标上严格内点带来的指数衰减看出。

## 物理层

对有至少两个元素的连通拟阵，$0<a_e<k$ 对所有内部格点成立。故 $k=1$ 时无类，$k=2$ 时唯一候选为 $a=\mathbf1$。补树基多面体由 $x(E)=h_G$、$x(S)\ge h_S$（真子集）给出。这可由贪心算法验证，按任意线性泛函的系数降序对前缀取最小补树数，逐步扩展森林同时达到各前缀的下界。适当计入总和即得到所有支持不等式。由于满维，每个非空真集的条件在相对内部严格。因此 $a=\mathbf1\in\operatorname{relint}(2P)$ 当且仅当 $G$ 原始对数发散。反过来，满足原题严格条件的图必有连通图拟阵，否则对两个互补的非空分支并集相加即矛盾。此时 $x^{\mathbf1}\nu/\Psi^2=\Omega_G/\Psi_G^2$，正域积分为正，故其相对及标架类非零。

这把问题化为明确的跨图表示问题。式 (2) 对同一图给出所有类，分母二次的收敛层却仅一维。顶点度上界四仍须独立实施。

## 对偶及串并联

拟阵对偶把 $b$ 换成 $\mathbf1-b$。相应射影坐标重标号后两种 $X$ 相同，$U,D$ 也相同。正环面上的对应为逐坐标取逆。其对数坐标定向号为 $(-1)^d$，体积形式的符号相同，故 (1) 的带标架周期变为对偶拟阵的 $(k,k\mathbf1-a)$ 周期。此论证不要求平面性，若对偶也是图拟阵，便是图间的结论。

下面给出串联扩张的全部次数比较。在补树多项式中把 $x_e$ 换为 $x_1+x_2$，记所得对象带撇号。原来的基有两类，含 $e$ 的对应列向量 $u$，其余对应 $y$。新坐标为 $(u_1,u_2,y)$，其中在稠密环面上 $u_1,u_2$ 成比例。子式消失延伸到闭包，故 $\operatorname{rank}(u_1,u_2)\le1$。在 $U'$ 上令坐标总和恒为一。则有代数态射
\[
 p:U'\longrightarrow U,\qquad (u_1,u_2,y)\longmapsto (u_1+u_2,y)
\]
以及截面 $s_t(u,y)=(tu,(1-t)u,y)$，$t\in\mathbb A^1$。这些公式由一般点上的变量替换验证，故落入闭包，没有射影基点。特别是 $u_1=-u_2$ 的退化纤维没有被扔掉。

设 $S_i=s_i(U)$（$i=0,1$），并令 $V'$ 为下述闭集之并，每个 $j$ 对应原来的一项基单项式。

* 某个 $y_j=0$。
* 某个 $j$ 同时满足 $u_{1j}=u_{2j}=0$。

秩至多一给出 $D'=V'\cup S_0\cup S_1$，$S_0\cap S_1\subset V'$，$s_i^{-1}V'=D$。又有 $p(V')\subset D$。映射
\[
 (u_1,u_2,y)\longmapsto(\lambda u_1,u_2+(1-\lambda)u_1,y)
 \qquad(\lambda\in\mathbb A^1)
\]
保持 $U'$ 与 $V'$，从恒等收缩到 $s_0p$。保持闭包也可直接在一般点代入 $x_1\mapsto\lambda x_1,\ x_2\mapsto x_2+(1-\lambda)x_1$ 检查。故 $p^*$ 给出 $H^j(U,D)\cong H^j(U',V')$。对 $D'$ 的闭覆盖使用相对 Mayer–Vietoris 得到
\[
 H^j(D',V')=H^j(U,D)^{\oplus2}.
\]
在这些识别下限制映射为对角嵌入。三元组 $(U',D',V')$ 的长正合列因此按每个次数给出
\[
 H^{j+1}(U',D')\cong\operatorname{coker}\left(H^j(U,D)\xrightarrow{\mathrm{diag}}H^j(U,D)^{\oplus2}\right)
 \cong H^j(U,D).
 \tag{3}
\]
全程使用普通相对上同调，未将非适当映射 $p$ 的直像逐点换为纤维上同调。

在正域上，$(t,z)\mapsto s_t(z)$ 将 $[0,1]\times X_{\ge0}$ 送至 $X'_{\ge0}$。在内部由 $t=x_1/(x_1+x_2)$ 给出逆，因而基本类推前次数为一（按乘积方向）。侧边界落在 $V'$，两个端面给出 $(s_1)_*\sigma-(s_0)_*\sigma$。连接态射与同调边界对偶，故 (3) 按差映射识别单纯形。若只问绝对补空间，以上收缩已经证明 $U'\simeq U$。并联由拟阵对偶得到。细分保持连通性，因为新增两条边在同一回路，其他回路按原图扩张。初始双边图的 $U$ 为仿射直线，$D$ 为两点。由此所有连通串并联图的 $U$ 可缩，全部相对上同调集中于 $d$ 次且为 $\mathbb Q(0)$，正单纯形是单位标架。

作为细节检查，三边香蕉图对应的 $X=\mathbb P^2$，开集是 $\mathbb A^2$，边界是一般位置三条直线。相对二次只有 $\mathbb Q(0)$。这与 [Brown §9.3](https://arxiv.org/abs/1512.06409v3) 对中间两幅图的括注中额外的 $\mathbb Q(-1)$ 不一致，但与其图周期结论一致。可由旧单元的 [直接爆破矩阵计算](https://github.com/TheorySwampland/phi4-period/blob/57a549629788cb534299abb5bd03a0473756a24b/research/phi4-motivic-coaction/work/banana-reduction.md) 另查。本文的 $U$ 指单项式像上的仿射开集，光滑爆破模型的绝对补空间可有额外上同调；二者比较只用于相对对。

## 直和

若拟阵连通分支为 $C_1,\ldots,C_s$，则 $\Psi=\prod_i\Psi_i$，单元素分支的单项式按常数或坐标处理。每个分支选一标记元素分离尺度，在开环面上得到分支投影环面与 $s-1$ 个相对尺度 $\mathbb G_m$ 的直积。取各 $X_i$ 及尺度的 $(\mathbb P^1)^{s-1}$ 为乘积紧化。单元素因子 $X_i$ 为点。开环面上的零集来自各分支，乘积紧化中的相应除子仍不含任何轨道。共同细分与第 1 项同理，得到相对实现
\[
 H^\bullet R_G\cong \left(\bigotimes_i H^\bullet R_{C_i}\right)
 \otimes H^\bullet_c((\mathbb G_m)^{s-1}).
\]
单纯形对应各分支的正域与正尺度的直积。其次数 $d$ 泛函只读出每个分支的中间次数和每个尺度的 $H^1_c(\mathbb G_m)=\mathbb Q(0)$。后者可用 $(\mathbb P^1,\{0,\infty\})$ 的连接同态直接归一。所有别的 Künneth 项配零。这证明第 4 项，也解释了多分支时为何较高相对上同调不必消失。

## 使用范围

[Brown §6、§9.4](https://arxiv.org/abs/1512.06409v3) 给出有分子全局积分的收敛条件与图关系计划。[Tapušković §3](https://arxiv.org/pdf/2303.17534#page=22) 构造细分动机映射。这里的全次数收缩和内部格点复形限于常数图，依赖该情形的单一基多项式。旧单元已有共同环面细分的对偶候选。这里以基单项式像作共同目标，并明确保留退化纤维。结论未推及带质量与外动量的两个多项式情形。
