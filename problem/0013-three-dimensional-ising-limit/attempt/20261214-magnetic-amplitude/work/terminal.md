# 四端的最小条件耦合与两站回归

有限零场二体铁磁 Ising 图，有限实键。固定三端 $1,2,3$ 及另两站 $x,y$，允许任意其它站。目标是 [09 条件斜率 (2)][old] 中的
$$
             v_x\ge p(q)v_y                                             \tag{1}
$$
能否对任意隐藏图成立。这里 $v_x$ 为给定三端 $q$ 后 $x$ 的条件均值在公平符号多线性展开中的三次系数的相反数。$v_y$ 同样。
$p(q)=\operatorname{Cov}(\sigma_x,\sigma_y\mid q)/
\operatorname{Var}(\sigma_y\mid q)$。只用[三端系数的符号][five]和 FKG 即有 $v_x,v_y,p(q)\ge0$。旧稿给出删去三端后只有一条简单路等情形。本页把 (1) 归约为另一张图上的四个显式配分比较，未证一般比较式。

## 一个配分乘积

在任意有限零场基图取实向量 $H,U,V,W$，逐点 $H\ge|U|,\ V\ge|W|$。写 $Z(t)=E\exp(t\cdot\sigma)$，$m_t=\nabla\log Z(t)$。定义
$$
   P_V(H)=Z(H+V)Z(H-V),\qquad
   M_V(H)=m_{H+V}+m_{H-V}.
$$
标准四副本变换给 $M_W(H)-M_V(H)\ge0$，因为这是四倍的三次系数相反数，三组外键取 $H,(V+W)/2,(V-W)/2$。三组非负场无需支撑互离。下列系数更精确。

**待证的加强**为逐项
$$
 \boxed{\displaystyle
 P_V(H)\,[ M_W(H)-M_V(H) ]
       \ \ge\ P_V(U)\,| M_W(U)-M_V(U)| .}                            \tag{2}
$$
将两侧分别再乘 $P_W(H),P_W(U)$ 所得的弱式有直接证明。取四份自旋，按 $\mu,\nu=\pm1$ 编号，在行 $(\mu,\nu)$ 置场
$H+\mu (V+W)/2+\nu (V-W)/2$。作[四行变换 (2) 前][four]，以 $1,\mu,\nu,-\mu\nu$ 为变换的四行，除以四。带四份配分的左式恰为第四种颜色均值的未归一四倍。内键同色耦合非负，未开键时单站在八枚带号轴点及八枚符号积为正的半值点上均匀，各项混合矩非负。外场只用前三个颜色，故逐项取绝对值给出弱式。同样，$P_W(H)\ge P_W(U)$ 可用两副本和差，给定和、差各自活跃的站集后按和分量的零场偶矩非负比较，差分量只给一个正配分。

若 $(V+W)/2,(V-W)/2$ 均以小参数等比缩小，(2) 除以两参数乘积后的极限由[三阶配分比较 (1)][third]给出。若 $H,U$ 只在同一站非零且 $U=\pm H$，(2) 由奇性和前述普通符号成立。对单站基图，
$$
  P_V(H)[M_W(H)-M_V(H)]
       =(\cosh(2V)-\cosh(2W))
          \frac{\sinh(2H)}{\cosh(2H)+\cosh(2W)} ,
$$
随 $H$ 非减且为奇，故 (2) 成立。该例也说明取 $W=0$ 时，若将 (2) 的 $P_V$ 都改成其小于一次的固定正幂，$H\to+\infty$ 时左侧趋零，右侧固定 $U>0,V>0$ 时不趋零。

## 有效的四端

把 $S=\{1,2,3,y\}$ 视为四端，设
$$
 \begin{aligned}
 f(s)&=E[\sigma_x\mid s]
           =\sum_{i\in S}a_i s_i-\sum_{i\in S} w_i\prod_{j\ne i}s_j,\\
 \log \Pr(s)&=\mathrm{const}+\sum_{i<j}K_{ij}s_i s_j+
                                      t\prod_{i\in S}s_i .
 \end{aligned}
$$
由[四体符号 (2)][five]及边际 FKG 有 $t\le0$、$\lambda_i=K_{iy}+t\ge0$。这里 $\lambda_i$ 是其它两端同号时 $i,y$ 的条件耦合，也是其最小值。将 $y$ 与 $i$ 接线同号，三端系数符号给 $w_y+w_i\ge0$。单项 $w_y$ 本身可为负。

对任一 $i=1,2,3$，在删去全部四端的内部图上用 $B_j$ 表自端 $j$ 接入的非负键向量。取
$$
     H=B_i+B_y,\quad U=B_i-B_y,\qquad V=B_j+B_k,\quad W=B_j-B_k,
                  \qquad \{i,j,k\}=\{1,2,3\}.
$$
把 $s_y$ 分别置为 $s_i,-s_i$，三端三次系数的相反数为 $w_y+w_i,w_y-w_i$。于是
$$
 \begin{aligned}
     4(w_y+w_i)&=(M_W(H)-M_V(H))_x,\\
     4(w_y-w_i)&=(M_W(U)-M_V(U))_x,\\
     4\lambda_i&=4 J_{iy}+\log(P_V(H)/P_V(U)).
 \end{aligned}                                                        \tag{3}
$$
第三式只取另两端同为正，在 $s_i,s_y$ 上作四角对数差，直接键以外的四端内部边相消。因此若有 (2)，则
$$
       w_y+w_i\ge e^{-4\lambda_i}|w_y-w_i|,\qquad
                    w_y+w_i\tanh(2\lambda_i)\ge0.                   \tag{4}
$$
特别若 $w_y<0$，每个 $w_i$ 都正，且每个 $\lambda_i>0$。普通弱式只给 $w_y+w_i\tanh(4K_{iy})\ge0$，这里扣除直接键后系数还可缩小。这两个系数不同。

## 将三条比较合成一条斜率

取四行 $q^0=(+,+,+)$ 及 $q^i$ 表示只在 $i$ 处正。记
$$
      m_j=E[\sigma_y\mid q^j]=\tanh l_j,\qquad
      l_j=\sum_{i=1}^3 K_{iy}q_i^j+t,\qquad
      X_i=(m_0+m_i)/2 .
$$
此处 $m_j$ 只表示一站在第 $j$ 行的标量期望。由 $l_0+l_i=2\lambda_i$，有
$$
  X_i\ge0,\quad \sum_i X_i=m_0-2v_y,\qquad
                  X_i\coth(2\lambda_i)=\tfrac12(1+m_0m_i)          \tag{5}
$$
最后一式用于 $\lambda_i>0$。条件均值对 $s_y$ 的一次系数是
$p(q^j)=a_y-\sum_{i=1}^3 w_i q_i^j$，所以 $p(q^0)$ 最小，由 $w_i+w_j\ge0$ 得到。最大的一行取 $q^r$，使 $w_r$ 在 $w_1,w_2,w_3$ 中最小。将 $f(q,s_y)$ 对 $s_y$ 条件平均后在四行取负平均，精确给出
$$
      v_x-p(q^r)v_y=w_y+\sum_i w_i X_i+2w_r v_y .                    \tag{6}
$$
例如 $y$ 的回归一次系数为 $\frac14\sum_j q_i^jm_j=X_i+v_y$，代入即得。

若 $w_y\ge0$，右侧至少为 $w_y(1-m_0)\ge0$，只用了 $w_i\ge-w_y$。若 $w_y<0$，令 $\eta=-w_y$，由 (4) 有 $w_i\ge\eta\coth(2\lambda_i)$、$w_r\ge\eta$。于是 (5)–(6) 给出
$$
      v_x-\max_q p(q)v_y
       \ge\eta\left[\frac{1-m_0^2}{2}+2v_y(1-m_0)\right]>0 .          \tag{7}
$$
因此 (2) 足够得任意隐藏站的 (1)。此处特别要按全部四行读出 $X_i$，仅逐个对比 $m_0$ 与 $|m_i|$ 会损失项。

回到约去三端后的两个可见站，令 $\Lambda$ 为给定三端后 $x,y$ 的条件协方差矩阵的平均，$v=(v_x,v_y)^\top$。沿两个方向用 (1) 得 $\Lambda^{-1}v\ge0$。按[09 的三次系数回归][old]，这就给出三端积向五枚可见站的一次回归在另两处的系数非正，允许任意隐藏站。即使证得 (2)，也未由此给任意站数的逆二点符号，更不直接蕴含纯幂。

[old]: ../../20261211-ising-c4-09/polar/four.md
[five]: ../../20261211-c4-06-exterior-response/inverse/five.md
[four]: ../../20261211-ising-kac-fold/response/fourth.md
[third]: ../../20261211-ising-kac-fold/response/third.md
