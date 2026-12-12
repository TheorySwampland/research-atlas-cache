# 单边角上盖与同楔压力的符号

Lacia，ising-c2-08。采用[同楔乘积 (1)–(8)](product.md)、[逆长度 (1)–(4)](../cluster/rate.md)、[图分解 (3)–(7)](../cluster/graph.md)、[双簇刚性 (3)–(5)](../cluster/rigidity.md)及[角型与压力 (4)](../residue/commutator.md)的候选输入。下文只取居中、翻号偶部分。与[模群四分之一次幂](../pencil/midpoint.md)的差别是两槽可直接使用同楔，无需将压力移过模谱，并可计入真实伸缩导数。这里 $H=\mathsf M^2$，$\kappa=\Lambda^2$，$\mathcal J=8b\,\mathcal P$。全局角型使用伸缩不变直积分，两簇仅在有限紧中心支撑上计算，允许总质量无穷。

## 结论

取 $\mathcal V=\operatorname{Dom}\sqrt{1+A}$，$C$ 为[联络稿 (1)–(2)](../ward/connection.md)的 Hermitian 型，记
$$
      K[u]=i(C(Au,u)-C(u,Au)),\qquad
                     u\in\operatorname{Dom}(1+A)^{3/2}.
$$
设
$$
 \boxed{\quad
      \forall\epsilon>0\quad\exists c_\epsilon<\infty,\qquad
               K[u]\ge-\epsilon A[u]-c_\epsilon\|u\|^2 .
      \quad}                                                       \tag{1}
$$
则有
$$
 \boxed{\quad
              \mathcal P\le0,\qquad K\ge0 .
       \quad}                                                      \tag{2}
$$
第一式在[压力图](flux.md#压力的图延拓)$\mathcal G$ 上，第二式在上述角域上。故用[单边交换子排除](../pencil/sign.md)及其上游，可得 $d=0,\ q=0$。如果调换 (1) 中 $K$ 的符号，则 (2) 的两个号都调换，该方向没有这项排除结论。没有在 Ising 网证明 (1)。

## 从一侧得到联络的算子代表

只须某个 $d_0<\infty$ 满足 $K\ge-d_0(1+A)$。取 $L=1+A$，$E_j=\mathbf1_{\{2^j\le L<2^{j+1}\}}$。则
$$
                    C:\mathcal V\longrightarrow\mathcal N
                          \quad\text{连续}.                         \tag{3}
$$
证明在有限谱带上进行。由 $|C[u]|\le\|u\|\sqrt{A[u]}$，$C$ 在 $E_j$ 或相邻两带上的块范数至多 $C_0 2^{j/2}$。在单带上 $K$ 的块范数因而至多 $C_0 2^{3j/2}$。正型 $K+d_0 L$ 的 Cauchy 不等式给
$$
             \|K_{jk}\|\le C_1\,2^{3(j+k)/4}\qquad(j\ne k).
$$
若 $j\ge k+2$，由 $i(L_j C_{jk}-C_{jk}L_k)=K_{jk}$，
$$
   C_{jk}=-i\int_0^\infty e^{-t L_j}K_{jk}e^{t L_k}\,dt,\qquad
      \|C_{jk}\|\le C_2\,2^{k/2}2^{-(j-k)/4} .
$$
反向取伴随，同样不超过 $C_2 2^{k/2}2^{-|j-k|/4}$。以可和核作用于 $2^{k/2}\|E_k u\|$，即得 (3)。这一步允许 $K$ 的正部在底空间及 $\mathcal V$ 上均无一致上盖。

因此 $P_\xi=A+2\xi C+\xi^2$ 的算子域为 $\operatorname{Dom}A$，且 $K$ 在该域按 $2\Re\langle Au,iCu\rangle$ 图连续。由角带逼近 (1) 在此域仍成立。在[压力的 Fourier 表示 (4)](../residue/commutator.md#压力的-fourier-表示)中有 $K_\xi=K$，因 $2\xi C+\xi^2$ 的同向配对乘 $i$ 后实部为零。故采用 $\sqrt{A[u]}\le\sqrt{P_\xi[u]}+|\xi|\|u\|$，对紧正长度、质量光滑且有 $D_\lambda=\lambda\partial_\lambda$ 导数的波 $z$ 得
$$
       \mathcal J(z,z)\le
            8\epsilon\left(\|\mathsf M z\|^2+
                   \|\Lambda^{-1}(D_\lambda-\tfrac12)z\|^2\right)
                   +4c_\epsilon\|\Lambda^{-1}z\|^2 .                 \tag{4}
$$
这里 $\mathcal J$ 左端没有绝对值。不需在 $\mathcal V$ 上单独延拓 $K$。

## 两簇对角值

用同一右楔。取[逆长度稿的测试](../cluster/rate.md#两簇的测试)，第一簇为紧局域光滑测试，第二簇再作任意固定宽度的推进高斯卷积。两者均作几何伸缩紧窗磨光。写 $\partial_b X=[b,X]$。允许任意有限线性组合
$$
              y_R=\sum_i (\partial_b X_{1,i})
                             \tau_R(\partial_b X_{2,i})\Omega .
$$
以 $z_R=b y_R$ 代入[双簇刚性稿 (4) 及其证明](../cluster/rigidity.md#两簇的高长度片)。各普通图上盖、低长度消失及带逆长度的伸缩图上盖在有限和保留。该稿的光滑高片 $z_{R,h}$ 满足
$$
   \|\mathsf M z_{R,h}\|+\|\Lambda^{-1}D_\lambda z_{R,h}\|\le c,
        \qquad \|\Lambda^{-1} z_{R,h}\|\le c/L_0 ,
$$
这里 $L_0$ 是分解的长度阈值。按同一稿的有界长度截断及质量卷积逼近，(4) 可传给高片，只用式中各范数和 $\mathcal J$ 的原始图连续性。由[两端图分解](../cluster/graph.md)凡含低片的项在固定 $L_0$ 下趋零。因此先 $R\to\infty$，再 $L_0\to\infty$，最后 $\epsilon\downarrow0$，得
$$
        \limsup_R\, 8\mathcal P(y_R,b^3 y_R)
                     =\limsup_R\mathcal J(z_R,z_R)\le0 .             \tag{5}
$$
全程只用对角上盖，不需要对单边上盖作绝对值极化。下一节也适用于用任一固定正整数次 $\partial_b$ 代替每簇的一次导数，并将总 $b^3$ 换成任一固定非负整数次幂的情形。

## 从总光向导数取回单簇

用[同楔乘积 (7)](product.md#任意两端的加法)逐项计算 (5) 的极限，固定紧中心片后逐纤维求和再积分。总 $b^3$ 用乘积的 Leibniz 展开。在所得单簇配对中先撤去高斯，再撤去紧尺度磨光，见[光面迹双簇稿末两节](cluster.md#第二簇的推进高斯卷积)的单端图收敛。此处只对单簇取窄窗极限，故无需对 (5) 左侧取高斯宽度一致的估计。每簇原来含有 $\partial_b$，因为
$$
      \partial_b\alpha_s(X)=e^{-s}\alpha_s(\partial_b X),\qquad
      \partial_b\beta_s(X)=e^{-s}\beta_s(\partial_b X)
$$
分别适用于推进与伸缩，卷积次序可以相应调整。任意非负有界紧中心权 $F$ 可通过先把 $\sqrt F$ 乘到每个求和项的第一簇，再作尺度磨光得到。

固定一份紧局域单簇 $x=(\partial_b X)\Omega$，把两簇均取为它。对每项 $i$ 先让两簇沿 $v$ 正向作同一位移 $s_i\ge0$，再乘复系数 $c_i$。在给定纤维上，用 $E_b$ 表 $b$ 的谱测度。置
$$
      dn(t)=d\langle x,E_b(t)x\rangle,\qquad
      dp(t)=d\mathcal P(x,E_b(t)x).
$$
前者是有限正测度，后者是有限实符号测度。确实 $E_b$ 约化 $\mathcal G$ 图，$b$ 的谱投影对 $\mathcal P$ 自伴，且该型在 $\mathcal G$ 连续。可用有界自伴图表示和谱定理。两测度均无零点原子，因 $x$ 含一份 $b$，并有任意阶绝对矩，因 $b^j x\in\mathcal G$。令 $p*n$ 是这两份测度的加法卷积。于是 (5) 正好给出
$$
     \boxed{\quad
        \int_{[0,\infty)}
          \left|\sum_i c_i e^{is_i t}\right|^2 t^3\,d(p*n)(t)\le0
              \qquad\text{几乎每一纤维}.
          \quad}                                                    \tag{6}
$$
两簇的贡献相等，共同的正因子已除掉。确实每一对 $i,j$ 中，$\mathcal P$ 与普通内积的位移相位分别为 $e^{i(s_j-s_i)t_1},e^{i(s_j-s_i)t_2}$，导数为 $(t_1+t_2)^3$，两簇一般项相乘即得。先在有限中心积分用任意 $F$，再对有理 $s_i\ge0,c_i\in\mathbb Q+i\mathbb Q$ 取共同满测集，连续性给全部位移和系数。

将所有 $s_i$ 同加一常数不改变绝对值，故可用全实轴的频率。有限个指数的线性组合在有限测度 $t^3\,d|p*n|(t)$ 的二次空间中稠密。确实湮灭它们的向量给一份 Fourier 变换为零的有限复测度，故为零。由 (6) 得 $t^3 d(p*n)\le0$。原卷积在零点无原子，故 $p*n\le0$，总质量即
$$
                     \mathcal P(x,x)\|x\|^2\le0 .
$$
若 $\|x\|=0$ 结论仍成立。逐纤维积分即知 $\mathcal P(x,x)\le0$ 于全部这种单簇的有限中心测试。

若要求每簇有 $l\ge1$ 次 $\partial_b$，同样的推论给 $x=(\partial_b^l X)\Omega$ 上的符号。它们在居中偶部分的 $\mathcal G$ 中稠密。事实上对 $h_T(t)=T^{-1}h(t/T)$，$h$ 为正半轴紧支光滑概率窗，取
$$
       \left(1-\int h_T(t)e^{itb}dt\right)^l x .
$$
每个括号可提出一个 $b$，余下是向内平移从 $0$ 到 $t$ 的积分乘 $-i$。固定 $T$ 时仍是紧局域光滑测试。$T\to\infty$ 时由 $b$ 没有居中零谱及其与图的强对易，得图收敛至 $x$。见[双簇刚性稿末节](../cluster/rigidity.md#从双簇到全角空间)。再以有限中心投影穷尽，得到 (2) 第一式。

对正紧 $b$、光滑紧 $k$ 波及任意内部紧正长度、质量光滑测试，第一式给 $\mathcal J\le0$。由[角图的频率局部化](../residue/commutator.md#从物理图到全部角图)，在压力式中保留同一个方向的不等式，取 $\xi=0$，便得 $K\ge0$。这一最后步骤只在恢复整份直积分压力符号后进行。完成 (2)。
