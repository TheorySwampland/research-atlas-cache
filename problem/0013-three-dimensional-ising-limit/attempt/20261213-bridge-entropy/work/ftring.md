# 任意长的分层改键，磁荷的解析增量与平方可和误差

## 1　一个局部剂量小、总剂量可发散的结论

取题定精确临界自由格为参考，$E$ 表该期望。采用[有号首项 (1)–(2)][signed]、[单片复盘 (1)–(2)][sheet]、[稀疏环 (3)–(7)][ring]所用的磁投影和[临界端点 (1)](eyheat.md)及其候选前提。以下为纸面候选。旧稀疏环稿对固定单号增强和减弱给出两侧严格幂，本页要求同时处理任意长的有号剖面、解析性以及逐环扣除后的极限。

取格站 $o$，$r_j=D^j r_0$，$D$ 是充分大的固定整数，$r_0\ge1$。在距 $o$ 为 $[r_j,2r_j]$ 的环内放一片最近邻键 $E_j$，允许固定取整，任一半径 $1\le l\le r_j$ 的盒含键数至多 $C l^2$。$|u_e|\le1$，写
$$
 \mathcal D_r=r^2p_r,\quad
 W_j(z)=\frac{\exp(z\sum_{e\in E_j}u_e A_e/\mathcal D_{r_j})}
               {E\exp(z\sum_{e\in E_j}u_e A_e/\mathcal D_{r_j})},
 \quad A_e=\sigma_{e^-}\sigma_{e^+}.
$$
实数 $z$ 就是逐键改动 $z u_e/\mathcal D_{r_j}$。设 $B_n=\prod_{j\le n}W_j(z_j)$，$\ell$ 为真空远磁荷，$\ell(\sigma_o)=1$。定义
$$
       M_n=\frac{\ell(\sigma_o B_n)}{E B_n}
          =\lim_{|y-o|\to\infty}
              \frac{E[\sigma_o\sigma_y B_n]}{G(o,y) E B_n},
                  \quad M_0=1 .
$$
对充分小的常数 $a>0$，在 $\max_{j\le n}|z_j|<a$ 的复多圆盘上 $M_n$ 及分母无零，取原点为零的对数。常数与 $n$ 和所选各片一致。令
$$
         c_j=\mathcal D_{r_j}^{-1}
                   \sum_{e\in E_j}u_e\,\ell(\sigma_o(A_e-EA_e)).
$$
存在 $0<\theta<1$ 使实际增量满足
$$
  \boxed{\begin{aligned}
      \log M_j-\log M_{j-1}&=c_j z_j+R_j,\\
        |R_j|&\le C |z_j|\sum_{i=1}^j\theta^{j-i}|z_i|,\\
      |\partial_{z_i}\log M_n-c_i|&\le C\max_{j\le n}|z_j|
                                         \qquad (1\le i\le n).
  \end{aligned}}                                                    \tag{1}
$$
缩小一次共同圆盘即可同时有三式。特别 $z\in\ell^2$ 时
$$
          M_n\exp\!\left(-\sum_{j=1}^n c_j z_j\right)
                 \ \longrightarrow\ M_{\rm ren}\ne0 .              \tag{2}
$$
有限实剂量列中各片若有 $u_e\ge0$ 且 $\sum_{e\in E_j}u_e\ge c r_j^2$，则 $0<c_*\le c_j\le C$，由[临界端点](eyheat.md)对一近一远磁腿取极限，或[单片 (4)][sheet]的近短键输入。这时可取每一个 $\partial_{z_i}\log M_n$ 均在两个统一正数之间，背景允许任意正负。特别 $z_j=-a'/j$ 会使远磁荷趋零，$z_j=a'/j$ 使之趋无穷；若选择 $z_j=(-1)^j a'/(j c_j)$，则趋有限严格正数。这里总取 $a'>0$ 足够小，先取每个有限列的远磁极限。

## 2　归一化以后同时传递奇、偶两份壁函数

取 $\Sigma_j=\partial Q_{4r_j}(o)$ 和 $\Gamma_j=\partial Q_{\lfloor r_j/2\rfloor}(o)$，$Q$ 为最大范数盒。奇、偶各取一份壁函数。对 $\Sigma_j$ 上的奇函数 $P$ 用范数 $\|P\|_j=E|P|/g_{r_j}$、线性泛函 $l_j(P)=\ell(P)$，偶函数用 $\|P\|_j=E|P|$、$l_j(P)=EP$。两泛函范数统一有界，由[有号首项][signed]。参考向量分别为
$$
          p_j=E[\sigma_o\mid\Sigma_j]\quad\text{或}\quad p_j=1 ,
$$
均有 $l_j(p_j)=1$ 和统一有界范数。第零张壁用同一规则，恰好对应未受改动的内点及空插入。令
$$
              T_j(z)P=E[P W_j(z)\mid\Sigma_j].
$$
在零剂量时 $T_j(0)p_{j-1}=p_j$，且 $l_j T_j(0)=l_{j-1}$，后式对奇函数由任意远点分隔后取极限。

取 $l_{j-1}(P)=0$。有号首项在 $\Gamma_j$ 处给
$$
       \|E[P\mid\Gamma_j]\|_\infty
                    \le C D^{-\zeta} b_j\|P\|_{j-1},\quad
       b_j=g_{r_j}\ \text{或}\ 1                                  \tag{3}
$$
（分别对应奇、偶），因为奇首项与常数项均消失。对一般 $P$，分去 $l_{j-1}(P)p_{j-1}$ 后得到去掉 $D^{-\zeta}$ 的上盖。复函数分实虚处理。

在两壁间按最近邻分隔，$T_j$ 等于先取上述内预测，再乘
$E[W_j(z)\mid\Gamma_j,\Sigma_j]$，最后给定 $\Sigma_j$ 平均。中间因子按[单片 (1)][sheet]为 $1+O(|z|)$ 且解析。该输入的归一化证明给共同小盘的分母无零，也可直接由同稿的无条件对数级数得出。这里不估 $E|W_j(z)|$。故在相应算子范数下
$$
 \begin{gathered}
  \|T_j(z)\|\le C,\quad\|T_j(z)-T_j(0)\|\le C|z|,\\
  \|T_j(z)|_{\ker l_{j-1}}\|\le C D^{-\zeta},\qquad
  \|(T_j(z)-T_j(0))|_{\ker l_{j-1}}\|\le C|z|D^{-\zeta}.          \tag{4}
 \end{gathered}
$$
这些估计只用一片和两张壁，即使围住原点的所有改动合起来超出[稀疏改键 (1)][ann]的全局小量也有效。

## 3　收缩、导数和扣除

对 $l_{j-1}(P)=1$、$\|P-p_{j-1}\|_{j-1}\le1$ 写
$$
      b_j(z,P)=l_j(T_j(z)P),\qquad
      \Phi_j(z,P)=T_j(z)P/b_j(z,P).
$$
此处双参数 $b_j$ 表归一因子。由 (4)，$b_j=1+O(|z|)$，故可在共同圆盘内取对数。仿射超平面上的方向属于 $\ker l_{j-1}$，所以
$$
  \|\partial_P\Phi_j\|\le C D^{-\zeta},\quad
  \|\partial_P\log b_j\|\le C |z|D^{-\zeta},\quad
  \|\partial_z\Phi_j\|\le C .                                      \tag{5}
$$
最后一式在稍小盘由 Cauchy 得到。先令 $D$ 足够大取首个常数小于 $\theta<1$，再缩小剂量盘。由 $\|\Phi_j(z,p_{j-1})-p_j\|_j\le C|z|$，该映射把指定球送入下一球。自 $P_0=p_0$ 迭代得
$$
       \|P_j-p_j\|_j\le C\sum_{i\le j}\theta^{j-i}|z_i|,\qquad
       \|\partial_{z_i}P_j\|_j\le C\theta^{j-i}\quad(i\le j).
$$
奇、偶两次迭代的 $b_j$ 乘积分别是 $\ell(\sigma_o B_n)$、$E B_n$，由从内向外的最近邻分隔。故单步对数之差恰是 $\log M_j-\log M_{j-1}$。将两份输入各换为 $p_{j-1}$，差额由 (5) 支付，换后两个归一因子分别为 $\ell(\sigma_o W_j(z_j))$ 和 $1$。前者对数在零的一阶导就是 $c_j$，二阶余项由一致复盘控制。这证得 (1) 前两式。求第 $i$ 个导数时，第 $i$ 步误差用 $z$ 导数的 Lipschitz 界和 $P_{i-1}-p_{i-1}$ 估计（在稍小盘对 (5) 作 Cauchy），以后各步用 (5) 第二式乘传回去的 $\theta^{j-1-i}$。几何求和得第三式。(2) 用离散卷积的二次范数不等式，$\sum |R_j|\le C'\sum |z_j|^2$ 即可。

## 4　可补偿的磁幅与不能据此判定的体流向

这些估计还能实施精确补偿。对上述正片，将过去全部剂量固定，任给充分小的实目标 $v_j$，存在唯一小实 $z_j$ 使 $\log M_j-\log M_{j-1}=v_j$，且 $|z_j|\asymp |v_j|$。因为单步在零剂量时严格为零，导数有共同正下盖和上盖。故任意长、甚至持续回返的**受控磁幅**都可逐步制备。只追踪改动的总绝对值会遗漏 (2) 的抵消；但这种补偿只规定一枚磁荷，不能把它解释成已在原齐次模型上实现几何伸缩。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[sheet]: ../../20261211-conformal-locality/choice/seam/sheet.md
[ring]: ../../20261211-conformal-locality/choice/seam/ring.md
[ann]: ../../20261213-single-source-dynamics/work/annulus.md
