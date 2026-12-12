# 平面切口的二次输运费用

取[平面响应稿](response.md)的全部前件。在固定弱信号 $s>0$ 和两份格表上只作通常二次最优输运，不加桥。令 $\mathsf P,\mathsf Q$ 为加噪报告的边际，$\mathsf P_i,\mathsf Q_i$ 为第 $i$ 块限制。令
$$
        \mathcal E_n(s)=
         \tfrac12\left[W_2^2(\mathsf P,\mathsf Q)
               -W_2^2(\mathsf P_A,\mathsf Q_A)
               -W_2^2(\mathsf P_B,\mathsf Q_B)\right]\ge0.            \tag{1}
$$
有限表可以任意补齐，新增纯噪声坐标用恒等耦合，费用不变。整表先收费再扣两半，三项未各自取极限。

**结论。** 两边各有切线时，$\mathcal E_n(s)$ 有有限极限 $\mathcal E(s)$，为零当且仅当两枚切线同律。当两枚切线首次不同的面矩为 $k$，用[首项稿](response.md)的 $M$，则
$$
 \boxed{\quad
     \lim_{s\downarrow0}\mathcal E(s)/s^{2k}
       = \frac{1}{2k\,k!}
              \int_{D^k\setminus(A^k\cup B^k)} |M|^2>0 .
 \quad}                                                             \tag{2}
$$
对 $k=2$，即 $\|\mathbf1_{A\times B}M\|^2/4$。对 $k\ge4$，每个含两半的标签构形权重相同，区别于[直径条件互信息 (1)](response.md)的二标签权重。

## 有限表的恒等式

全盘最优映射记为 $T$，两半各自的映射合记为 $F=F_A\oplus F_B$。所有导数的谱均在 $[m,M_0]$，$m=1-O(s^2)>0$，$M_0=1+O(s^2)$，沿用[有限网格稿 (2)–(3)](../transport/response.md)及其对边际的证明。$F$ 及逆可取处处定义的双 Lipschitz 版本，分别为凸势 $\phi,\psi$ 的梯度，$\phi,\psi$ 互为共轭且分块相加。$U\sim\mathsf P$，$V=T(U)$。最优费用的对偶等式及两份边际给
$$
 \begin{aligned}
 \mathcal E_n(s)
    &= E[\phi(U)+\psi(V)-U\cdot V]\\
    &= E\!\int_0^1
       \langle F^{-1}(V+\delta)-F^{-1}(V+t\delta),\delta\rangle\,dt,
            \qquad \delta=F(U)-V,\\
 \frac{E\|\delta\|^2}{2M_0}
    &\le \mathcal E_n(s)\le\frac{E\|\delta\|^2}{2m}.                 \tag{3}
 \end{aligned}
$$
第二行从 $\psi(V)-\psi(F(U))-\langle U,V-F(U)\rangle$ 积分得到。特别地，
$$
 \mathcal E_n(s)\le\frac1{2m} E\|T(U)-F(U)\|^2
      \le C\,D(F_\#\mathsf P\Vert\mathsf Q) .                         \tag{4}
$$
后一界把 $G=F\circ T^{-1}$ 作用在 $\mathsf Q$ 上。负对数密度的 Hessian 下盖为 $cI$。换元和分部积分给该熵至少为
$$
 E_\mathsf Q\left[\operatorname{tr}(DG-I)-\log\det DG+
                                  \tfrac c2\|G(V)-V\|^2\right] .
$$
$DG$ 是两正定导数之积，特征值全正，迹项与对数项之和非负。相应的上盖另需控制 $DT-DF$ 的 Hilbert–Schmidt 范数，不能直接倒推。

## 先剔除完整的线性解

用 $P,Q$ 表两协方差，$L=L_0(P,Q)$ 为[首项稿](response.md#线性校正)的高斯最优解。用 $P^\circ,Q^\circ$ 表去掉两跨区块的矩阵，$L^\circ=L_0(P^\circ,Q^\circ)$，这恰是两半高斯最优映射的直和。则
$$
         L-L^\circ\quad\text{在 Hilbert–Schmidt 范数下收敛}.          \tag{5}
$$
事实上 $P-P^\circ,Q-Q^\circ$ 有此性质，$P,Q$ 及其去跨区块的算子均在算子范数下收敛。逐层展开乘积、逆及正平方根的差即可，用[平面密度](../report.md)的过界积分及[数值极限稿](../transport/limit.md)的 Sylvester 估计。此步允许 $L-I$ 没有有限的极限平方和。

记误差 $a(U)=T(U)-LU$，$b(U)=F(U)-L^\circ U$。下面几段证明在联合极限中它们取值于 $H=L^2(D)$，且范数平方一致可积。对半盘或其他固定有限直线切口的子域，同一论证都成立。[单直径](../transport/disk.md)和[数值极限](../transport/limit.md)在求极限联合律与式 (12) 的导数尾时尚未使用旋转，只用域上的密度、协方差及曲率，可以直接限到半盘。

* 先在每个网格把桥强度取得充分大，使有限表上条件均值及导数与确定最优映射及其导数的二次误差都趋零。这样做依据[固定网格稿 (2) 的证明](../transport/response.md#固定网格的条件互信息极限)，并对同协方差高斯表作同样要求。纯噪声补空间上的条件均值与高斯线性项完全相消。[数值极限稿 (12)](../transport/limit.md)因而给对任意有限秩投影 $D_j\uparrow I$ 的界
$$
 \lim_{j\to\infty}\limsup_n E\|(I-D_j)(DT-L)\|_{\rm HS}^2=0 .
$$
这里用了两导数均自伴。整个平方范数一致有界，见[有限强度 Fisher 稿 (2)](../transport/fisher.md)。由翻号，$a$ 中心化，故 Poincaré 给相同的 $E\|(I-D_j)a\|^2$ 尾和一致二次矩。对 $b$ 的每一半在本半盘下使用相同证明即可。每一项的范数是 Lipschitz 常数一致的标量函数，曲率下盖或对范数平方再作 Poincaré 给一致四次矩。
* 在所有列中，$U$、$V$、$F(U)$ 的各个固定坐标联合极限唯一。前两者来自全盘的极限图像。第三者在每个半盘分别由该半的极限图像决定。联合紧性用可数测试基及各坐标二次矩。三个输出的固定坐标模型中，极限仍由 $U$ 决定。各算子对固定测试的范数收敛允许在此结论中扣去 $LU,L^\circ U$。再用上面的 Hilbert 范数尾与 (5) 得
$$
                 \delta=b-a+(L^\circ-L)U
$$
与 $U,V$ 的坐标共同收敛，$\delta$ 用强 Hilbert 拓扑，且 $E\|\delta\|^2$ 也收敛。线性项的尾方差上盖为 $C\|(I-D_j)(L^\circ-L)\|_{\rm HS}^2$，四次矩由同一 Lipschitz 论证。算子作用于极限白噪声始终按伴随在测试上定义。
* 为传递 (3) 的积分，只需固定 $t\in[0,1]$。对任意确定 $h\in H$，$F^{-1}(V+h)$ 的各固定坐标与前述变量有唯一联合极限。逐半分别证明。把 $V_i$ 用本区协方差平方根逆白化，所得边际依总变差趋于与标准高斯等价的律；此处 $i=A,B$。反向最优映射的固定坐标在该白化空间依标准高斯概率收敛到极限反向图像。确实图像的联合弱收敛、极限为函数及输入的总变差收敛给出这一结论，见[数值极限稿 (6)–(8)](../transport/limit.md)。固定 $h$ 换元为相应白化后的平移，确定向量按范数收敛。可先换成极限向量，误差由逆映射的 Lipschitz 界支付，再用固定高斯平移与原高斯等价。于是新增输出是本半极限输入的可测函数，联合极限唯一。额外的纯噪声坐标上取恒等逆映射。
* 将 $\delta$ 近似为依赖 $\delta$ 自身的有限值向量，可取大概率紧集的有限网格并避开分界的原子，集外截为零。平方误差由紧性及四次矩一致可积性任意压低。用 $F^{-1}$ 的统一 Lipschitz 性，(3) 的被积式 在期望中造成的误差至多为 $C(E\|\delta-\delta'\|^2)^{1/2}(E\|\delta\|^2+E\|\delta'\|^2)^{1/2}$。有限值情形只需上项固定平移和有限个坐标。最后用 $C E\|\delta\|^2$ 在 $t$ 上支配收敛。

这证明 (1) 有有限极限。若极限为零，(3) 使两半各自的映射与整盘极限映射几乎处处一致。于是 $V_A$ 只读 $U_A$，$V_B$ 只读 $U_B$。由[单直径稿末节](../transport/disk.md#保留直径两侧的可测性)的同时旋转、扇区分割与小片方差估计，两面迹同律，再恢复整个体场。反向，两律相同时全盘与各自半盘极限映射都是恒等，故 $E\|\delta\|^2\to0$。这给出不需桥强度的单直径判据。

## 弱信号的系数

先取 $k\ge4$。在[首项稿 (2)–(6)](response.md)的对角列上可同时要求 $\|L-L^\circ\|_{\rm HS}=o(s^k)$，由 (5) 的极限在同二点时为零。将 (6) 先用于全盘，再用于各半；某一半上第 $k$ 阶差即使为零，逼近也仍有效。写 $M_\times=\mathbf1_{D^k\setminus(A^k\cup B^k)}M$。则在全盘白化坐标 $x=P^{-1/2}U$ 中
$$
           s^{-k}\delta
               =-\nabla\!\left(\frac{I_k(M_\times)}{k\,k!}\right)
                              +o_{L^2}(1).                            \tag{6}
$$
把半盘白化向量写在全盘坐标上需作一步检查。每半白化是某个等距嵌入的伴随作用于 $x$，该嵌入为 $P^{1/2}\iota_i P_{ii}^{-1/2}$，其中 $\iota_i$ 是延零。它与 $\iota_i$ 相差 $O_{\rm op}(s^2)$。等距性使每个固定阶 Wiener 积分只需把每条腿乘该嵌入，以 (3) 的白化密度高矩界换律后误差仍为 $o(1)$。两个嵌入之间无需正交。其余线性因子在算子范数下都趋于恒等。由 Wiener 等距，
$$
      \lim s^{-2k}E\|\delta\|^2
                  =\frac{\|M_\times\|^2}{k\,k!} .
$$
配合 (3) 的 $m,M_0\to1$ 得 (2)。

若 $k=2$，由[Fisher 稿 (2)、(6)](../transport/fisher.md)，全盘及两半的 $a,b$ 二次范数为 $O(s^4)$，可先在固定表上取 $\lambda\to\infty$。该稿 (8) 的高斯展开给
$$
    L-L^\circ
     =\frac{s^2}2
       \begin{pmatrix}
        0 &(H_n-C_n)_{AB}\\
        (H_n-C_n)_{BA}&0
       \end{pmatrix}
       +O_{\rm HS}(s^4),
$$
其中 $C_n,H_n$ 是无噪声协方差。因 $P=I+O_{\rm op}(s^2)$，(3) 即给 (2) 在 $k=2$ 的式子。严格正性同[首项稿](response.md)。

## 缺口

(4) 只换成两半各自的最优映射作用后对真正联合律的相对熵，尚未证明它趋零。两边分区内的分布已经相同，跨切口的依赖仍可不同。单层过界互信息有界不会消去这个差。
