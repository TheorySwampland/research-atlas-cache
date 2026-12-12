# 整个秩区间上的质量带障碍

沿用[距离差 (1)–(4)](rank.md)的逐条切线、无原子及调和质量前件。两团管下盖直接采用 t16w [二点分布邻域 (1)](../../20261211-conformal-locality/midpoint/tube.md)。用 06 [分位相位 (4) 前的排序逼近](../../20261211-c4-06-exterior-response/scalar/mass.md#分位区间的实乘子)，与 02 [平方根密度 (A)](../../20261211-ising-c4-02-entropy/front/fisher.md) 同样利用一维导数，不过下面只需一次截断，保留临界质量指数。

## 线性坐标

取开段 $I\Subset(0,1)$，在 $L^2(I)$ 中取任意实单位向量 $h$，要求 $\int_I h=0$。延零到 $(0,1)$。在每份内部位置概率 $p$ 上记分位函数 $X_p(t)$。置
$$
       Q_h(p)=\int_0^1 h(t)X_p(t)\,dt,\qquad
       v_h=b(\Lambda)\,Q_h Z ,
$$
其中 $b\in C_c^\infty((0,\infty))$ 实值，在一段上为一。$m_q=\sqrt{K_X(1/q)/q}$。用 $\mathscr R_q(v)$ 表高端质量的平方根读数
$$
        \mathscr R_q(v)^2=
             \left\langle Mv,\frac{M^2}{q^2+M^2}Mv\right\rangle .
$$
若线段内段缺陷非零，则：

* 对所有满足 $\int_0^t h(s)ds\le0$ 的 $h$，即使 $h$ 随 $q$ 变化，
$$
 \boxed{\qquad
           \mathscr R_q(v_h)^2\ge c_{I,b,X}\,m_q^{-4}
                         \qquad(q\ \text{充分大}).
       \qquad}                                                      \tag{1}
$$
* 对任一固定的 $h$，允许原函数任意变号，有
$$
 \boxed{\qquad
       \limsup_{q=2^n\to\infty}
          q m_q^2\|\mathbf1_{[q,2q)}(M)v_h\|>0 .
       \qquad}                                                      \tag{2}
$$
特别整个 $L^2_0(I)$ 的像与 $\operatorname{Dom} M^{2\beta}$ 的交只有零。$\beta<3/4$ 是磁滑动上幂。这里没有预设乘子保持自旋域。

## 分位数的型

在无原子层，若 $U=p((-\infty,x])$，则 $U$ 在 $p(dx)$ 下均匀，$X_p(U)=x$ 几乎处处。可作如下型运算，
$$
   \Gamma(Q_h,Q_k)=\langle h,k\rangle_{L^2(0,1)},\qquad
      \Gamma(\Lambda,Q_h)=Q_h/\Lambda,\qquad |Q_h|\le\Lambda .      \tag{3}
$$
先在固定正紧长度带上工作。$I$ 中的分位数由该带和 $I$ 共同限制在一个固定紧段内，因为 $p(x^2)=\Lambda^2$。对 $h$ 是阶梯函数的情形，用所引排序逼近。在这个紧段把该稿的位置截断取成恒等，适当放大后在全部分位区间端点处也有余量。因 $U$ 均匀，位置变分的导数恰为 $h(U)$，几乎处处无需作平台平均。取协方差即得 (3)。任意 $h\in L^2_0(I)$ 用同一秩段中的零均值阶梯函数逼近。读数差由 $\Lambda\|h_1-h_2\|_2$ 控制，导数差的条件平方范数由 $\|h_1-h_2\|_2$ 控制。故乘 $b(\Lambda)$ 后的波在质量图收敛，所需固定光滑函数的链式法则亦传递。外加一次 $\Lambda$ 的截断时用 (3)，对 $b$ 的稍大正紧支取前页的调和输入。可分片光滑的 Lipschitz 截断先避开有限范围内的可数个原子层，再用光滑逼近。

原函数非正时 $Q_h\ge0$，这是对 $X_p$ 作 Stieltjes 分部。并且
$$
     \|M v_h\|^2
        =\int \left(b^2+2bb'Q_h^2/\Lambda+(b')^2 Q_h^2\right)d\tau .
$$
第二、三项只用 $Q_h$ 作为普通读数。第一项对所有单位向量都相同。

## 统一近零下盖

取正长度开段 $L$ 紧含在 $b=1$ 的一段内，再选非空开权段 $U_0\Subset(0,1)$ 使 $1-t$ 对全部 $t\in U_0$ 落在 $I$ 同一侧的外部开段。右点权为 $t$ 的匹配两点概率在 $I$ 上的分位数是常量，故其 $Q_h$ 为零。两份实轴概率的分位函数的二次距离等于 $W_2$。于是
$$
     P_h(r)=\int b(\Lambda)^2\mathbf1_{|Q_h|<r}\,d\tau
                         \ \ge\ c\,m_{1/r}^{-4}                    \tag{4}
$$
对所有小 $r$ 和全部所用 $h$ 成立。确实 $\Lambda\in L$ 时只须单位方差概率与一份匹配概率的 $W_2$ 距离小于 $r/\sup L$ 即可，代入所引两团管下盖。常数不依赖秩函数在 $I$ 内的振荡次数。

若 $Q_h\ge0$，用 $b(\Lambda)(r-Q_h)_+Z$ 配对 $v_h$。按[距离波 (3)–(4)](distance.md#截去小距离) 和 (3)，$P_h(r)\le C(\mathscr R_{1/r}(v_h)^2+r^2)$，且常数只需 $b$、支撑的长度带及其 $\tau$ 质量。代入 (4) 得 (1)。

## 原函数变号时

给定 $K\ge4$ 与足够小的 $r$，令 $\varphi$ 是奇的分片线性函数，在 $[0,r]$ 恒等，在 $[r,Kr]$ 线性降至零，随后为零。配对
$$
                  w=b(\Lambda)\varphi(Q_h) Z .
$$
由 (3) 得
$$
  \begin{aligned}
     \|w\|&\le r\sqrt{P_h(Kr)},&
     \|Mw\|&\le C(\sqrt{P_h(Kr)}+r),\\
     \Re\langle Mv_h,Mw\rangle
        &=\int b^2\varphi'(Q_h)d\tau
              +O_b\big(Kr\sqrt{P_h(Kr)}+Kr^2\big).
  \end{aligned}
$$
主项下界为 $P_h(r)-2P_h(Kr)/K$。余项中交叉乘积用 $|Q_h|\le Kr$、$|\varphi|\le r$ 和 Cauchy。把两个质量图的配对在 $M=1/r$ 处分开，用 Young 使含 $P_h(Kr)$ 的新增代价不超过 $2P_h(Kr)/K$，得
$$
   P_h(r)\le (4/K)P_h(Kr)
                       +C_{b,K}\big(\mathscr R_{1/r}(v_h)^2+r^2\big). \tag{5}
$$
若端点有原子，可把两侧出现的 $P_h$ 一并改用闭区间质量，先取稍大的 $r$ 再向下趋近，(4) 仍可用。

若 (2) 不成立，按距离波稿中 (4) 后的二幂求和，
$m_{1/r}^4\mathscr R_{1/r}(v_h)^2\to0$。选固定 $K$ 大到使 $4C K^{4\beta-3}<1/2$，其中 $C$ 是 $m_{1/r}^4/m_{1/(Kr)}^4\le C K^{4\beta-2}$ 的共同常数。(5) 乘 $m_{1/r}^4$，向大尺度迭代得 $m_{1/r}^4P_h(r)\to0$。确实余项有界且趋零，每项按几何权求和，固定大尺度的末项也趋零。这与 (4) 矛盾。

本页使角向试探函数可取任意零均值的固定秩函数。尚未证明其中至少一枚非零波有 (2) 所否定的质量正则。
