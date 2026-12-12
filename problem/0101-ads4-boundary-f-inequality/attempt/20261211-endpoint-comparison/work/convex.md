# 固定球半径的凸性与边界接触项

[原题](../../../problem.md)对几何响应只规定了光滑球泛函的条件。以下给出两个足以推出凸性的条件命题、一个有限墙估计和一个局域熵差的代数引理。尚未从题设推出全部输入。尤其要区分流态的局域体 QNEC、紫外楔上有限相对熵的凸性，以及去调节后形变核的接触项。

## 几何与所需的量

[Abate–Torroba，式 (4.7) 至 (4.14)](https://arxiv.org/html/2411.08961#S4) 给出独立 dS 理论的锥面论证。[Casini–Salazar Landea–Torroba，式 (5.13) 至 (5.15)、第 6、7 节](https://arxiv.org/html/2303.16935v2#S5) 解释为何有体理论时须补上体 QNEC。这里把两个几何步骤放到同一片 AdS 锥上。

取嵌入坐标 $(T,X,Z,W)$，其中 $X$ 是二维向量，$-T^2+|X|^2+Z^2-W^2=-L^2$。令

$$
n=p e(\varphi),\quad p=\sqrt{1-q^2},\quad 0<q\leq 1,\qquad
(T,X,Z,W)=\frac{L}{q}(-\sigma,n,s,s),\quad \sigma=\pm 1 .
$$

$\sigma=1$ 对应以边界 $T=0$ 的北极为顶点的过去锥。换成 $\sigma=-1$ 就是相反的时间方向，两套几何计算相同。固定 $(q,\varphi)$ 时 $s$ 是仿射参数，横截度规与它无关，

$$
d\sigma_{\perp}^2=\frac{L^2}{q^2}\left(\frac{dq^2}{1-q^2}+(1-q^2)d\varphi^2\right).
$$

把切写成 $s=f(n)$。圆切 $f=w=\ell/r$，$1<w<\infty$，$r=\ell\tan\gamma=\ell\sin\theta$。与[角能量笔记](geometry.md)对照，$w=\cosh t$，$q=1/v$，$W/L=C$。固定 $\ell$，以下的半径导数均保持同一流态与同一球半径。$SO(1,2)$ 作用于 $(T,X)$ 而保持 $Z,W$，故 $s/q$ 不变。将变换后的角变量重新记作 $n$，两个方向的圆切轨道可取为

$$
f_{i,\eta}(n)=w(\cosh\eta+n_i\sinh\eta),\qquad i=1,2.
\tag{1}
$$

在测地截断墙 $W=Lc$ 上，锥与墙的交集是 $T^2-|X|^2=L^2$ 的类空双曲面。锥面上只保留 $s\leq cq$，故圆切的角域是 $q\geq q_c=w/c$。在 $1<w<c$ 上墙保持式 (1) 的对称性。它不保持一般圆切的 AdS 楔模流。

记 $E[f]$ 为候选的零面模能差减熵差，圆切取 $D_\ell(r)=E[w]$。本节不要求 $E$ 为绝对相对熵。可先在体内仅使用流态自身的熵和能量校正。若以 $E=H-S$ 记号书写，所需的体能量局部原函数为

$$
H_c[f]=2\pi\int dA\int_{f(n)}^{cq} (s-f(n))\langle T_{ss}\rangle\,ds ,
\tag{2}
$$

其中 $f(n)>cq$ 时该生成线贡献取零。其体内二次核为 $2\pi\langle T_{ss}\rangle$ 乘对角测度。须用和区域熵匹配的规范生成元，若有改进、边缘或曲率响应，须在两项中配对。若另减去 UV 泛函，其在下述测试上的混合变分必须消失或已单独控制。仅从两个熵各自的强次可加性（SSA）推不出熵差的相同符号。式 (2) 只指定体内形变，不识别真实边界项或开角响应。

## 加权核

圆切处记 $K_w=E^{(2)}[w]$，以 $E(w)$ 简写 $E[w]$。将式 (1) 上的等式分别对快度求二阶导数，再对两个方向求和，

$$
\sum_{i=1}^2 K_w(n_i,n_i)=-\frac{2}{w}E'(w),\qquad
\langle K_w,1-n\cdot n'\rangle
=E''(w)+\frac{2}{w}E'(w)=\frac{r^2}{w^2}D_\ell''(r).
\tag{3}
$$

这里内积符号表示分布作用，$K_w(1,1)=E''(w)$。没有用球面对称性把依赖 $q$ 的一次核误当常数。权函数满足

$$
1-n\cdot n'=\frac{q^2+q'^2+|n-n'|^2}{2}.
$$

其在体对角上等于 $q^2$，故只用 SSA 不够。在边界对角 $\mathcal D=\{q=q'=0,\ \varphi=\varphi'\}$ 上则有二阶零点。

**充分条件。** 若去调节后的 $K_w$ 在 $\mathcal D$ 之外是正分布，且沿三维横坐标 $(q,q',\varphi-\varphi')$ 向 $\mathcal D$ 的缩放度小于 $5$，则 $D_\ell''\geq 0$。相关条件也可在 $w$ 的紧支撑光滑测试函数上以分布方式施加。

事实上，去掉三维横坐标尺度小于 $b$ 的邻域，所余加权积分非负。若核的缩放度小于 $d_*<5$，该邻域中乘了权函数的部分是 $O(b^{3+2-d_*})$。令 $b\downarrow0$ 即得结论。因此乘权后的分布延拓不允许有额外支在 $\mathcal D$ 的项。这里需要对**包括接触项的完整延拓**约束缩放度。若只知道离开 $\mathcal D$ 的核，添加 $\partial_{\varphi}^2\delta_{\mathcal D}$ 的任意倍数可以改变加权测试的符号。

离开对角，符号来自共同零面上的 SSA 与模能的局域性。在体内对角，若已知仿射零移的通常对角 QNEC，且没有更高阶导数接触，便得到上述正性。单知 $K_w(h,h)\geq0$ 对平滑 $h\geq0$ 成立还不够。例如 $K(f,g)=\int\nabla f\cdot\nabla g$ 有这个性质，也在支集分离时为零，但 $\langle K,1-n\cdot n'\rangle$ 可以为负。

## 有限墙与局域界

令 $p_c^2=1-w^2/c^2$，改用在截半球上非负的权

$$
M_c=1-\frac{n\cdot n'}{p_c^2},\qquad
\langle K_{c,w},M_c\rangle
=E_c''(w)+\frac{2}{wp_c^2}E_c'(w).
\tag{4}
$$

权在墙的对角精确为零。右侧算子对应的凸变量是 $R_c=\ell(1/w+w/c^2)$，因为 $R_c''/R_c'=-2/(wp_c^2)$。墙上交圈的实际半径乘以 $\ell/(Lc)$ 后为 $\rho_c=\ell\sqrt{1/w^2-1/c^2}$，与 $R_c$ 差 $O(c^{-2})$。若只取极限，直接使用式 (3) 的权也足够。

**有限墙命题。** 在任一 $w$ 紧区间 $J\Subset(1,\infty)$ 上，假设以下三点。

* 先做固定 $c$ 的 $a\downarrow0$ 重整化，定义协变的 $E_c$ 与其形变核。除 $q-q_c,q'-q_c,|\varphi-\varphi'|$ 都在 $O(1/c)$ 内的邻域外，核为正分布。允许有在加权测试上趋零的误差。
* 在该邻域以 $cq,cq',c(\varphi-\varphi_0),c(\varphi'-\varphi_0)$ 重标。每对相邻角片上的核，对重标后支集与有限阶光滑范数统一有界的测试函数的作用为 $O(c^\alpha)$，其中 $\alpha<1$。只掌握相应的加权下界也够用。
* $E_c(w)-A_c\ell/w$ 在 $J$ 上分布收敛于 $E(w)$，且 $A_c=o(c^2)$。可用 $A_c\rho_c$ 替代所减项。

则 $D_\ell''(r)\geq0$。证明只须按角长 $O(1/c)$ 用非负分割。近墙对角共 $O(c)$ 对相邻片，式 (4) 的权及其所有固定阶重标导数均是 $O(c^{-2})$，总误差为 $O(c^{\alpha-1})$。其余积分非负。式 (4) 对 $A_c\ell/w$ 的余量为 $O(A_c/c^2)$，对剩余分布可把导数移到测试函数上再取极限。若用式 (3) 的原权且只减去 $A_c\ell/w$，所减项精确消失，连 $A_c$ 的上界也可省去。

这个界允许单片上有 $\delta'$、$\delta''$ 和有限部分分布。有限墙交面是类空的，单纯指出边界维数为三，不能排除墙上空间形变的短距奇性。特别是 $|\varphi-\varphi'|^{-4}$ 乘二阶零点后仍不可积。固定 $a$ 时的估计若常数随 $a\downarrow0$ 发散，也还不满足命题。该命题避免交换两个调节极限。

### 适配零向位移的静态楔

有一个可用于证明单片界的几何事实。用 $\tanh\beta=1/w$，令

$$
T'=\cosh\beta\,T+\sigma\sinh\beta\,Z,\qquad
Z'=\cosh\beta\,Z+\sigma\sinh\beta\,T.
$$

圆切在 $T'=0$，北帽 $A$ 满足 $Z'\geq W\cos\theta$，$\sin\theta=1/w$。记 $x=(X,Z')$，取某片中心方位 $e_0$，$\delta=\kappa/c^2$，$\kappa>0$ 固定。定义

$$
\begin{aligned}
b_+&=(-\cos(\theta+\delta)e_0,\sin(\theta+\delta)),& b_-&=(0,0,1),\\
F_+&=b_+\cdot x-\sigma T',& F_-&=b_-\cdot x+\sigma T'.
\end{aligned}
$$

$B=\{F_+>0,F_->0\}$ 是静态楔。两零法向的内积 $m=1+b_+\cdot b_->0$，故可由 dS 等距变换带到标准静态楔。它的 boost 保持墙。在整个 $A$ 上有 $|X|\leq W\sin\theta$，故 $F_+\geq W\sin\delta$、$F_-\geq W\cos\theta$。从空间包含得到因果域包含。

在圆切上有精确式

$$
F_+=W\big[\sin\delta+\sin\theta\cos(\theta+\delta)(1-p\cos(\varphi-\varphi_0))\big],\qquad F_-=W\cos\theta .
$$

在 $q\asymp c^{-1}$、$|\varphi-\varphi_0|=O(c^{-1})$ 的片内，$F_+\asymp L/c$、$F_-\asymp Lc$。几何模向量的长度为 $2\pi\sqrt{2F_+F_-/m}=O(L)$。关键还在于让**位移**统一有界。保持 $\beta,\theta$ 固定，沿原锥改变 $s$，

$$
\partial_s F_+=\frac{L}{q}\big[\cosh\beta\sin(\theta+\delta)-\sinh\beta\big]=O(L/c),\qquad
\partial_s F_-=\frac{L}{q}(\cosh\beta+\sinh\beta)=O(Lc).
$$

故规范化的零坐标 $U=cF_+$、$V=F_-/c$ 与其位移均为 $O(L)$。另取 $Y=X\cdot e_0^\perp$ 与正交的类空坐标 $G$，则 $G^2=W^2-L^2-Y^2-2UV/m$。用 $\log(W/(Lc)),U/L,V/L,Y/L$ 作局部坐标，$-dW^2+dG^2$ 的大项相消，度规和有限阶导数统一有界。各估计在 $J$ 上一致。若只用颈部正立的外切半球，单位 $s$ 位移在其同时帧通常达 $O(Lc)$，会损失这一性质。

这证明了选择几何模估计所需外楔的可能性。尚须控制真正形变生成元的跨缝分解、模响应和 $a\downarrow0$ 极限。静态外楔本身不赋予 $A$ 几何模流。在 $w\downarrow1$ 时常数可变坏，所以先在开区间证明凸性。

## 有限差论证

还可完全避免二次形变核的边界延拓。下面列出一套不同的充分输入。

* 对所用的锥切，$E$ 满足式 (1) 的不变性与超模性 $E(f)+E(g)\leq E(f\wedge g)+E(f\vee g)$。共同零面上的 SSA 给 $-S$ 此性质。生成线上的局域积分和周长是格赋值，左右恰好相等。
* 写 $\Delta_h E(f)=E(f+h)-E(f)$。当 $h,g\geq0$ 且支集为体内紧集时有 $\Delta_h\Delta_g E(f)\geq0$。若只要求 $h$ 支集为体内紧集，可把 $g$ 分成靠近 $h$ 的紧支部分及与 $h$ 分离的部分，对后者用超模性。这个步骤在任意所用中间切上都要成立。
* 下述角向排序的锯齿列和圆心处的平滑逼近可传递 $E$ 的平均值。在边界交圈保持不变时，$O(q^2)$ 的形变截去越来越窄的边界层时，涉及的有限差收敛。圆切的 $E$ 连续。

取 $C=\cosh\eta$、$S=\sinh\eta>0$，让 $w e^{-\eta}>1$。对 $N$ 个等角方向用式 (1)，

$$
f_j=w(C+S p\cos(\varphi-2\pi j/N)).
$$

用逐点的最小、最大比较器将这些轮廓排序。每一步超模性保证总和不减。排序与 $q$ 无关，在 $p=0$ 的并列不影响结果。第 $j$ 大的余弦值与 $\cos(\pi j/N)$ 的差在所有 $\varphi$ 上是 $O(N^{-1})$，角斜率有界。由上述平均连续性，

$$
E(w)\leq \int_0^1 E\big[w(C+S p\cos(\pi x))\big]dx .
\tag{5}
$$

把 $x$ 与 $1-x$ 配对，令 $a=|\cos(\pi x)|$。取 $f=w(C-Sa)$、$h=wSa(1-p)$、$g=wSa(1+p)$。先把 $p$ 换成 $\sqrt{(p^2+\tau^2)/(1+\tau^2)}$ 使圆心平滑。因 $1-p=q^2/(1+p)$，可先截去 $h$ 的边界层，再传递混合增量的符号。于是

$$
E[w(C-Sap)]+E[w(C+Sap)]\leq E(w(C-Sa))+E(w(C+Sa)).
$$

结合式 (5) 得

$$
D_\ell(r)\leq\int_0^1 D_\ell\left(\frac{r}{C+S\cos(\pi x)}\right)dx .
\tag{6}
$$

右边自变量的平均严格等于 $r$，因为 $C^2-S^2=1$，方差在 $\eta\downarrow0$ 时为 $r^2\eta^2/2+O(\eta^4)$。式 (6) 直接推出凸性。若图像在某割线上方，可将割线加上很小的严格凹抛物线，再平移至从上方在开区间接触图像。此处式 (6) 与严格凹性矛盾。无需先假定二次可微。

在**有限**相对熵情形，另有一种推出混合增量的办法。假如任意有限分片的阶梯切上有超模性及每个单格平移的凸性，则格间混合增量由超模性控制，同一格的混合增量由凸性控制。把两增量依次按格拆开便得结论。若还有包含单调性和沿常量平移的有限凸性，可用上、下阶梯函数夹住连续轮廓，再以常量平移的连续性传递。这一版明确需要阶梯切的可用性。光滑切上的二次型正性不足以推出它。

对于减过周长的 $E$，不能沿用绝对量的包含单调性。式 (5) 要求的锯齿连续性也不会自动从光滑球泛函推出。例如一个角梯度平方项对最小、最大仍可满足格赋值恒等式，却能在斜率不趋零的序列中留下有限差。

## 局域熵差的夹逼

[Faulkner 的半侧模包含定理](https://arxiv.org/html/2611.11920v1) 处理共同表示中的正规态。允许扩展实数的凸性无法给处处 $+\infty$ 的相对熵规定有限部。这里研究一种直接传递局域熵差的机制。

### 有限切割

设两个比较系统在一个有厚度的局域区域 $X$ 以及两侧 $B_n,C_n$ 有相同联合态。$X$ 从外侧转给内侧，其余自由度可以任意归属。记内侧熵变化为 $dS$。SSA 和弱单调性给

$$
-S(X\mid C_n)\leq dS\leq S(X\mid B_n).
\tag{7}
$$

在纯的共同扩张上记剩余区域为 $D_n$，两端之差为

$$
W_n=S(X\mid B_n)+S(X\mid C_n)=I(X:D_n\mid B_n).
$$

另有一个只有普通互信息的界。对任意张量分解 $D_n=D_LD_R$，链式法则与纯态对偶性给

$$
\begin{aligned}
W_n&=I(X:D_L\mid B_n)+I(X:D_R\mid C_n)\\
&\leq I(D_L:XB_n)+I(D_R:XC_n).
\end{aligned}
$$

若两半可以分别远离 $XB_n$、$XC_n$，该式就很有用。人工分界与切口相交时，两侧和剩余层可能三者同聚，不能假定存在这样的几何分解。

于是两个系统的 $dS$ 之差受 $W_n$ 控制。这里 $W_n$ 只由共同局域态决定，未要求流态在整个 UV 楔表示中正规。若两个目标切恰好在同一零面，不宜假设两切之间的零片有独立张量因子。可先选一个共同的、稍向内类空推开的辅助切，再分别比较两次有厚度的增量，只在最后作差。须有共同的局域比较与相同的切割、缝合约定，特别是带约束场时。

### 有限矩阵读出的耗尽引理

给定递增的有限矩阵因子 $X_k$ 与一对代数 $B_n\subseteq N_n$，它们都与 $X_k$ 对易。令 $B_n\uparrow A$、$N_n\downarrow A$，典型情形为 $N_n=(X\vee C_n)'$。此处的上升指生成的 von Neumann 代数，下降指交。对同一态定义

$$
W_{n,k}=I(X_k:N_n)-I(X_k:B_n),\qquad W_n^{\mathrm{alg}}=\sup_k W_{n,k}.
$$

各互信息以相对于边缘乘积态的 Araki 相对熵定义，均不超过 $2\log\dim(\mathcal H_{X_k})$。假设下述共同标准表示条件或因子对偶条件成立，且 $W_0^{\mathrm{alg}}<\infty$。则

$$
\boxed{W_n^{\mathrm{alg}}\longrightarrow 0.}
\tag{8}
$$

先固定 $k$。上升代数的互信息由相对熵的单调收敛性质趋向 $I(X_k:A)$。下降代数也有该极限，条件和证明如下。令 $M_n=X_k\vee N_n$，$M=X_k\vee A$。矩阵分解给 $M_n\downarrow M$。要求同一向量 $\Omega$ 对 $M_n,M$ 循环分离，$M_0$ 上边缘乘积态由共同向量 $\xi$ 表示且忠实。必要时先在标准表示中核对这些条件。记相对 Tomita 算符为 $T_n$，即 $x\Omega\mapsto x^*\xi$ 的闭包。其图递减，交图正是 $M$ 的相对 Tomita 图。事实上 $T_n^*$ 在 $M_n'\Omega$ 上作用为 $y\Omega\mapsto y^*\xi$，由 $\langle x^*\xi,y\Omega\rangle=\langle y^*\xi,x\Omega\rangle$ 可核对此顺序。这里采用相对 Tomita 算符的对易代数定理，对易代数上的这一限制为伴随的核。因 $M_n'\uparrow M'$，有界强星逼近说明这些图的并包含极限伴随算符的一个核。取伴随即得交图的另一方向。图投影强收敛，其左上块为 $(1+T_n^*T_n)^{-1}$，所以对 $t>0$ 的预解也强收敛。令 $\Delta_n=T_n^*T_n$，则

$$
\langle\Omega,(t+\Delta_n)^{-1}\Omega\rangle-\frac{1}{1+t}
$$

非负且随 $n$ 不增。非负性来自 $\|T_n\Omega\|=1$，单调性来自预解的变分式。$n=0$ 的积分有限，支配收敛给所需下降连续性。故 $W_{n,k}\to0$。

当 $N_n,A$ 都是因子，且比较使用同一向量态时，还有更短的**因子对偶**证明，无须循环分离。对任一个这样的 $N$，记 $d=\dim\mathcal H_{X_k}$。包含 $N\subset X_k\vee N$ 的归一化矩阵偏迹的指数为 $d^2$，其归一化对偶也是在矩阵因子上作偏迹。可用矩阵单位的准基 $\sqrt d\,e_{ij}$ 核对指数，偏迹与其对偶在矩阵内酉群下不变。由 [Hollands，式 (14) 至 (16)](https://arxiv.org/pdf/2009.05024#page=5) 的熵恒等式，两个相对于偏迹的相对熵之和为 $2\log d$。每个相对熵都等于相应互信息加 $\log d-S(X_k)$。于是

$$
I(X_k:N)+I\big(X_k:(X_k\vee N)'\big)=2S(X_k).
$$

现在 $(X_k\vee N_n)'\uparrow(X_k\vee A)'$，对偶的上升收敛立即给出所需下降连续性。若输入为混态，可先选择共同纯化，并在该表示中重新核对代数的交与对易关系。

再处理一致性。对 $j<k$ 写 $X_k=X_j\otimes Y$。差

$$
I(X_k:P)-I(X_j:P)=I(Y:P\vee X_j)-I(Y:X_j)
$$

随 $P$ 的包含而递增。因此

$$
0\leq W_{n,k}-W_{n,j}\leq W_{0,k}-W_{0,j}.
$$

先选 $j$ 使右侧一致小，再取 $n\to\infty$，这就证明了式 (8)。本引理不把一个无限值拆成两个无限值的差。

若物理调节给出的 $W_n$ 正是该读出上确界，式 (7)、(8) 就能转递局域增量。若只能证明 $W_n^{\mathrm{alg}}\leq W_n$，方向不够。相接区域和全局扇区的另一种比较见[环带笔记](split.md)。

### 一个可直接识别的情形

在普通张量切割的纯态中，令 $V_\epsilon$ 为 $X$ 邻接 $B$ 的薄层，$X_\epsilon=X\setminus V_\epsilon$、$N=BD$。有精确式

$$
W-\big[I(X_\epsilon:N)-I(X_\epsilon:B)\big]
=I(V_\epsilon:D\mid C)\leq I(V_\epsilon:CD).
\tag{9}
$$

这由链式法则与纯态的条件互信息对偶性得到。假如 $X$ 是有正厚度的闭壳，$V_\epsilon$ 与 $CD$ 有统一正间隔，$X_\epsilon$ 与 $N$ 也分离，且分离区的物理互信息等于有限的代数互信息，则可在式 (9) 先传递正间隔量。再假设 $V_\epsilon$ 的递减代数交平凡，$V_\epsilon\vee CD$ 的交恰为 $CD$，并有上述标准表示条件。下降连续性使右端趋零。若 $X_\epsilon$ 可被 $X$ 中的有限矩阵因子耗尽，则由对矩阵读出的单调性得到所需物理宽度的上界。一般紧支撑位移在侧缘与原切收合，$V_\epsilon$ 会碰到 $C$，此证明不能直接用于那一情形。若薄层残留中心，交平凡也需另证。

### 跨缝矩阵元

还有一个独立的尾部估计。令 $\Omega$ 对 $A$ 循环分离，$L_0\in A$、$R_0\in A'$ 有界。对 $M>2$，

$$
\begin{aligned}
&\left|\langle R_0\Omega,
\boldsymbol{1}_{\{|\log\Delta_A|>M\}}\log\Delta_A\,L_0\Omega\rangle\right|\\
&\quad\leq M e^{-M/2}
\big(\|R_0\Omega\|\,\|L_0^*\Omega\|
+\|R_0^*\Omega\|\,\|L_0\Omega\|\big).
\end{aligned}
$$

大谱值一侧用 $\|\Delta_A^{1/2}L_0\Omega\|=\|L_0^*\Omega\|$，小谱值一侧用对易代数的 $\|\Delta_A^{-1/2}R_0\Omega\|=\|R_0^*\Omega\|$。所以若已有双侧模图收敛，此类矩阵元可直接传递。有界乘积的结论仍需跨越形变生成元的连续极限。

## 严格相关耦合与半球极限

[Casini–Testé–Torroba，第 2.4、2.5 节](https://arxiv.org/html/1611.00016#S2) 讨论通常局域理论的零面相对熵阈值。在边界维数三，二阶项可能带有 $\lambda^2 r\epsilon^{5-2\Delta}$，临界幂可伴随对数。$5/2\leq\Delta<3$ 时不能把处处无限的相对熵直接放进凸性不等式。这也不构成对普遍命题的反例。

若已知切口的局域短距展开，令 $y_a=3-\Delta_a>0$、$p_*=\sum n_a y_a>0$。对恒定源，耦合依赖的曲线局域项的典型形式为

$$
\left(\prod_a\lambda_a^{n_a}\right)\epsilon^{p_*+2j-1}
\int ds_{\mathrm{curve}}\,\mathcal I_{2j}
$$

并允许对数。采用局域、多项式、互补对称的切口调节时，正阶几何响应不产生新的耦合依赖发散。$j=0$ 为周长，边界锥上的周长恰是 $\int\ell\,d\varphi/f(e(\varphi))$。它是格赋值，圆切的值在 $1-r\partial_r$ 与 $\partial_r^2$ 的共同核中。墙上半径修正为 $O(c^{-2})$，故对 $O(c^{1-p_*}(\log c)^m)$ 的周长系数，固定正半径区间上的余项为 $O(c^{-1-p_*}(\log c)^m)$。这些是**局域项**的估计，不能代替物理熵差的收敛。

若沿一列调节确实有凸的 $D_j$，且 $D_j(r)-A_j r$ 逐点或分布收敛至有限连续 $D_\ell$，便可以在减去仿射项后传递差分或分布二阶导数。更弱地，直接在式 (6) 的平均亏量上证明收敛就足够。这里利用的是每个 $j$ 的真实不等式。没有任何有限比较序列时，局部展式本身不能赋予有限部凸性。

在固定 $\ell$ 下，小球 $w\to\infty$ 完全位于 $C\geq w$ 的渐近区。体能量一项有直接检验。用[几何笔记](geometry.md)中的径向压力 $P$ 及 $V_4=4\pi^2 L^4/3$，

$$
\begin{aligned}
N_c(w)&=-\frac{V_4}{2w}\int_w^c\frac{(C-w)^2}{C}P'(C)\,dC,\\
(1+w\partial_w)N_c(w)
&=V_4\left[\left(1-\frac wc\right)P(c)-w\int_w^c\frac{P(C)}{C^2}\,dC\right].
\end{aligned}
$$

若使用无墙剖面 $P(C)\to P_{\mathrm{UV}}$，先取 $c\to\infty$，所得绝对值不超过 $V_4\sup_{C\geq w}|P(C)-P_{\mathrm{UV}}|$，故小球极限为零。若压力依赖于墙，显式的 $P_c(c)$ 项须同墙能量一并处理。熵和共同切割的全局扇区仍须验证小球极限。通常的局部 RG 展开若只含消失的正次幂 $\lambda_a r^{y_a}$、曲率修正 $r^2/\ell^2$、伴随对数及周长，则给出所需的 $D_\ell(0^+)=0$。单有光滑球归一化不足以替代切口极限。

最后只需凸性和 $D_\ell(0^+)\leq0$。由割线斜率可得

$$
D_\ell(r)-rD'_{\ell,-}(r)\leq D_\ell(0^+)\leq0.
$$

若 $G(t)=D_\ell(\ell/\cosh t)$ 在 $t\downarrow0$ 有 $G(0)+bt^2/2+o(t^2)$ 的展开，则 $\ell D'_{\ell,-}(\ell)=-b$，所以

$$
\boxed{G(0)+b\leq0.}
$$

此处必须确认没有未消的线性尖点，且该 $b$ 确是所比较的开角二阶响应。凸性只保证单侧导数在扩展实数意义下存在。全过程的 $w$ 估计可先限于紧区间，因而没有在无限 boost 处调用统一楔界。

### 只要弦不等式时

[实时比较](pulse.md)只要求 $D_\ell(\eta\ell)-\eta D_\ell(\ell)\leq0$，其中 $0<\eta<1$。凸性和小球极限已经足够，不需要半球处的熵展开。更直接地，令 $D_k$ 是同一调节下尚未减周长的量，$\Phi_k(r)=D_k(r)-rD_k(\ell)/\ell$，半球取正确的单侧值。假设紧区间上的分布不等式为 $D_k''\geq-\nu_k$，其中 $\nu_k$ 是正测度。对 $0<b<r<R<\ell$，由一维 Dirichlet Green 函数得

$$
\begin{aligned}
\Phi_k(r)&\leq \frac{R-r}{R-b}\Phi_k(b)+\frac{r-b}{R-b}\Phi_k(R)
+\int_b^R G_{b,R}(r,v)\,d\nu_k(v),\\
G_{b,R}(r,v)&=\frac{(\min(r,v)-b)(R-\max(r,v))}{R-b}.
\end{aligned}
$$

若紧区间上的 $\nu_k$ 总质量趋零，且

$$
\liminf_{b\downarrow0}\limsup_k\Phi_k(b)\leq0,\qquad
\liminf_{R\uparrow\ell}\limsup_k\Phi_k(R)\leq0,
$$

则 $\limsup_k\Phi_k(r)\leq0$。这不要求 $D_k$ 减去任何线性项后收敛。若在实际闭区间上有连续延拓，$\limsup_k D_k(0)\leq0$，且 $\int_0^\ell v(\ell-v)\,d\nu_k(v)\to0$，则也可直接取 $b=0,R=\ell$。实际有限墙只给出 $r>\ell/c$，不可擅自取 $D_k(0)=0$。反过来，只有开区间的一致估计并不能排除半球端的边界层。

## 判定

固定 $\ell$ 的几何与有限差符号都成立。可以绕开绝对相对熵，但至少要有一条进入局域形变不等式并控制其边界延拓的论证。式 (3) 的缩放度判据、式 (4) 的单片界和式 (5) 的有限差连续性是几种可替代的充分输入。式 (8) 又把一种局域传递法的难点缩小到相接区域的物理耗尽与共同表示。现有光滑球假设及两篇锥面论文均未直接提供这些控制。因而这里没有得出原题全类的无条件凸性，也没有从发散相对熵推出其有限部的符号。
