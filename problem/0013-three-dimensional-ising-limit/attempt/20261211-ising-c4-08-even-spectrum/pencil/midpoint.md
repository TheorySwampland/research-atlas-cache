# 用模群的四分之一次幂传递一侧压力界

本端 Lacia。以下复用[光面迹的有序延拓 (7)](../charge/flux.md)、[光面迹的两簇可加性 (1)–(2)](../charge/cluster.md)、[双簇真长度 (5)](../cluster/limit.md)、[两端分解](../cluster/graph.md)、[角型的精确读数 (4)](../residue/commutator.md)及这些稿件所列的候选前提。假设楔的模数据按[增广楔代数](../ward/algebra.md)与[推进图 (3)–(4)](../ward/domain.md)实施。下文均取翻号偶部分。可以在伸缩不变概率上读，也可以在总量无穷的不变测度的各有限紧中心窗上读。

## 结论

记 $H=\mathsf M^2$，$\Lambda=\sqrt\kappa$，$b$ 为 $v$ 平移生成元，$\mathcal J=8b\,\mathcal P$ 为压力的内部型。用[两端分解](../cluster/graph.md)的内部测试族 $\mathcal D$，即具有紧正长度支撑且在全部质量幂域中的波。假设对于每个 $\epsilon>0$ 有 $C_\epsilon<\infty$，使
$$
 \boxed{\qquad
    \mathcal J(z,z)\le
        \epsilon\|\mathsf M z\|^2+C_\epsilon\|\Lambda^{-1}z\|^2
                      \qquad(z\in\mathcal D).
     \qquad}                                                       \tag{1}
$$
这是**单侧上界**，不要求 $-\mathcal J$ 有同类上界。允许在穷尽全空间的各有限紧中心窗上分别使用 (1)，常数依赖该窗。则
$$
    \mathcal J(z,z)\le0\quad(z\in\mathcal D),\qquad
       K[w]=2\Re(iC)(Aw,w)\ge0
                   \quad(w\in\operatorname{Dom}(1+A)^{3/2}).        \tag{2}
$$
故在[一侧交换子稿](sign.md)的候选输入下，泄漏为零。若将 (1) 用于 $-\mathcal J$，则 (2) 的两个符号都倒转，此时没有上述排除结论。

(1) 还可换成[两端分解 (6)](../cluster/graph.md#质量平滑与长度截断)中去掉绝对值后的上确界条件，或只在下文 (6) 指定的测试上要求其左边的上极限非正。因而本页没有从双簇可加性本身推出 (1)。若已有 $C:\mathcal V_A\to\mathcal N$ 图有界，则角侧的
$$
       K[w]\ge -\delta\inf_{\xi\in\mathbb R}
                (A+2\xi C+\xi^2)[w]-c_\delta\|w\|^2
                     \qquad(\delta>0)
$$
在上述 $w$ 域上就给 (1)。确实此时每个 $P_\xi=A+2\xi C+\xi^2 I$ 都有算子域 $\operatorname{Dom} A$，且 $K$ 在该域上按 $2\Re\langle Aw,iCw\rangle$ 连续。用 $A$ 谱窗逼近后，可直接在[角型稿 (4)](../residue/commutator.md#压力的-fourier-表示)取 $K_\xi=K$，再积分。由 (1) 推 (2) 不需要此处的 $C$ 图界。

## 内部图和模群

先在一枚有限紧中心窗内作证，真空只在该窗取。用右楔 $W=\{u<0<v\}$，其模共轭为 $J$，模算子为 $\Delta=e^{-2\pi B}$，$e^{itB}b e^{-itB}=e^t b$。$J$ 将右楔送到反楔，保持 $b,H,\Lambda$，与横向平移对易。$H,\Lambda$ 也与 $b,B$ 分别强对易。真空上令 $H,\Lambda$ 为零。用 Hilbert 图
$$
   \|u\|_{\mathscr G}^2=
         \sum_{j=0}^2\left(\|H^j u\|^2+\|\Lambda H^j u\|^2\right).
$$
图完备性由逐个算子的闭性得到。在此图上取
$$
   \mathcal J(z,w)=
     \langle\Lambda H^2 z,\Lambda w\rangle
     -2\langle\Lambda H z,\Lambda H w\rangle
     +\langle\Lambda z,\Lambda H^2 w\rangle+8\langle z,H w\rangle .
$$
它是连续 Hermitian 型，内积右线性。该型在推进及 $e^{itb}$ 下不变，关于 $J$ 为实。其在 $\mathscr G$ 上的有界表示因而同 $B,b$ 的谱投影及 $J$ 对易。图嵌入交织 $B,b$ 的各酉群，所以也交织各自的有界谱演算。

若 $u\in\mathscr G$，$\Delta^{1/2}u=Ju$ 在底空间成立，则该式也在 $\mathscr G$ 中成立。确实 $B$ 的紧谱带投影后它是有界谱演算，穷尽时右侧在图中收敛。因此 $\xi=\Delta^{1/4}u\in\mathscr G$，$J\xi=\xi$，且
$$
                \mathcal J(Ju,u)=\mathcal J(\xi,\xi).               \tag{3}
$$
这里用图中 $B$ 的谱演算把一半幂各移给一端。底空间上对任何在两端均有定义、与 $B,J$ 交织的闭算子 $L$，有
$$
             \|L\xi\|^2\le\|Lu\|\,\|LJu\|=\|Lu\|^2 .
$$
下文只使用 $L=H^j$ 或 $\mathbf1_{\{\Lambda\le L_0\}}H^j$，后一式若乘积不闭就先截到有界 $H$ 谱带，再去带。后一种情形也可直接对 $H^j u$ 应用有界长度投影和模谱积分。

还要用沿 $v$ 的内向平移。对 $s\ge0$ 和 $\eta\in\operatorname{Dom}_{\mathscr G}\Delta^{1/4}$，
$$
       \Delta^{1/4}e^{isb}\eta=e^{-sb}\Delta^{1/4}\eta .             \tag{4}
$$
确实对 $0\le\Im z\le\pi/2$ 用 $e^{is e^z b}e^{izB}\eta$。前因子为收缩，故有连续边值并在开带全纯。在实轴上它等于 $e^{izB}e^{isb}\eta$。以紧 $B$ 谱带作第一槽，用实边界的唯一性及穷尽谱带即得 (4)。在 $s>0$ 时也有
$$
      \Delta^{1/4} b e^{isb}\eta
                       =i b e^{-sb}\Delta^{1/4}\eta
                  \quad(\eta\in\operatorname{Dom}_{\mathscr G} b).
$$
对 (4) 取差商，用闭性即可。这里同时要求 (4) 的原域。

## 两簇的实测试

取右楔有界、紧局域、经小的紧支光滑 Poincaré 卷积的翻号偶 Hermitian 算子 $A_*$。允许有限实线性组合。取两次 $v$ 导数的算子 $X$，令
$$
     x_0=i b A_*\Omega,\qquad x=X\Omega=i b x_0 .
$$
每次微分是共轭平移对实参数的微分，所得算子仍 Hermitian。$x_0,x$ 居中。两者及任意再乘的正整数次 $b$ 均在 $\mathscr G$。这是因为 $H=2ab-k^2$ 是平移多项式，且 $\sqrt b\,\Lambda\le\sqrt Q$，由[紧局域向量的 $Q$ 域](../ward/domain.md#紧局域向量的-q-域)即知。乘 $\sqrt b$ 时可用 $1+b$ 支配。记
$$
         \xi_0=\Delta^{1/4}x_0,\qquad \xi=\Delta^{1/4}x .
$$
两者在图中且 $J$ 实，由 Tomita 及 (3) 前的论证。

将 $X$ 复制一份，沿横向分开 $R$，写 $x_R=X\tau_R(X)\Omega$，$c_R=Jx_R$。在 $R$ 充分大时两算子类空，故乘积 Hermitian，$c_R$ 也正好为两份 $JXJ$ 构成的反楔测试。取 $s>0$，写
$$
          u_R(s)=i b e^{isb/2}x_R,\qquad
               w_R(s)=\Delta^{1/4}u_R(s).
$$
$u_R(s)$ 是右楔 Hermitian 算子的真空向量，因平移朝楔内。它在 $\mathscr G$ 内，每个 $\Lambda H^j u_R(s)$ 都存在，理由与单簇相同，允许图范数依赖 $R$。由[双簇极限 (5)](../cluster/limit.md#平移微分)及 (3) 后的夹估计，对任意固定 $j\ge0$ 和 $L_0<\infty$，
$$
     \|H^j w_R(s)\|=O_j(1),\quad
     \|\mathbf1_{\{\Lambda\le L_0\}}H^j w_R(s)\|\to0,\quad
                         \|\Lambda H^j w_R(s)\|<\infty .            \tag{5}
$$
最后一项只需逐个 $R$ 有限，按 (3) 前的图论证将图的阶数增加即可。

现用 (1)。[两端分解 (3)–(5)](../cluster/graph.md#质量平滑与长度截断)的低长度部分估计只用 (5)，凡含低片的项在 $R\to\infty$ 时消失。高片仅取两槽相同，所以可直接在其上用 (1)，无须极化 (1)。先令 $R\to\infty$，再将低长度分割点送到无穷，最后令 $\epsilon\downarrow0$，得到
$$
                \limsup_{R\to\infty}
                  \mathcal J(w_R(s),w_R(s))\le0 .                  \tag{6}
$$
同理在任意非负有界中心权下成立，将权的平方根乘在两端即可。

## 读出单簇压力

用 (3)、$Ju_R(s)=-i b e^{-isb/2}c_R$ 及[两端分解 (7)](../cluster/graph.md#回到光面迹)的同一外部计算，
$$
      \mathcal J(w_R(s),w_R(s))
               =-8\,\mathcal P(c_R,b^3e^{isb}x_R).                \tag{7}
$$
这里多出来的一个 $b$ 可乘到右端。具体地，先将 (3) 的右侧改为 $\mathcal J(Ju_R,u_R)$，左右平移都移入第二槽。两份 $i$ 产生负号。把两端各一份 $b$ 写为 $\sqrt b$ 与 $\sqrt b$，将剩下的一份 $b$ 移至第二槽，即为所引 (7)。没有对未经 $b$ 加权的 $x_R$ 假设 $\Lambda$ 域。

逐中心记
$$
 \begin{gathered}
      n(s)=\langle Jx,e^{isb}x\rangle
                         =\|e^{-sb/2}\xi\|^2,\qquad
      q(s)=\mathcal J(\xi_0,b e^{-sb}\xi_0),\\
      p(s)=\mathcal P(Jx,e^{isb}x)
           =-\tfrac18\mathcal J(Jx_0,b e^{isb}x_0)
           =-\tfrac i8 q(s).
 \end{gathered}                                                     \tag{8}
$$
$n$ 的等式由 (4) 及 $\Delta^{1/2}x=Jx$ 得到。$p$ 的第一步用 $x=i b x_0$，把一份 $b$ 与压力合为 $\mathcal J/8$，同 (7) 在正紧 $b$ 带计算后去带。最后一步用 $\Delta^{1/2}x_0=Jx_0$ 和 (4) 的导数。$q$ 实，因为 $\mathcal J$ 的表示与 $b$ 对易。

由[两簇可加性 (2)](../charge/cluster.md#结论)取 $m=3$，两簇相同，(7) 的极限正是
$$
          -8 i^{-3}\frac{d^3}{ds^3}\big(2n(s)p(s)\big)
                         =-2(nq)'''(s).
$$
各中心的乘积均在同一纤维中取。结合 (6) 对任意非负有界中心权的版本即知 $(nq)'''(s)\ge0$ 几乎处处。对每一给定测试先取正有理 $s$ 的共同满测集，再由 (8) 的光滑性得全部 $s>0$。$n$ 有界且它的正阶导数在无穷处趋零，$q$ 连同其各阶导数都趋零，由 $b^{j+1}e^{-sb}$ 的单变量上盖即可。三次使用单调性，得到
$$
       (nq)''\le0,\qquad (nq)'\ge0,\qquad nq\le0 .
$$
若 $x\ne0$ 则 $n(s)>0$。若 $x=0$，因 $x_0$ 居中且 $\ker b$ 只有真空，所以 $x_0=0$。故两种情形都给
$$
                \mathcal J(\xi_0,b e^{-sb}\xi_0)\le0
                                      \qquad(s>0).                  \tag{9}
$$
这同时在有限中心窗的积分图上成立。决定 (9) 的测试 $A_*$ 可在该窗中取任意共同紧定位、一致有界并用固定光滑窗的可测 Hermitian 族以及其有限实线性组合。

## 四分之一次幂后的图稠密性

在居中偶部分，向量 $x_0=i b A_*\Omega$ 的复张成在 $\mathscr G$ 中稠密。详证如下。先取外部 $(b,k)$ 正紧带光滑波和内部图向量的有限张量和 $z$。这些在该图中稠密，因为 $H,\Lambda$ 只作用在内部。令 $v=(i b)^{-1}z$，则 $v$ 在[压力延拓 (7)](../charge/flux.md#压力的图延拓)所用的图
$$
        \sum_{j=0}^2(\|a^j v\|+\|\sqrt Q\,a^j v\|)
$$
中。确实 $a=(H+k^2)/(2b)$，$Q=b(Y^2+\Lambda^2)$，$Y=i\partial_k$。由该稿的图稠密性，以复张成的 $A_*\Omega$ 逼近 $v$，可先作翻号平均。取 $S_\delta(b,k)$ 为沿 $v$ 坐标和横向的两份紧支光滑平移平均，第一份向楔内，二者均为趋向单位的概率平均。于是 $i b S_\delta$ 将上述图有界送入 $\mathscr G$。事实上展开 $b H^j S_\delta$ 时，各项为常数乘
$$
           b^{\ell+1} k^{2(j-\ell)} S_\delta\, a^\ell ,
                               \qquad 0\le\ell\le j .
$$
带 $\Lambda$ 时以 $\|\sqrt b\,\Lambda a^\ell v\|\le\|\sqrt Q\,a^\ell v\|$ 控制，余下的有界乘子只需 $b^{\ell+1/2}k^{2(j-\ell)}S_\delta$。固定 $\delta$ 先取逼近极限，再令 $\delta\downarrow0$，因 $S_\delta z\to z$ 于 $\mathscr G$，得稠密性。小平移平均仍为楔内紧局域光滑测试，或可在所用图中作有限和逼近。

令 $\mathscr X$ 为该 $x_0$ 的复张成。它在 $e^{itB}$ 下不变，因为推进保楔，$b$ 只多一实倍数。其像 $\Delta^{1/4}\mathscr X$ 仍在 $\mathscr G$ 中稠密。若 $y$ 与该像图正交，则对任一 $x_0\in\mathscr X$，它与全部 $e^{itB}\Delta^{1/4}x_0$ 图正交。由谱测度 Fourier 变换的唯一性，在任意有界 $B$ 谱带上可乘回 $e^{\pi B/2}$，故 $y$ 与该带的 $x_0$ 投影图正交。穷尽得 $y=0$。因 Hermitian 测试给出的 $\xi_0$ 都是 $J$ 实向量，取 $(1+J)/2$ 即得它们的实张成在 $J$ 实图中稠密。

固定 $s>0$，$b e^{-sb}$ 在 $\mathscr G$ 上有界，(9) 因而在整个 $J$ 实图上成立。该型与 $J$ 相容，两枚实向量之间的配对为实，故也在整个复图上成立。取任意非零的正紧 $b$ 带外部波，张量上任意内部图向量。外部权的期望严格正，故内部 $\mathcal J(z,z)\le0$。在逐窗使用时，以有限中心投影穷尽即可，因这些投影保持该图并与各内部算子对易。

## 回到角型

从 $\mathcal J\le0$ 出发，照[角型读数 (4)–(5)](../residue/commutator.md#从物理图到全部角图)将压力写成 $-4\int K_\xi$。紧支图逼近与缩小 Fourier 频段的论证只用型在三阶图的连续性，保留一侧符号即可。故 $K_\xi[u]\ge0$ 对每个实 $\xi$ 和 $u\in\operatorname{Dom}(1+P_\xi)^{3/2}$ 成立。取 $\xi=0$ 得 (2)。于是[一侧交换子稿 (3)、(5)–(8)](sign.md)先消去 $Cd$，再于有限不变片消去非零 $d$。

**剩余问题。** 实际网仍须证明 (1) 的单侧上界，或直接给 (6)。本页只把上界的方向固定下来。反向一侧只能给 $K\le0$，不能套用同一交换子排除论证。
