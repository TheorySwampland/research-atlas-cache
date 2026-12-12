# 两份先验的共同精度与并联和

ising-c4-04，Lacia。采用 [全矩阵高斯流](affine.md) 和 [终止配对](pair.md)，以下在有限表上证明。对照 [两先验的校正](../identity.md) 以及 [共同创新](../intertwine/clock.md)。这里由两份正在变化的后验共同确定精度矩阵。所需工具为有限维矩阵和 Itô 公式。

## 确定权重

令 $X_\pm$ 是两份有限先验的信号，各自在其支撑上单射，值在同一实空间 $\mathbb R^d$ 中。两份状态数、仿射包维数都可不同。固定 $a,b>0$，$a+b=1$。给两份概率表写
$$
      m_\pm=E_t^\pm X_\pm,\quad
      C_\pm=C_t^\pm(X_\pm,X_\pm),\quad
      R_t=a C_++b C_-,\quad D_t=R_t^+ .
$$
上标 $+$ 用在 $R_t$ 上表示广义逆。用同一标准布朗运动 $W$ 运行
$$
       dp_t^\pm(\alpha)
          =p_t^\pm(\alpha)(X_\pm(\alpha)-m_\pm)^\top D_t^{1/2}dW_t .
                                                                    \tag{1}
$$
按 [全矩阵 (1)](affine.md#构造) 的论证，$R_t$ 的像为两份当前仿射包方向空间之和，在固定支撑时不变。利用 $R_t\succeq a C_+,b C_-$，扩散系数平方的上界分别改为 $p_t^+(\alpha)/a,p_t^-(\alpha)/b$。到界必使合计方向空间维数下降，否则对数概率不能到负无穷。逐次删零概率继续，得到唯一强解。以下省略时间下标。

记 $\Delta m=m_+-m_-$、$\Delta C=C_+-C_-$。有
$$
 \boxed{\quad
      e^t E R_t
       + ab E\int_0^t e^v\,d\langle\Delta m\rangle_v
                  =R_0,\qquad
      \frac{d\langle\Delta m\rangle_v}{dv}=\Delta C D\Delta C .
       \quad}                                                       \tag{2}
$$
确实，$dm_\pm=C_\pm D^{1/2}dW$，各自协方差的漂移为 $-C_\pm D C_\pm$，而
$$
            a C_+D C_++b C_-D C_-=R+ab\,\Delta C D\Delta C .
$$
这里 $RDR=R$，不需任何可逆性。积分得 (2)。因此两份后验在无穷时都为单点，给出终端耦合 $(\widehat X_+,\widehat X_-)$。两份原先验分别仍是各自的边际。按 [全矩阵 (5)](affine.md#高斯报告及信息率) 的相同计算，有
$$
           a\mathsf H(p_0^+)+b\mathsf H(p_0^-)
                     =\tfrac12\int_0^\infty E\operatorname{rank} R_t\,dt.
                                                                    \tag{3}
$$
故两份都终止所需时间几乎必然有限。对每一份先验，各自给定该终端真值时，驱动布朗运动有相应报告漂移。没有把两份真值同时给定后的路径当作同一种观测。

任意向量 $f$ 满足
$$
 \begin{split}
      \operatorname{Var}\big(f^\top(\widehat X_+-\widehat X_-)\big)
             &= E\int_0^\infty\|D^{1/2}\Delta C f\|^2\,dv,\\
      E\int_T^\infty\|D^{1/2}\Delta C f\|^2\,dv
             &\le e^{-T}(ab)^{-1} f^\top R_0 f .
 \end{split}                                                        \tag{4}
$$
这使比较固定线性读数时的终端截断误差对信号维数一致。

## 对称且半正定的跨层协方差

任一时刻，
$$
       d\langle m_+,m_-\rangle_t = C_+ D C_-\,dt
                                  = C_- D C_+\,dt\succeq0 .          \tag{5}
$$
第二个等号和正性由 $b C_+ D C_-=C_+-a C_+D C_+$ 得到。确实在 $R$ 的像空间，$0\preceq a R^{-1/2} C_+ R^{-1/2}\preceq I$，用相同矩阵左右合同即可。乘 $ab$ 后正是 $a C_+$ 与 $b C_-$ 的并联和。故 $K=\operatorname{Cov}(\widehat X_+,\widehat X_-)$ 是实对称半正定矩阵。

## 更强的积分上盖

对任意半正定矩阵 $A,B$ 及 $0<\theta<1$ 定义
$$
    R_\theta=\theta A+(1-\theta)B,\qquad
    H_\theta(A,B)=A R_\theta^+ B,\qquad
    \Lambda(A,B)=\int_0^1 H_\theta(A,B)\,d\theta .
$$
则
$$
              \boxed{\quad 0\preceq K\preceq
                              \Lambda(C_{+,0},C_{-,0}) .\quad}       \tag{6}
$$
对正实数 $A,B$，$\Lambda(A,B)=A B\log(A/B)/(A-B)$，相同时按连续值取 $A$。若 $A\ne B$，它严格小于 $\sqrt{A B}$，因为令 $x=\tfrac12\log(A/B)$，两者比为 $x/\sinh x$。当一个数为零时积分值为零。

证明并写出欠缺的正项。固定 $f$，有
$$
 \theta(1-\theta) f^\top H_\theta(A,B)f
     =\min_z\{\theta(f-z)^\top A(f-z)
                               +(1-\theta)z^\top B z\},\qquad
            z_\theta=R_\theta^+\,\theta A f .                        \tag{7}
$$
由配方可得，右端给一个极小点。特别 $H_\theta$ 共同凹，取 $z=\theta f$ 可得
$H_\theta\preceq(1-\theta)A+\theta B$。在 (1) 的当前支撑内，用 $A=C_+, B=C_-$。若 $dA^{\rm m},dB^{\rm m}$ 为它们的连续局部鞅部分，记
$$
       dN_{\theta,f}
             =\theta\,dA^{\rm m}(f-z_\theta)
                            -(1-\theta)dB^{\rm m}z_\theta .
$$
各支撑阶段分别在合计方向空间上作 Itô 计算。$R_\theta$ 在此空间正定，$f$ 可先投影进来。固定 $z$ 的右边对 $A,B$ 线性，取极小时一阶导数仍用固定 $z_\theta$，二阶微分另减去
$2(dN_{\theta,f})^\top R_\theta^+ dN_{\theta,f}$。可从极小点的一阶变化 $R_\theta^+ dN_{\theta,f}$ 代回二次式得到此系数。在这里和以下式中随机二次微分按矩阵二次变差收缩理解。又有
$$
         A(f-z_\theta)=(1-\theta)H_\theta f,\qquad
         B z_\theta=\theta H_\theta f .
$$
代入 $A,B$ 的漂移得到
$$
    d(f^\top H_\theta f)
        = dM_{\theta,f}- f^\top H_\theta D H_\theta f\,dt
          -\frac{\operatorname{Tr}(R_\theta^+\,d\langle N_{\theta,f}\rangle)}
                           {\theta(1-\theta)} ,                     \tag{8}
$$
$M_{\theta,f}$ 为局部鞅。有限图样下，当前概率表收敛到支撑更小的表时，(7) 的最小值连续。下极限可由 $A_t\succeq(1-o(1))A_*$、$B_t\succeq(1-o(1))B_*$ 得到，其中星号为极限。确实保留极限支撑上的概率，每一项至少为极限权重乘 $1-o(1)$，再用方差是到常数的最小二乘误差。上极限直接用极限表的任一极小点。因此 (8) 可先在当前支撑的紧内集停止，取期望后把停止时间放到边界。左边有统一上盖，两个扣除项非负，可用支配收敛和单调收敛。按支撑下降逐段继续。终止后 $H_\theta=0$。

下面的矩阵恒等式不要求原来的 $A,B$ 交换，
$$
           \int_0^1 H_\theta(A,B) D H_\theta(A,B)\,d\theta
                                = A D B,\qquad D=(a A+b B)^+ .
                                                                    \tag{9}
$$
在合计方向空间上用 $R^{-1/2}$ 作左右合同，令 $\bar A=R^{-1/2}A R^{-1/2}$、$\bar B=R^{-1/2}B R^{-1/2}$。二者满足 $a\bar A+b\bar B=I$，因而可同时正交对角化。相同合同作用在 $H_\theta$ 上给 $H_\theta(\bar A,\bar B)$，作用在 $H_\theta D H_\theta$ 上给其平方。每个共同特征方向只须对 $x,y\ge0$、$a x+b y=1$ 使用
$$
                \int_0^1\left(\frac{x y}{\theta x+(1-\theta)y}
                         \right)^2 d\theta=x y .
$$
在共同零方向所有项均为零。由 (5)、(8)–(9) 得
$$
       f^\top(\Lambda(C_{+,0},C_{-,0})-K) f
          = E\int_0^\infty\!\int_0^1
                \frac{\operatorname{Tr}(R_\theta^+\,d\langle N_{\theta,f}\rangle_v)}
                     {\theta(1-\theta)}\,d\theta\ \ge0 .             \tag{10}
$$
非负项允许交换积分。于是得到 (6)。常数 $a,b$ 在 (9) 中只用到其正性及和为一。

## 两支在同一标记下的读法

取 [终止配对](pair.md) 的 $\mathbb Q^i$，两支信号都取除 $i$ 外的全部坐标，$p_t^\pm$ 是在 $\sigma_i=\pm1$ 下的条件表。定义
$$
               a_t=p_t(\sigma_i=1),\qquad b_t=1-a_t.
$$
则在 $\mathbb Q^i$ 下，$a_t$ 的方程为
$$
          da_t=(1-2a_t)\,dt+\sqrt{a_t b_t}\,dW_t^0 .                \tag{11}
$$
确实原律下 $a_t$ 是二次变差率 $a_tb_t$ 的鞅，改权密度为 $e^t a_t b_t/(a_0 b_0)$，使其漂移增加 $1-2a_t$。由改权构造，两权在每个有限时间区间内严格正。

两个条件表满足 (1) 的同一形式，改用权 $a_t,b_t$，且驱动可与 $W^0$ 独立。证明这一点。在全信号空间中对 $X_{-i}$ 减去在 $1,\sigma_i$ 上的线性回归。保留 $\sigma_i$，则当前协方差成为分块矩阵，第一块 $4a_tb_t$，第二块 $R_t=a_t C_++b_t C_-$。用 [全矩阵的仿射不变性](affine.md#高斯报告及信息率)，条件概率表的每个鞅增量由取商得到，其与当前信号的系数为相应支的条件协方差，第一块系数为零。因此条件表与 $a_t$ 交叉变差为零，彼此之间的变差矩阵正是 (1) 给出的矩阵。改权后无额外漂移，由 [终止配对 (2)](pair.md)。可在每一段用扩散系数的广义逆作用于鞅部分，再在零方向补独立布朗运动，所得全维连续鞅的变差为单位矩阵乘时间，所以可用独立的 $W^0,W$ 实现。计算只对当前二次变差作仿射换元，未对随时间变化的回归系数求微分。

此时 (5)–(10) 仍成立。确实 (7)–(8) 用固定外部参数 $\theta$，(9) 只在每个时刻用当前的 $a_t,b_t$。该过程的两支终止已由 [终止配对 (4)](pair.md) 给出。含权微分的 (2)–(3) 这里只对固定权主张。

若原先验翻号对称，设 $G$ 为二点矩阵，$g=G_{-i,i}$，则两支初始协方差相同，恰为 $G_{-i,-i}-g g^\top$。以 $\alpha^\pm_{-i}$ 表终止后的两份信号，有
$$
        \tfrac12\operatorname{Cov}_{\mathbb Q^i}
                 (\alpha^+_{-i}-\alpha^-_{-i})
                    =G_{-i,-i}-g g^\top-K .                         \tag{12}
$$
所以 (10) 给出分歧向量去均值后的准确平方费用。任一坐标 $j\ne i$ 上，右边的对角元至少为 $2(|g_j|-g_j^2)$，因为两份二值变量的均值差为 $2g_j$，其分歧概率至少为 $|g_j|$。这个下盖并未给分歧和磁响应精确成比例。用于不同格距的两份先验时，也还没有得到 (10) 的消失。
