# 只控制角交换子的负部

本端 Lacia。采用[双侧角界的证明](../cluster/rigidity.md)、[每簇一次光向导数](../cluster/rate.md)、[推进高斯卷积的双簇加法](../charge/cluster.md#第二簇的推进高斯卷积)及[模群中点](midpoint.md)的候选上游。允许 02 的总量无穷回归测度。角界在所选的**整个**伸缩不变直积分上给出。

## 结论

令 $L=1+A$，$\mathcal V_A=\operatorname{Dom}L^{1/2}$，$C$ 为[真长度联络型](../ward/connection.md)中的 Hermitian 型。取
$$
      K(u,v)=i\big(C(Au,v)-C(u,Av)\big),\qquad
               u,v\in\operatorname{Dom} L^{3/2}.
$$
若有
$$
    \boxed{\quad
       \forall\epsilon>0\ \exists c_\epsilon<\infty\ \forall u,\qquad
              K[u]\ge-\epsilon A[u]-c_\epsilon\|u\|^2 ,
        \quad}                                                      \tag{1}
$$
则 $\mathcal J\le0$，$K\ge0$，从而 $d=0$。这里 $\mathcal J=8b\,\mathcal P$。本页不要求 $C$ 预先为算子，也不要求交换子正部满足任意小的相对型界。没有得到 $\mathcal J=K=0$，但对泄漏的排除已经足够。若改在 (1) 对 $-K$ 作假设，则只推出 $\mathcal J\ge0$、$K\le0$。

## 由一侧界取得角算子代表

只取 (1) 的一份固定系数，选 $c>0$ 使 $B_*=K+cL$ 为非负型。置 $E_j=\mathbf1_{\{2^j\le L<2^{j+1}\}}$，$j\ge0$，下标 $jk$ 表两带的块。由 $|C[u]|\le\|u\|\sqrt{A[u]}$，
$$
       \|C_{jj}\|\le C_0\,2^{j/2},\qquad
                   \|(B_*)_{jj}\|\le C_1\,2^{3j/2}.
$$
后式只用同一带内的 $L_j C_{jj}-C_{jj}L_j$，不需要正部上盖。相邻带合并也有第一式的同阶界。由 $B_*$ 正型的 Cauchy 不等式，$j\ne k$ 时
$$
       \|K_{jk}\|\le C_1\,2^{3(j+k)/4}.
$$
对 $j\ge k+2$，同[角型稿](../residue/commutator.md#优化频率)取
$$
       C_{jk}=-i\int_0^\infty e^{-tL_j}K_{jk}e^{tL_k}\,dt ,
        \qquad
         \|C_{jk}\|\le 2C_1\,2^{-(j-k)/4}2^{k/2}.
$$
反方向用伴随，所得界还多一份衰减。于是各带的算子范数在右乘 $L^{-1/2}$ 后受一份可和的差指标函数控制。在有限谱带和上用卷积界，再由型图稠密恢复，得
$$
                C:\mathcal V_A\longrightarrow\mathcal N
                         \quad\text{有界}.                         \tag{2}
$$
同一证明只需要 $K\ge-cL^{3/2}$ 或 $K\le cL^{3/2}$，这是此小节取得代表的充分条件，后文仍使用 (1)。

因此在 $\operatorname{Dom}A$ 上有连续的 $K[u]=2\Re\langle Au,iCu\rangle$（以算子图为准），(1) 也在该域成立。按[角型稿 (4)](../residue/commutator.md#压力的-fourier-表示)所用的每个 $P_\xi=A+2\xi C+\xi^2I$ 的算子域都是 $\operatorname{Dom}A$，且 $K_\xi=K$ 在所需域上一致。无需把 $K$ 先延到 $\mathcal V_A$。对紧正长度、全质量光滑且对数长度可微的物理波 $z$，照[双侧角界 (3)](../cluster/rigidity.md#加入一份几何伸缩导数)逐频率使用 (1)，得
$$
 \mathcal J(z,z)\le
      8\epsilon\left(\|\mathsf M z\|^2+
               \|\Lambda^{-1}(D_\lambda-\tfrac12)z\|^2\right)
                         +4c_\epsilon\|\Lambda^{-1}z\|^2 ,
           \qquad D_\lambda=\lambda\partial_\lambda .               \tag{3}
$$
第一项用 $\sqrt{A[u]}\le\sqrt{P_\xi[u]}+|\xi|\|u\|$。这里 $D_\lambda$ 只在正长度上取，记 $P_+=\mathbf1_{\{\Lambda>0\}}$。

## 使两端可用模谱夹估计

取[中点稿](midpoint.md#两簇的实测试)的两份右楔算子，均先经几何伸缩的实紧窗磨光，第二份再经实推进 Gaussian。两份都取两次 $v$ 导数，因而符合[逆长度 (3)–(4)](../cluster/rate.md)中每簇至少一次光向导数的要求。允许将 $v$ 导数放在磨光前，仿射换元时只多固定指数。取沿尺度流光滑的实中心截面作真空的系数，紧支在非固定开集。必要时将给定中心窗扩大固定的紧尺度区间。以 $X_1,X_2$ 表示这两枚 Hermitian 算子，暂记
$$
          y_R=X_1\tau_R(X_2)\Omega,\qquad
          y_R^h=\tfrac12(X_1\tau_R(X_2)+\tau_R(X_2)X_1)\Omega .
$$
下文允许把 $\Omega$ 换成上述中心截面。取实权保证 Tomita 关系。

第二簇有 Gaussian，故并未假定两簇在大 $R$ 时严格交换。实际对任意 $N$，
$$
 \begin{split}
     &\|b(y_R-y_R^h)\|_{\mathscr G}
                          +\|H^j b(y_R-y_R^h)\|\\
     &\hspace{2em}+
       \|P_+(1+\Lambda)^{-1}D_\lambda H^j b(y_R-y_R^h)\|
                                  =O_{j,N}(R^{-N}).
 \end{split}                                                        \tag{4}
$$
$\mathscr G$ 是[中点稿 (3) 前](midpoint.md#内部图和模群)的内部图，$H=\mathsf M^2$。确实，对推进积分中的参数 $r$，按[两簇加法 (14)](../charge/cluster.md#第二簇的推进高斯卷积)的定位估计，在 $|r|\le c\log R$ 时两簇严格类空，$c>0$ 取充分小。其余参数处，每个固定阶平移导数作用后的两种次序乘积都在同一抛物线楔中，抛物线系数的倒数至多是 $R,e^{|r|}$ 的固定多项式。由[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)及 $\sqrt b\,\Lambda\le\sqrt Q$，上述两个普通图项均受同类多项式控制。对 $D_\lambda$ 用[逆长度 (4)](../cluster/rate.md#伸缩微分)的换元，将它写成几何伸缩、推进、$kG/b$ 及常数项的线性组合，$G=bY$。$b$ 已乘在波上。各阶乘积导数仍受 $R,e^{|r|}$ 的固定多项式上盖，包括伸缩窗和中心截面的导数。对 $|r|\le c\log R$ 原交换子向量已为零，其导数也为零。Gaussian 在其余参数的尾支付任意固定的上述幂，得 (4)。同一图估计允许先在各固定 $R$ 做闭图积分。

于是可用 $y_R^h$ 替换 $y_R$。令 $s>0$，
$$
           u_R=i b e^{isb/2}y_R^h,\qquad
           w_R=\Delta^{1/4}u_R .
$$
总平移与内部导数对易，且朝楔内。$u_R$ 满足 $\Delta^{1/2}u_R=Ju_R$。由[逆长度 (3)–(4)](../cluster/rate.md)、(4) 及模谱夹估计，有
$$
 \begin{gathered}
    \sup_R\|H^j w_R\|<\infty,\qquad
       \|\mathbf1_{\{\Lambda\le L_0\}}H^j w_R\|\to0
                                  \quad(L_0<\infty),\\
     \|\Lambda H^j w_R\|<\infty,\qquad
     \sup_R\|P_+(1+\Lambda)^{-1}D_\lambda H^j w_R\|<\infty .         \tag{5}
 \end{gathered}
$$
第三项逐 $R$ 有限即够。末项的夹估计用 $D_\lambda+1/2$ 为内部伸缩的反 Hermitian 生成元，符号按伸缩方向，和 $B,J$ 交织。可先取 $H^j u_R$，再用该生成元的有界差商，最后对左边乘 $(1+\Lambda)^{-1}P_+$。或者直接在 $H^j u_R$ 的内部伸缩一阶图中把 $\Delta^{1/2}$ 移到另一端。输入在该图中逐 $R$ 有限，由 (4) 所用的全伸缩、推进、$kG/b$ 换元。加权向量的模谱夹估计只用加权两端的界。

## 一侧上盖及送回紧局域测试

对 $w_R$ 用[双侧角界 (4)](../cluster/rigidity.md#两簇的高长度片)的平滑高低片分解。(5) 正好给其各项输入。含低片的项由普通范数趋零。高片只需应用对角的 (3)。具体用该稿中的大端平滑截断和小时间质量磨光，先在紧带上得式，再在 (3) 的各图中去掉逼近。故
$$
            \limsup_R\mathcal J(w_R,w_R)
                  \le C(\epsilon+c_\epsilon/L_0^2) .
$$
先送 $L_0\to\infty$ 再送 $\epsilon\downarrow0$。按[中点稿 (7)](midpoint.md#读出单簇压力)把结果写成反楔与右楔的交叉配对。此时可把 $y_R^h$ 换回 $y_R$，因为 (4) 在 $\mathscr G$ 中比任意幂快，两槽各自的图范数只按 $R$ 的固定幂增长。所得上极限非正。

固定 Gaussian 和尺度窗时按[双簇加法 (14)](../charge/cluster.md#第二簇的推进高斯卷积)取 $R\to\infty$ 极限。结果为单簇配对乘积的三次导数，第二簇及反射仍带 Gaussian。再按该稿[末节](../charge/cluster.md#只给尺度光滑测试时)先将 Gaussian 缩窄，后将尺度窗缩窄，恢复两簇相同的任意原始紧局域测试。对任意有界非负紧支中心权，先对其平方根沿尺度流用实光滑紧窗逼近，乘在 $u_R$ 上。平方在有限扩大片上按一次范数收敛，单簇配对及各固定阶导数有统一上盖，故同样可在单簇式中撤去该磨光。如此得到原始测试的 $-2(nq)'''(s)\le0$，逐中心读，符号和因子同[中点稿 (8)–(9)](midpoint.md#读出单簇压力)。

最后直接接[中点稿的图稠密和角型恢复](midpoint.md#四分之一次幂后的图稠密性)，得到 $\mathcal J\le0$ 和 $K\ge0$。[一侧交换子稿](sign.md)遂排除非零泄漏。全过程只在已有 (1) 的整体上对伸缩光滑截面使用角界，没有要求单个中心纤维自身具备伸缩律。

**剩余问题。** (1) 尚未从 Ising 上游证明。结论强调仅有负部才会阻碍用双簇上界去掉压力的正部。
