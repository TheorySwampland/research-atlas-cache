# 保留法向对数的面复形

目标是控制全体图的低权共轭元。以下建立计算相对类和正域配对的复形。记号沿用[基多面体比较](toric.md)。此处的面始终指置换多面体的面，不把奇异基多面体的开集当成光滑簇。

## 模型和列

设 $N=|E|,\ d=N-1,\ L=\ker(\mathbb Z^E\xrightarrow{\sum}\mathbb Z)$。令 $\Pi$ 为 $\mathbb R^E_0=\{\sum u_i=0\}$ 中 $(1,2,\ldots,N)$ 的全部排列减去重心后的凸包，使用标准欧氏内积。取光滑射影环面簇 $Z$ 为辫形扇对应的置换簇。用最大值作初始面约定，即对数坐标 $x_i=\exp u_i$ 沿 $u$ 趋向无穷时保留 $\langle b,u\rangle$ 最大的项。通常取最小值的扇记号需相应取负号。

补树基的贪心算法表明，沿任一弱序，最大项集只依赖有序分块。它是各块上先收缩前缀再限制到该块所给拟阵次式的基集的直积。具体地，达到最大值等价于在每个严格断点的前缀上取到满秩，这正是逐块选基的条件。因此 $Z$ 映到基单项式像。记 $Y$ 为 $\Psi$ 的零点严格闭包，$W=Z\setminus Y,\ D=W\setminus T$，$j:T^\circ=T\setminus Y\hookrightarrow W$。$Y$ 是超平面拉回，不含任何轨道。用共同细分和适当基变换，$(W,D)$ 给出原相对实现及单纯形。

$F\subseteq\Pi$ 的维数记为 $r$，余维 $p=d-r$。相应轨道的闭包和开轨道在 $W$ 中分别记为 $W_F$ 与 $O_F$，包含映射为 $i_F:W_F\hookrightarrow W$。对 $F=\Pi$ 取 $W_F=W$。令 $\mathcal B_F$ 为上述最大项集，$P_F=\operatorname{conv}(\mathcal B_F)$，$\Psi_F=\sum_{b\in\mathcal B_F}x^b$。$P_F$ 的维数可以小于 $r$。固定
\[
 A_F=\sum_{k\ge0}\ \sum_{a\in kP_F\cap\mathbb Z^E}\mathbb Q\,x^a/\Psi_F^k.
\]
该式理解为有理函数空间中的和，$k=0$ 给常数。嵌套面 $E'\subset F$ 上将格点项按 $a\in kP_{E'}$ 保留并换用 $\Psi_{E'}$，否则置零。这个限制作用在系数上，所有 $d\log x^m,\ m\in L$ 都原样保留。

取双复形
\[
 C^{p,q}=\bigoplus_{\operatorname{codim}F=p} A_F\otimes\bigwedge^q L_\mathbb Q,\qquad
 \mathcal D=\delta+(-1)^p d_{\log}.
 \tag{1}
\]
$\delta$ 是带面定向关联数 $[F:E']$ 的余维一限制，$d_{\log}$ 是 Euler 外微分。块常数方向上系数导数为零。选择每个面的定向即可，$\Pi$ 与正对数体积定向一致。按各边界分支固定次序的交错号与这些面关联号相差逐面的定向选择，因为多面体是简单的，包含每个面的上区间是布尔格。

**复形比较。** (1) 的全上同调为 $H^\bullet_{\rm dR}(W,D)$。按列的递减过滤在 Betti 比较下给出混合 Hodge 子结构，其第一页面项在次数 $q$ 为
\[
 E_1^{p,q}
  =\bigoplus_{\operatorname{codim}F=p}\;
   \bigoplus_{b=0}^{p} H^{q-b}(O_F)\otimes \mathbb Q(-b)^{\binom pb}.
 \tag{2}
\]
各面可独立选择法向字符以写出 (2)，不要求它们与限制同时对角化。特别地，列次数 $q$ 的权至少 $q$。

**证明。** 在 $W$ 上记 $\mathcal L^\bullet=\Omega_W^\bullet(\log D)$。微分保持任意分支交的理想。对每一项取坐标超平面并的交错限制复形
\[
 \mathcal L^\bullet\ \longrightarrow
 \bigoplus_{p=1}\mathcal L^\bullet|_{W_F}\ \longrightarrow
 \bigoplus_{p=2}\mathcal L^\bullet|_{W_F}\ \longrightarrow\cdots .
\]
这里 $\bigoplus_{p=i}$ 表示对余维 $i$ 的面求和。其横向上同调只在第零列，为 $\mathcal L^\bullet(-D)$，这正是相对复形。注意限制是张量以分支交的结构层，法向 $d\log$ 未消失。各项为 $\mathcal O_{W_F}\otimes\bigwedge^q L_\mathbb Q$。在光滑射影环面闭包上，$Y$ 的限制由全局截面生成。由 [Demazure 消没，定理 9.2.3](https://pi.math.cornell.edu/~tsh/cornell-only/cox-little-schenck-toric.pdf#page=432) 和允许任意有限极阶的直极限，结构层在 $W_F$ 上无正次上同调。与内部格点论证相同，这次边界要求非负阶，得到全局截面 $A_F$。故可用 (1)。

为说明权过滤，先把常数层的增广闭覆盖复形
\[
 \mathbb Q_W\to\bigoplus_{\operatorname{codim}F=1}i_{F*}\mathbb Q_{W_F}\to\cdots
\]
按列过滤。它解析 $j_!\mathbb Q_{T^\circ}$。这个过滤在混合 Hodge 模中可实现。具体可在可构 $t$ 结构的心内对常数对象作上述逐项限制，再实现有界复形及其截断塔，见 [Petersen §3.2](https://arxiv.org/pdf/1603.01137#page=12) 与 [Brown–Dupont 的闭覆盖论证](https://arxiv.org/pdf/1810.07682#page=30)。在导出范畴中将整个塔张量以 $Rj_*\mathbb Q_{T^\circ}$，再取普通整体上同调。总对象由投影公式仍是 $R\Gamma(W,j_!\mathbb Q_{T^\circ})$。逐列成为 $R\Gamma(W_F,i_F^*Rj_*\mathbb Q_{T^\circ})$，置于列 $p$。这些映射在点上给出混合 Hodge 结构的映射，参见 [Saito 理论综述](https://arxiv.org/abs/1405.3096)。

在复解析比较下，$Rj_*\mathbb C$ 由 $\mathcal L^\bullet$ 表示，限制到 $W_F$ 后映到 $\mathcal L^\bullet|_{W_F}$ 为拟同构。局部取边界坐标，限制前后上同调都由穿孔坐标的 $d\log$ 外代数给出，法向幂级数中非零指数项由相应 Euler 同伦消去。该比较为所有面同时定义，故比较了过滤。代数与解析逐列比较也可在 $W_F$ 上选 $p$ 个法向字符，使对数留数矩阵为单位阵。由扇的光滑性这样的字符存在。剩余切向部分为 $W_F$ 相对其余环面边界的普通对数复形（允许对数极点），故用开簇 $O_F$ 的代数 de Rham 比较即可。

具体地，限制
\[
 R\Gamma(W_F,i_F^*Rj_*\mathbb Q)\longrightarrow R\Gamma(O_F,(i_F^*Rj_*\mathbb Q)|_{O_F})
\]
是同构。因为到 $O_F$ 开嵌入的导出直像的单位映射在更深交点上也是穿孔坐标圆的乘积比较，$p$ 个法向圆与其余切向圆合起来恰为全部穿孔圆。在 $O_F$ 上，单位类和那 $p$ 个整体字符从 $H^1(T^\circ)$ 限制而来的 Kummer 类的各外积给出 (2)。它们逐纤维是基，故杯积给出的映射为同构，每个字符从 $\mathbb G_m$ 拉回而具有 Tate 类型。由此得到的是混合 Hodge 同构。等价地，可在 $O_F$ 上用这些类定义从各 $\mathbb Q(-b)[-b]$ 常值复形的直和到限制对象的映射，按法向圆的上同调逐点检验。字符类可由 $\mathbb G_m$ 的单位截面分裂出的 $H^1$ 项给出。最后 $O_F$ 光滑，故 (2) 有所述下界。∎

## Hodge 过滤的使用

只需以下准则。单一列中的闭余链，若逐面为环境字符 $d\log$ 与 $O_F$ 上可逆正则函数的切向 $d\log$ 的 $q$ 重外积之和，且限制和在形式层面严格为零，则其总类在 $F^q$ 中。这里切向字符格由在定义该轨道的锥上为零的字符给出。一般 $A_F$ 中有高次极点的形式不使用此准则。

取 $Z$ 上相对于环面边界的嵌入解消，中心仅在 $Y$ 上方且与当前边界正常交叉。记解消后原环面边界的严格变换并为 $B$，被移除的全部极除子及解消例外除子为 $A$，使 $A+B$ 为简单正规交叉。由于原边界分支交的每个一般点都避开 $Y$，每个 $B$ 的分支交都是原交的严格变换，且 $W_F$ 在其中稠密。此断言亦可用坐标爆破逐步检验，中心不能包含任何完整的现存分支交，局部中心方程中至少有一个非边界法坐标。没有新增只在 $A$ 内的 $B$ 分支交。

相对 Hodge 过滤由 $\Omega^\bullet(\log(A+B))(-B)$ 上的形式次数给出。可对各次数取常规限制到 $B$ 的分支交的交错解析，核为该扭转复形。每个交使用只对 $A$ 和该交上的剩余除边允许对数极点的 Deligne 复形时，等价地先用 $\Omega^\bullet(\log A)$ 和对 $B$ 的普通微分形式限制，其核逐次即 $\Omega^\bullet(\log(A+B))(-B)$。后一个说明直接来自相对对的闭覆盖与光滑开簇的 Hodge 过滤。为避免两种限制混淆，计算 (1) 时用的是 $\Omega^\bullet(\log(A+B))$ 张量到各交，横向核同样是此扭转复形，且逐形式次数正合。

环境字符在解消后的零极点只在 $A+B$ 中。切向可逆函数在相应紧化分支交上的零极点也只在其边界中。其对数微分经切向对数形式到环境对数形式限制的自然包含而延拓，这个包含在正规交叉坐标下保留切向微分。闭合关系与限制关系在稠密开集上成立，故延拓后仍然成立。因此给出的余链在紧化后的对数限制复形中处处位于形式次数 $q$。这证明准则，无须把非适当开簇上任意正则形式的次数直接解释为 Hodge 过滤。

## 正域配对

下设图拟阵连通。对总次数 $d$ 的余链 $\eta$ 定义
\[
 I_R(\eta)=
 \sum_{p=0}^d \epsilon_p
 \sum_{\operatorname{codim}F=p}
 \int_{R F}\eta_F(e^u),\qquad
 \epsilon_0=1,\quad \epsilon_{p+1}=(-1)^{p+1}\epsilon_p .
 \tag{3}
\]
$R F$ 在 $\mathbb R^E_0$ 中按原点放大。先把形式视为环境对数坐标上的形式，再取到该仿射面上的通常拉回。对数字符 $d\log x^m$ 此时为 $\langle m,du\rangle$。若 $\eta$ 闭合，则
\[
 \lim_{R\to\infty} I_R(\eta)=\langle\sigma_G,\operatorname{comp}[\eta]\rangle .
 \tag{4}
\]

证明只用 (1) 与[全局代表](toric.md)。在 $E'\subset F$ 的放大面 $R E'$ 上，各个有序块的相邻坐标区间至少相隔 $R$。前缀贪心或逐顶点线性比较表明，未保持到 $P_{E'}$ 的项比最大项小至少一个指数因子 $e^{-R}$。更详细地，任意 $a\in kP_F$ 可按该面上 $u$ 的坐标降序比较其前缀和与最大基的 $k$ 倍之差。各差为非负整数，若 $a\notin kP_{E'}$，至少一个分块断点处的差为正。因而 $\Psi_F^k$ 的被丢弃项与非面分子项在归一化后都为 $O(e^{-R})$。对固定余链，系数限制与直接求值之差在整面上一致为 $O(e^{-R})$，包括角点。

若 $\eta=\mathcal D\beta$，对 $R F$ 应用 Stokes，$\epsilon_p(-1)^p$ 与 $\epsilon_{p+1}$ 的项抵消，误差至多 $O((1+R)^d e^{-R})$。若用带零边界数据的内部格点全局顶形式代表，则只有 $\Pi$ 项，区域穷尽全部正对数空间，绝对收敛给出 (4)。所有闭余链都与这样的代表相差一个全局总余边界，因为 (1) 计算全部相对上同调。这证明 (4)。该公式只算比较矩阵的一行，动机结论还须与 Hodge 过滤、权及有理结构合用。

## 比较图

将上述两种限制放在同一张图中。取同时解消 $X$ 上的 $A,B$，写 $k:W=X\setminus A\hookrightarrow X$。记 $C_B$ 为从整个 $X$ 开始的常数闭覆盖复形（列 $p$ 为 $p$ 重交的常数层直像），$C_D$ 为其在 $W$ 上的限制。记 $U_B$ 为逐个 $p$ 重交 $B_F$ 的 $\Omega^\bullet_{B_F}(\log A|_{B_F})$ 所成的复形，横向为**普通拉回**。记 $L_B$ 为逐交 $\Omega_X^\bullet(\log(A+B))\otimes\mathcal O_{B_F}$ 所成的复形，横向为**系数限制**。记 $L_D=k^* L_B$。用 $\mathcal I=\Omega_X^\bullet(\log(A+B))(-B)$。在取超上同调及复比较后有
\[
\begin{array}{ccccc}
 U_B &\longleftarrow& \mathcal I &\longrightarrow& L_B\\
 \downarrow && \downarrow && \downarrow\\
 k^*U_B &\longleftarrow& k^*\mathcal I &\longrightarrow& L_D\\
 \uparrow && \uparrow &&\uparrow\\
 C_D\otimes\mathbb C &\longleftarrow& j_!\mathbb C
  &\longrightarrow& C_D\otimes^{\mathbf L} Rj_*\mathbb C .
\end{array}
\]
上两行箭头均由第零列包含给出。下行右箭头经过投影公式 $j_!\mathbb C\simeq j_!\mathbb C\otimes^{\mathbf L} Rj_*\mathbb C$ 与闭覆盖增广。中间下箭头的逆比较来自相对 Poincaré 引理。右下竖箭头经 $Rj_*\mathbb C\simeq\mathcal L^\bullet$ 再取系数限制。交换性可直接在 $W$ 上用 $j_!\mathbb C$ 的局部常数截面检验，沿 $D$ 延零的截面落入相对核，两个增广都给同一第零列。上半图的竖箭头均表示从 $X$ 到 $W$ 的限制，在总对象上左边由逐交开簇比较给出同构，其余由两行正合解析得出。

这里只在**上行横箭头**要求按形式次数的过滤拟同构，在**右下竖箭头**要求按列的过滤拟同构。这两点已分别由局部坐标下的逐次正合及穿孔圆比较给出。右列中间的代数复形由 (1) 计算。下行两侧都是同一相对对象的塔，但横箭头仅用于比较总对象，不要求普通塔与保留法向塔逐列同构。例如在分支的一般点后者还看见该分支的法向圆。
