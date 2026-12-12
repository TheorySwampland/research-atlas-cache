# 介观迹对原格分离磁矩的伸缩导数

采用[格上微分](score.md)、[远端投影](projection.md)和[有号磁首项](../higher/signed.md)。取 $R=e^t$，$r$ 为奇整数，$N=R/r$ 足够大。固定 $A$，只用 $N\le(\log r)^A$。除去对全部固定矩阵 $H$ 成立的[投影上盖 (1)](projection.md)，本页只需关于 $I$ 的额外界
$$
   \|E[T_r(0;I)\mid\mathcal E_s]\|_2
           \le C_A(r/s)^3 N^{-\delta}
                  \qquad(r N^{1/2}\le s\le R),                     \tag{1}
$$
$\delta>0$ 为固定常数。这正是[径向收缩 (9)](spectrum.md)的输出。

取固定非负光滑概率窗 $\phi$ 支在单位球内。对互异的 $x_1,\ldots,x_n$，令
$$
 \begin{split}
  w_{x,t,\rho}(i)&=(\rho R)^{-3}\phi\big((i-Rx)/(\rho R)\big),\\
  B_x&=\sum_i w_{x,t,\rho}(i)\sigma_i,\qquad
  m_n(t,\rho;\mathbf x)=E\prod_j B_{x_j},\\
  C_n(t,\rho;\mathbf x)&=
        m_n(t,\rho;\mathbf x)/m_2(t,\rho;0,e_1)^{n/2}.
 \end{split}
$$
对固定有限多个构形，存在 $b,c>0$，使当 $\rho\asymp N^{-2b}$ 时
$$
        |\partial_t C_n|+|\partial_{\log\rho} C_n|
                                      \le C_A N^{-c} .              \tag{2}
$$
取 $b,c$ 时不依赖 $A$，允许常数和起始尺度依赖 $A$ 与有限组构形。对数半径微分在固定 $\rho$ 时取，$\rho$ 微分在固定 $t$ 时取。$r$ 只是估计 (2) 的工具。与 $R$ 的关系不需可微。

## 格上磁腿的移动

设 $g=g_{\lfloor R\rfloor}$。用固定比例的互不相邻小盒包住各窗，条件到各盒外，单腿绝对值至多 $C g$，用[全正臂](../core/wired.md)即可。单腿换成 $\partial_j^*\sigma_i$ 后费用为 $C g/R$，见[过镜差分界 (4)](../../20261211-conformal-locality/field/base.md)。故 $|m_n|\le Cg^n$，由二点下界还有 $m_2(t,\rho;0,e_1)\asymp g^2$。

记 $a_j$ 为 $Rx_j$ 的最近格点，取格上速度 $v$ 在每个窗内恒为 $a_j$。令 $\mathcal D_v m_n$ 表用 $v(i)\cdot\partial^*\sigma_i$ 逐腿替换后相加。则
$$
  |\partial_t m_n-\mathcal D_v m_n|
          + |\partial_{\log\rho}m_n|
       \le Cg^n\big(\rho+R^{-1}+R(\rho R)^{-3}\big).                \tag{3}
$$
事实上连续窗对 $t$ 导数为 $-\operatorname{div}_i(i w)$，对 $\log\rho$ 导数为 $-\operatorname{div}_i((i-Rx_j)w)$。将散度换成格上两格中心差分，误差权的绝对和至多 $CR(\rho R)^{-3}$，按单腿上盖支付。分部求和后剩余速度差至多 $C(\rho R+1)$，按单腿差分上盖即可。这里没有对 $g$ 求导。

## 将速度限制在探针之间

固定径向光滑截断 $\chi$，在单位球恒一，在二倍球外为零。写
$$
   h=N^{-b},\qquad L=N^b,\qquad
   v(i)=\chi(i/(LR))\,i
       -\sum_j \chi((i-a_j)/(hR))(i-a_j).
$$
$0<b<1/10$ 将再缩小。记 $H(z)=\nabla v(z)$ 为上述光滑公式的导数。除了一张半径 $LR$ 的外环和各个半径 $hR$ 的小环，它等于 $I$ 或零。小环上精确为 $H_{\rm in}((z-a_j)/(hR))$，其中 $H_{\rm in}$ 与标号、构形无关。它在各探针周围半径 $hR$ 内均为零。

在含速度支撑并留有 $LR$ 缓冲的大立方 $D$ 上，取[标准报告](score.md) $Y_i=Z_i+\sigma_i/k_r$ 及
$$
      F=\prod_j\left[(k_r/g)\sum_i w_{x_j,t,\rho}(i)Y_i\right] ,
$$
其中乘积按每个 $j$ 的整条腿取。各腿报告坐标互不相交。故
$$
    g^{-n}\mathcal D_v m_n=E[S_D(v)F].
$$
这是有限格上对信号逐腿微分，未将噪声也随速度移动。由 Wick 上盖，$\|F\|_2\le C\rho^{-n\gamma}$。事实上单腿的自旋费用至多 $C\rho^{-\gamma}$，噪声费用至多 $C N^{-3/2+\gamma}\rho^{-3/2}\le C\rho^{-\gamma}$。

按[单格替换](score.md)对顺序及网格相位平均。起始得分只读独立白噪声，与 $F$ 独立，故用中心化的增量配对。距速度支撑至少 $LR/2$ 的格只花任意负幂，由单格局域性对各个速度片相加，片数及局部范数仅为 $N$ 的固定幂。其余格可换到整空间，每格配对误差至多 $C_j N^{-j}$，任意 $j$。取
$$
              M=N^{1/8},\qquad T^{[M]}=T_r^{[M]} .
$$
下文说明对某个 $c_0>0$，
$$
  g^{-n}\mathcal D_v m_n=
   r^{-3}\sum_z E\!\left[T^{[M]}(z;H(z))
                         \prod_j(B_{x_j}/g)\right]+O_A(N^{-c_0}).
                                                                         \tag{4}
$$

以 $z$ 为心，在 $i=z+r u$ 写
$$
 r^{-1}v(i)=r^{-1}v(z)+H(z)u+
             \tfrac r2\nabla^2 v(z)[u,u]+E_z(u).
$$
首项系数为 $O(LN)$，由[平移误差 (5)](score.md)其费用低于任意对数幂。余项在 $u$ 坐标的值与一阶导数至多 $C(Nh)^{-2}(1+|u|)^3$，二次项系数为 $O((Nh)^{-1})$。对处在 $|z-a_j|\le hR/2$ 的格心，局部速度恒定，非恒定部分要越过至少 $hR/2$，任意幂局域性已足够。对其余格心，距探针支撑至少 $c hR$，所有项均可先截断在 $Mr$，误差任意幂小。于是报告窗中的噪声可独立积分掉。

说明二次项和余项的较精细费用。单格增量在除去显式系数后，均有所有固定范数的有界上盖及任意幂局域逼近，按[单格稿末节](score.md)的分片估计即可。截断量翻号偶、中心化。二次速度微分的增量在中心反演下还变号，因为向量作用的反演带一负号，$[u,u]$ 不变。按二幂半径对截断作差，分别应用[镜面增益](../../20261211-conformal-locality/fold/vector.md)与偶混合，同[远端投影 (4)](projection.md)，得到每格与 $F$ 的配对至多
$$
 C\rho^{-n\gamma}
   \left[(Nh)^{-1}(Nh)^{-1-2\alpha}+
                       (Nh)^{-2}(Nh)^{-2\alpha}\right].
$$
用 $E|\prod B_{x_j}/g|\le C\rho^{-n\gamma}$ 即足够。合计 $O((LN)^3)$ 格，取 $b$ 满足
$$
            b(5+2\alpha+2n\gamma)<2\alpha-1
$$
即有 (4)，并可同时用于参考二点。只需取 $A$ 固定后，在平移误差中选择足够高的对数幂。

## 主体和大环

对 $H(z)=I$ 的主体区域，用 $s=hR/4$ 时的 (1)，这时 $s\ge rN^{1/2}$。全部磁窗在相应外部，故 (4) 中这部分的绝对值至多
$$
              C_A (L/h)^3 \rho^{-n\gamma}N^{-\delta}
$$
加任意幂截断误差。再要求 $b(6+2n\gamma)<\delta$ 即可。

对大环上 $H(z)$ 的各项，先将 $T^{[M]}$ 投到以 $z$ 为心、半径 $LR/8$ 的格球面。截断支撑在球内，磁窗在外。由[投影上盖 (1)](projection.md)，每项二次范数至多 $C_A(r/(LR))^3$ 加任意幂截断误差。这里及以下如需更大对数幂范围，取 $2A+1$ 即可。相加后得到二次范数有界、翻号偶、中心化的局部函数，只读离原点至少 $cLR$ 的记录。同时各磁窗可先以半径 $c_{\mathbf x} R$ 的分隔面取条件均值。归一后它们的上确界均有固定上盖，仍在固定倍 $R$ 内。故偶混合给大环总费用 $C_A L^{-2\alpha}$。

## 小环只有一个共同系数

对第 $j$ 枚小环，以 $z$ 为心、半径 $hR/8$ 对每个 $T^{[M]}$ 取条件投影，同上得到该环的加权和代表 $U_j$。它翻号偶，$\|U_j\|_2\le C_A$，支在
$$
                  hR/2<|i-a_j|<3hR .
$$
各个 $U_j$ 是同一个格函数的平移。由于投影前的支撑在相应小球内，替换保持与所有磁窗乘积的配对。

把本窗 $B_{x_j}/g$ 以半径 $hR/4$ 的格球面取条件均值，所得 $M_j$ 上确界至多 $C g_{\lfloor hR\rfloor}/g$。其它窗分别投到固定倍 $R$ 的互不相交分隔面，所得乘积 $V_j$ 上确界至多 $C_{\mathbf x}$。所有替换经最近邻 Markov 性保持配对。按[奇磁首项 (2)](../higher/signed.md)，记 $L_{\rm mag}$ 为满足 $L_{\rm mag}(\sigma_i)=1$ 的磁泛函。对 $A_j=U_j M_j$ 及 $A_j=M_j$ 均有
$$
 E[A_j V_j]=L_{\rm mag}(A_j)E[\sigma_{a_j}V_j]
                                            +O_A(h^\eta).
$$
这里 $g/g_{\lfloor hR\rfloor}$ 与 $E|A_j|$ 中的倒数恰好抵消，$\eta>0$ 为磁首项余量。$L_{\rm mag}(M_j)=\sum_i w_{x_j,t,\rho}(i)/g$，由远端极限定义和塔式性质。该和乘 $g$ 后为 $1+O((\rho R)^{-1})$。

定义 $q(t,\rho,r)$ 为 $L_{\rm mag}(U_j M_j)/L_{\rm mag}(M_j)$，其中本窗中心也改为精确的 $a_j$。则 $|q(t,\rho,r)|\le C_A$，且它与 $j,\mathbf x,n$ 无关。确实 $|L_{\rm mag}(A_j)|\le C E|A_j|/g_{\lfloor hR\rfloor}$。窗心改动至多一格，权的绝对差之和 $O((\rho R)^{-1})$，在条件均值和磁泛函界中均保留此因子，故原比值只差 $O_A((\rho R)^{-1})$。于是单环配对为
$$
     E[U_j M_j V_j]=q(t,\rho,r) g^{-n}m_n+
                       O_A(h^\eta+(\rho R)^{-1}) .
$$
这说明为何要用同样的窗形、同样的 $\rho$ 处理参考二点。由 (3)、(4) 及各区估计，
$$
     g^{-n}\partial_t m_n=n q(t,\rho,r)g^{-n}m_n
                                             +O_A(N^{-c}) .
$$
除以参考二点的相应幂时 $q$ 精确消去，(3) 也已控制固定 $t$ 的窗宽变化，得到 (2)。
