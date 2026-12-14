# 纯虚磁场的三点界与 Yang–Lee 边缘的定量可见性

## 1　问题与输入

严格升温，采用[体压力稿 (3)](scatterbulk.md)的 $z_R,y_R$，令
$$
    \beta=\beta_c-tz_R,\qquad h=y_R f,\qquad 0<t_0\le t\le t_1<\infty .
$$
这里 $t$ 按每键计，[严格升温全阶稿](eftstrip.md)中合计热剂量是 $3t$。以下均为纸面候选。用[升温复盘 (1)–(2)](hotcomplex.md)、[升温响应第 2 节](hotrouteband.md)、[状态方程第 3 节](hotrouteorbit.md)的候选输入、有限图 Lee–Yang 定理及 Camia、Jiang、Newman [勘误 Theorem 1](https://arxiv.org/pdf/2611.09151)（适用重合指标，采用勘误给出的证明）。后者使零场 $2k$ 阶连通磁核乘 $(-1)^{k-1}$ 后逐点非负且随每条铁磁耦合不减，非负性也可从零耦合起积分。全文允许常数依赖 $t_0,t_1$。

局部一致的压力收敛并不自动控制最靠近原点的零点。可能极少量零点先行，在固定阶磁响应中全部消失。本稿给出排除这一现象的原格定量不等式。核心是对**协方差逐元开平方**，再在物理胞上求行和。

## 2　三变量判别式

先取任意有限铁磁图、逐站实角 $u_i$，配分记为 $Z(iu)$，假设此点非零。在此点对实角变量取
$$
            C_{ij}=-\partial_i\partial_j\log Z(iu),\qquad
            T_{ijk}=\partial_k C_{ij}.
$$
则无论角度多大，
$$
 \boxed{\quad C_{ij}\ge0,\qquad
       |T_{ijk}|\le2\sqrt{C_{ij}C_{jk}C_{ki}} .\quad}                \tag{1}
$$
证明。让三枚不同角分别增加 $\delta_i,\delta_j,\delta_k$，将配分比除以三份 $\cos\delta$。它是 $x=\tan\delta_i,y=\tan\delta_j,z=\tan\delta_k$ 的实多仿射多项式，常数一。系数实由全翻号。该多项式在三个变量均取上半平面时无零，因为每个一次因子为 $1+i x\sigma_i$，两种符号取值的模比严格小于一，故相应磁场实部同为负。未改变量先加小负实磁场，再用 Hurwitz，常数项排除恒零。

对每变量单独作 $x=v/(1-a v)$ 并乘 $1-a v$，其中 $a$ 是该变量原一次系数。此实分式变换保持上半平面且在零点导数一。依次处理三个变量，消去全部线性项。混合对数导数不变，得
$$
              P(v,w,s)=1-C_{ij}vw-C_{ik}vs-C_{jk}ws-T_{ijk}vws.
$$
固定任意实 $s$，二元实稳定性给
$$
      P_vP_w-P P_{vw}=C_{ij}+T_{ijk}s+C_{ik}C_{jk}s^2\ge0 .
$$
确实用一个上半平面变量解另一变量的一次方程，其根不在上半平面，等价于此行列式非负，退化时取极限。两变量时同理。取 $s=0$ 及判别式得 (1)。重合时，令 $M_i=-\partial_i\log Z(iu)$，则 $C_{ii}=1+M_i^2$，$T_{iik}=2M_i C_{ik}$，仍有 (1)。

将各指标分别对非负剖面 $p,q,r$ 求和，(1) 完全保留。例如右边无常数二的部分正是三矩阵的迹，矩阵元依次为 $\sqrt{p_i q_j C_{ij}}$、$\sqrt{q_j r_k C_{jk}}$、$\sqrt{r_k p_i C_{ki}}$，以三个 Hilbert–Schmidt 范数的乘积控制即可。

## 3　卷积不等式

取[升温复盘](hotcomplex.md)的大胞边长 $W$，按当前真实相关长度选，$W/R$ 夹在两个正常数之间。取边长 $NW$ 的原格周期盒，$N\ge40$。记 $S_B=y_R\sum_{i\in B}\sigma_i$，对每胞角 $v_B$ 在 $i\sum_B v_B S_B$ 上按上节定义胞响应。全取 $v_B=v$，令 $C_B(v)$ 是零胞和 $B$ 的响应，$E$ 是此均匀配分在正虚轴的首根高度，以 $f$ 的单位计。设
$$
         b_B(v)=\sqrt{C_B(v)},\qquad D(v)=\sum_B b_B(v).
$$
在 $0\le v<E$ 上，$C_B(v)$ 的 Taylor 系数非负（零场各阶符号），且 $C_B(0)>0$（连通图、正耦合）。由 (1) 的胞版本和平移不变性，
$$
           0\le b_B'(v)\le \sum_A b_A(v)b_{B-A}(v),
                \qquad D'(v)\le D(v)^2.
$$
单胞平均压力的负二阶角导数为 $\sum_B C_B(v)$，在首根按二阶极点发散，故 $D(v)$ 亦趋无穷。从 $v$ 积分至首根得到
$$
                         D(v)\ge (E-v)^{-1}.                       \tag{2}
$$
关键是常数与胞数无关，即使该极点在单胞压力中的权重极小。

## 4　从 (2) 到高阶系数的一致多项式下盖

记每个正根高度为 $r_j$，按重数计入真实角的全部正根，包含取对数坐标后重复出现的根。由有限图偶整函数的配对分解，
$$
 \begin{split}
    p_N(f)&=N^{-3}\log\langle\exp(f\sum_B S_B)\rangle
            =N^{-3}\sum_j\log(1+f^2/r_j^2),\\
    a_n&=\frac2{N^3}\sum_j r_j^{-2n-2},\qquad
    s_n=E^{2n}a_n,\qquad n\ge0 .
 \end{split}
$$
没有额外二次多项式，因固定有限图的配分是指数型。$a_n=(2n+2)(-1)^n[f^{2n+2}]p_N$，$s_n$ 非增。下文先限于 $c_*\le E\le C_*$ 和 $a_0\le C_*$ 的环面。下页证明这些界对充分大的物理盒一致成立。设
$$
    d_n(B)=E^{2n}[v^{2n}]C_B(v).
$$
有共同 $c,C>0$，
$$
 d_n(B)\ge0,\qquad
 \sum_B d_n(B)=(2n+1)s_n,\qquad
 \sum_B e^{c\,{\rm dist}(0,B)}d_n(B)\le C^{n+1}.                   \tag{3}
$$
末式将[升温复盘 (2)](hotcomplex.md)用在一条根腿、一条指定胞腿和其余 $2n$ 条均匀腿，除以 $(2n)!$，视 $y_R$ 与当前相关长度的磁单位之比为有界常数。树长大于等于指定胞到根的距离。

**结论。** 对所有 $n\ge1$ 有
$$
                   \boxed{\quad c n^{-15/2}\le s_n\le C .\quad}     \tag{4}
$$
更强地，正根在 $[E,E(1+u)]$ 内的加权质量满足
$$
             M(u)=\frac2{N^3}\sum_{E\le r_j\le E(1+u)} r_j^{-2}
                      \ge c u^{15/2},\qquad 0<u<1/2.                \tag{5}
$$

证明。置 $v=E(1-\delta)$，$0<\delta\le1/2$。先由根表示得到所有 $k\ge1$ 的上盖
$$
                      s_k\le M(u)+C e^{-ku}.
$$
把 $D(v)$ 各根式中的级数分为 $k=0$ 项和二幂段 $l\le k<2l$，$l=1,2,4,\ldots$，再用平方根次可加性。首项由 (3) 与加权 Cauchy 至多付常数。第 $l$ 段在距根不超过 $Kl$ 的胞上由 Cauchy 至多付
$$
                C l^{3/2}\,l\, e^{-\delta l}
                               \big(\sqrt{M(u)}+e^{-lu/2}\big),
$$
因为胞数至多 $C_K l^3$，该段开方前的总和至多 $C l^2 e^{-2\delta l}(M(u)+C e^{-lu})$。外部由 (3) 加权 Cauchy 至多付 $C e^{-c'l}$，取 $K$ 足够大固定。环面格球体积只需要上界，故任意 $l$ 均可用。逐段相加，再代入 (2)，
$$
         \frac{1}{C_*\delta}\le D(v)
                 \le C_1 u^{-5/2}+C_2\delta^{-5/2}\sqrt{M(u)}.
$$
取 $\delta=c_1 u^{5/2}$，$c_1$ 足够小固定，使首项吸收至左边一半，得 $M(u)\ge c\delta^3$，即 (5)。再取 $u=1/(3n)$，有 $s_n\ge(1+u)^{-2n}M(u)$，故 (4) 成立。

(4) 只利用三维体积、逐胞指数尾和三点判别式。没有假定边缘幂指数或体积均匀的根间距。[下页](irtempedge.md)处理无限体积、连续切线及有限窗首根。
