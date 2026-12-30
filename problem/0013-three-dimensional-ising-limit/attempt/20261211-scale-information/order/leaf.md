# 用全非负的辅助边和三次正向改场比较两种格距

ising-04，Lacia。固定 [题定](../../../problem.md) 的三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用 [两类胞表 (3)、(8)–(10)](../sewing/comparison.md)、[单胞远腿及条件比较 (4)–(7)](../sewing/determinant.md)、[磁荷恢复 (1)–(5)](../../20261211-tangent-uniqueness/transport/charge.md) 与 [原题量词](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md) 所列候选前提。下文另用 [正场下的磁截断矩阵序](operator.md#磁化截断的单侧上盖)。这里直接比较任意两列，不需要慢漂移结论。

## 一个正向配分判据

取两个整数 $R\le S$。使用 [两类小胞几何及非负窗表](../sewing/comparison.md#一次指定几何和模板) 的 $H=S^2$、标准差 $c_L$、两类胞 $L_1=R,L_2=S$、$A_\lambda=c_{L_\lambda}/c_H$、$N_\lambda$、中心 $p_i,y_i$、条带 $B_j$、模板 $f_j$ 以及实际使用的非负窗 $f^{(i)}$。其中
$$
     Q_i(v)=\frac1{c_{L_{\lambda_i}}L_{\lambda_i}^3}
                     \sum_x v\big((x-y_i)/L_{\lambda_i}\big)\sigma_x .
$$
每胞只放一枚原位窗。另加一枚自由自旋 $\eta_i$，全图新增指数及两枚测试为
$$
 \begin{aligned}
       B&=\sum_i\eta_i Q_i(f^{(i)}),\qquad
               \epsilon_\lambda=A_\lambda/N_\lambda,\\
       U&=\epsilon_1 \sum_{i:\lambda_i=1}\eta_i,\qquad
       V=\epsilon_2 \sum_{i:\lambda_i=2}\eta_i.
 \end{aligned}
$$
新增的都是非负铁磁边。先对原格和独立公平辅助自旋以 $e^B$ 归一改权，记所得零场图期望为 $E_*$。几何间距保证各胞所用原站互离，$R$ 充分大即成立。此图只用于比较，不改变原题的场。固定任一实数 $a>0$，令
$$
       J_{R,S}(a)=
          \tfrac12\log E_* e^{aU}
               +\tfrac12\log E_* e^{aV}
                          -\log E_* e^{a(U+V)/2}.
$$
则 $J_{R,S}(a)\ge0$，且
$$
 \boxed{\quad
 \begin{aligned}
  \text{完整 Comparator C}
    &\ \Longleftrightarrow\
        \lim_{R\to\infty}\ \sup_{S\ge R^2} J_{R,S}(a)=0\\
    &\ \Longleftrightarrow\
        \lim_{R\to\infty}\ \sup_{S\ge R^2}
                              \operatorname{Var}_*(U-V)=0 .
 \end{aligned}
 \quad}                                                            \tag{1}
$$
两式中也都可取 $S\ge R$。三个配分只在同一张辅助图上加**非负磁源**。每次加的源，其各站系数平方和至多
$$
       a^2\left(\frac{A_1^2}{N_1}+\frac{A_2^2}{N_2}\right)=o(1).
$$
判据只用每个 $R,S$ 的有限表，不要求沿 $a$ 求导或 $a\downarrow0$。这里 $U,V$ 是两类辅助自旋和，与正相压强中的竖键记号无关。

## 两类极限窗

沿 $R\le S$ 同时趋于无穷的任意联合子列，令 $X_R\Rightarrow Z_1,\ X_S\Rightarrow Z_2,\ X_H\Rightarrow X$，均以同一高斯体窗方差一归一。定义
$$
    b_\lambda\big|_{B_j}=L_{Z_\lambda}(f_j),\qquad
                    b_\lambda=0\ \text{于 } (0,1)^3 \text{ 外}.
$$
这里 $L_Z$ 是 [远端磁荷 (1)](../../20261211-tangent-uniqueness/transport/charge.md)。则在 $E_*$ 下，依律及全部混合矩，
$$
              (U,V)\ \Longrightarrow\ (X(b_1),X(b_2)),             \tag{2}
$$
并且每个实线性组合的矩母函数都收敛。区别于 [原格镜奇比较 (5)](../sewing/comparison.md)，本项读出磁荷本身。下文只需原格的翻号偶投影和带余项的磁首项，不用站镜奇的额外增益。

令 $z_1,z_2$ 是任意固定实数。先把每枚自由自旋求和。记
$$
 \begin{aligned}
   F_i&=Q_i(f^{(i)}),\qquad h_i=z_{\lambda_i}\epsilon_{\lambda_i},\\
   P_i(h_i)&=\frac{\cosh(F_i+h_i)}{E\cosh F_i\cosh h_i}
          =\frac{\cosh F_i+\tanh(h_i)\sinh F_i}{E\cosh F_i}.
 \end{aligned}
$$
$E$ 只读原格，故 $EP_i(h_i)=1$。有
$$
                 E_* e^{z_1U+z_2V}
                =\prod_i\cosh h_i\
                    \frac{E\prod_i P_i(h_i)}{E\prod_i P_i(0)} .    \tag{3}
$$
逐胞的 $\mathcal L_{L_\lambda}=c_{L_\lambda}\ell_{\rm lat}$ 单位下，
$$
             \mathcal L_{L_\lambda}(P_i(h_i))
                       =\tanh(h_i)L_{L_\lambda}(f^{(i)})=:\alpha_i .
$$
由单胞真实磁荷的 Wick 上盖，$|L_{L_\lambda}(f^{(i)})|\le C$，$|\alpha_i|\le C_z\epsilon_\lambda$。取 [单胞比较](../sewing/determinant.md#直接在同一张原格上求和) 中格质量为一的 $\varphi_{L_\lambda}$，置
$$
       P'_i=\frac{e^{\alpha_i Q_i(\varphi_{L_\lambda})}}
                         {E e^{\alpha_i Q_i(\varphi_{L_\lambda})}} .
$$
在出现子集的最近距离 $\rho_i$ 所给的互不相交缓冲内，条件于外记录，有
$$
 \begin{aligned}
    |E[P_i(h_i)-P'_i\mid{\rm out}]|
                  &\le o(1)\,N_\lambda^{-1}\rho_i^{-2\beta},\\
    |E[P'_i-1\mid{\rm out}]|
                  &\le C_z N_\lambda^{-1}\rho_i^{-2\beta},
                 \qquad \beta<3/4 .
 \end{aligned}                                                      \tag{4}
$$
核实替换的阶数。设 $D_\lambda=\lceil\log(2+H/L_\lambda)\rceil$，$\tau=D_\lambda L_\lambda/(H\rho_i)$，$d_\rho=g_{H\rho_i}/g_{D_\lambda L_\lambda}$。纯背景 $P_i(0)-1$ 是翻号偶的中心化读数，一次范数至多二，故条件均值只付 $C\tau^\eta d_\rho^2$，见 [单胞奇偶投影](../sewing/paired.md#只对纯背景用镜奇幂) 的偶项。新增奇部的一次范数至多 $|h_i|$，$P'_i-1$ 的一次范数也为 $O_z(\epsilon_\lambda)$。比较这两项时磁首项同为 $\alpha_i$，后一项误差 $O_z(\epsilon_\lambda^2)$。故 (4) 第一行的上盖可取
$$
           C_z[\tau^\eta d_\rho^2
                 +\epsilon_\lambda\tau^\eta d_\rho
                 +\epsilon_\lambda^2\rho_i^{-\beta}/A_\lambda] .
$$
由 [同一两类胞求和 (8)](../sewing/comparison.md#两种局部半径使用同一个乘积展开)，这就是所需小量。第二行如该稿直接用首项及余项。以同稿 (9) 的最近距离求和，得到 $E\prod P_i(h_i)=E\prod P'_i+o(1)$，$E\prod P_i(0)=1+o(1)$。$\sum_i h_i^2+\sum_i\alpha_i^2=o(1)$，所以 (3) 成为
$$
           E_* e^{z_1U+z_2V}=(1+o(1))
              E\exp\!\left(\sum_i\alpha_i Q_i(\varphi_{L_{\lambda_i}})\right)
                       +o(1).                                      \tag{5}
$$
在 $X_H$ 单位下，每类每胞的质量为 $\alpha_i/A_\lambda$，与 $z_\lambda L_{L_\lambda}(f^{(i)})/N_\lambda$ 的差为 $O_z(\epsilon_\lambda^2/N_\lambda)$。沿指定联合子列的每个固定条带，磁荷趋于 $L_{Z_\lambda}(f_j)$。由 [两类宏观窗](../sewing/comparison.md#传递两类宏观窗) 的同胞、异胞二次费用和高矩界，(5) 趋于 $E_X e^{X(z_1b_1+z_2b_2)}$。故 (2) 成立。两个宏观窗作用在同一份 $X$ 上。

## 正场下任意有号测试的双向比较

以下一步对任意有限零场铁磁图有效。令 $A$ 为非负系数线性磁源，$W$ 为任意实系数线性磁窗。写 $Z(A)=E e^A$，正向倾斜为 $E_A$。则
$$
      \boxed{\qquad
         Z(2A)^{-1} E W^2
                   \le \operatorname{Var}_A W
                   \le E W^2 .
             \qquad}                                               \tag{6}
$$
上盖是 [增加至鬼点的边时截断矩阵非增](operator.md#磁化截断的单侧上盖)。下盖用 $m=E_A W$。根据 Cauchy，翻号对称性及上盖，
$$
 \begin{aligned}
      (E W^2)^2
         &=\big[E W(W-m)\big]^2\\
         &\le E[e^A(W-m)^2]\, E[e^{-A}W^2]
              =Z(A)^2 \operatorname{Var}_A W\ E_A W^2,\\
      m^2&\le E W^2\,\big[Z(2A)/Z(A)^2-1\big],\\
      E_A W^2&\le E W^2\,Z(2A)/Z(A)^2 .
 \end{aligned}
$$
即得 (6)。全部测试只读有限个自旋时可按自由耗尽传递。

在辅助图上置
$$
                 A_s=a[(1-s)V+sU],\quad
                 p(s)=\log E_*e^{A_s},\quad W=U-V .
$$
对 $s\in[0,1]$，$p''(s)=a^2\operatorname{Var}_{*,A_s}W$，且 $E_*e^{2A_s}\le E_*e^{2a(U+V)}$ 由 GKS。对中点插值误差积分，
$$
 \boxed{\qquad
      \frac{a^2}{8 E_*e^{2a(U+V)}}\operatorname{Var}_*(U-V)
          \le J_{R,S}(a)\le
             \frac{a^2}{8}\operatorname{Var}_*(U-V).
       \qquad}                                                      \tag{7}
$$
中点误差权为 $\min(s,1-s)/2$，积分为 $1/8$。对每个固定 $a>0$，(2) 和紧性给左端分母一致有界。因此**任一**固定的正向测试振幅都可检测同一缺口。全程没有把 (6) 用到变号背景磁源上。

## 接回完整 C

记 $\delta_j=L_{Z_1}(f_j)-L_{Z_2}(f_j)$。据 (2) 及 [条带窗的比较](../sewing/comparison.md#窗的比较)，
$$
       c\sum_j 2^{-3j}\delta_j^2
          \le \lim \operatorname{Var}_*(U-V)
          =E_X X(b_1-b_2)^2\le C\sum_j 2^{-j}\delta_j^2 .          \tag{8}
$$
若所有 $\delta_j=0$，逐条非负方向在趋零的振幅列上取值相同，实解析唯一性及固定支撑非负窗逼近给全部非负小窗的磁荷相同。按 [远磁荷恢复 (5)](../../20261211-tangent-uniqueness/transport/charge.md#恢复与分离) 得 $Z_1,Z_2$ 同律。反向显然。若 C 成立，任意这样的联合极限都有 $Z_1=Z_2$ 依律成立。(7)–(8) 给右侧两项。若 C 失败，在同一标准差规则下取两条不同切线，按 [原格量词归约](../sewing/comparison.md#回到-c) 先取实现第一条的 $R$，再取实现第二条的 $S\ge R^2$，最后只需抽取 $X_H$ 的极限。该列上 (7)–(8) 均给严格正下盖。故 (1) 成立，包含全正实格距、非零性、全部混合矩、任意确定正单位的非零弱切线仅差正常数。不要求原格标准差有纯幂。

**缺口。** 上文没有证明 (1) 中正场配分的中点差趋零。源的平方和虽趋零，用边际自旋独立时的二次项估计整张辅助图上的代价仍缺依据。若只把第二类原位窗乘固定 $c\ne1$ 而测试不动，即使 $R=S$，(8) 的差也变为 $L_Z(f_j)-L_Z(c f_j)$。在任意固定非零模板方向，一次磁荷项为其正质量，故沿趋零振幅列有非零差。这给相同小平方和、全正加边、全正磁源下的严格反例，限制了不使用同一标准差及同一模板的比较。
