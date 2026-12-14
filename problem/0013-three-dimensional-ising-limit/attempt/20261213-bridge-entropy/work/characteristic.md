# 两动量的特征线积分与单条轨道上的严格单调量

## 结论

固定题定模型的一条实际磁切线 $X$。全篇为条件候选。采用 02 [逐切线换轴 (1)–(3)][vec]、[长度和式 (1)–(3)][fiber]、[两槽能量的有限窗计算][speed]，08 [三参数置换 (1)][perm] 及[逐条抵消 (1)][vir] 及各自候选上游。严格性另用 03 [相对比较 (1)][rel]。不要求 $X$ 固定、回归或接近固定集，不限制双迹核。以下所有内积取实部。

记 $M$ 为内部质量，$\Lambda$ 为真长度，$D_X$ 为一份无迹剪切谱，$Z$ 为正长度上的偶剪切常波。按 02 [零动量 (1)–(3)][zero] 置
$$
 \begin{gathered}
 v_p=J_t\frac{p^2}{M^2+p^2}-J_w\frac{Mp}{M^2+p^2},
 \qquad Z_p=Z-v_p,\quad N_p=(1-\mu(e^{ipx}))Z,\\
 U_p=\mathscr R(p)N_p,\qquad h_p=MU_p/p,\qquad
 B_p=\langle Z,N_p\rangle,\quad Q(p,q)=\langle Z_p,N_{-q}\rangle .
 \end{gathered}
$$
$U_p$ 在这里只表示换轴后的波，与全偶点源无关。$p,q>0$，采用 02 [长度核][kernel] 的两参数次序，尤其 $N$ 中是负号。$Z$ 的配对先限正长度紧带，再按该稿及[混合稿][mixed]的尾界去掉截断。

写
$$
 K(p,q)=\langle\Lambda Z_p,\Lambda Z_q\rangle,\qquad
 S(p,q)=\frac{2pq}{(p+q)^2}
  \int\frac{m^2+pq}{(m^2+p^2)(m^2+q^2)}\,dD_X(m).
$$
$K(p,p)=S(p,p)$。新结论是沿单条切线，**每一对不同的正动量**都有
$$
 \boxed{\quad K(p,q)-S(p,q)=
  \frac{2(p-q)^2}{(p+q)^2}\frac{Q(p,q)}{q^2}>0
                        \qquad(X\text{ 非固定}).\quad}               \tag{1}
$$
固定时差恒为零。特别是将两套波各自归一后，实际的两点夹角严格更小。[短时补偿稿](delay.md)将给出另一对**夹角严格更大**的波。两处都是 Hilbert 空间中真实向量的比较。

在对角线上，$Q_p=Q(p,p)$ 留下下式
$$
 \boxed{\quad
 -2p^5\frac{d}{dp}\frac{Q_p}{p^4}
   = \mathcal E_X(p)
   :=p^2\|U'_p\|^2+p^2\|h'_p\|^2+\|h_p\|^2 .
 \quad}                                                            \tag{2}
$$
右侧在非固定时处处严格正。因此 $Q_p>0$，且 $p^{-4}Q_p$ 严格递减。这里求导的是换轴后的共同波，未对带高自旋尾的 $N_p$ 单独求图导数。

既有的 07 [压力下界 (1)][press] 和 02 [去相位 (1)–(4)][speed] 用中心平均将方程化成常微分方程。本页不对中心积分。关键是先扣掉**当前切线的实际质量谱**给出的 $S$，再把两个独立动量看成双曲方程的变量。这个扣除在每个质量上都准确抵消。

## 1　两条轴值与能量展开

先由 08 [逐条抵消][vir] 第一个混合差商前的公式，记
$$
 I(p,q)=\int\frac{m^2+pq}{(m^2+p^2)(m^2+q^2)}\,dD_X(m).
$$
有 $K= I/2+2(p-q)^2 F_X(p,-q,0)$。在[三参数式 (1)][perm] 取 $(p,0,-q)$，同一特解变成 $q^2 I/4$，故
$$
 Q(p,q)/q^2=I/4+(p+q)^2 F_X(p,-q,0).
$$
零输入由正侧趋零，$v_\delta\to0$，特解中的 $m^2/(m^2+\delta^2)$ 一致有界，另两分母留在正紧带，余项用置换后的连续性。相减即得 (1) 的等式。另由 02 的[零动量式 (5)][zero] 对 $Z$ 配对，见[混合式 (3) 后][mixed]，
$$
            K(p,0):=\langle\Lambda^2 Z_p,Z\rangle=2 B_p/p^2.         \tag{3}
$$

写 $c=(p^2+q^2)/2$，$\mathcal B_{p,q}(u,v)=\langle Mu,Mv\rangle+c\langle u,v\rangle$。按[全换轴 (3)][vec] 和 07 [有理项 (3)][old]，
$$
 \begin{aligned}
 U_p&=Y_p+R_p,\qquad Y_p=p^2\Lambda^2 Z_p/2,\\
 R_p&=Z-Z_p+p Z'_p-\tfrac12 p^2 Z''_p,\qquad
 (M^2+p^2)R_p=p^2(Z-Z_p+2p Z'_p).
 \end{aligned}
$$
两式的 $Z-Z_p$ 作为 $v_p$ 读。$R_p$ 的两偏振质量系数为 $p^3/(p\pm im)^3$。以下用 02 [速度稿 (4) 前][speed] 的单纤维计算
$$
                \mathcal B_{p,q}(Y_p,Y_q)=p^2q^2 K(p,q).
$$
具体是对 $\Lambda^2$ 两端的调和式取极化。该稿在取中心窗之差以前给出单条式的端点处理。$Y_p$ 在质量一次图内局部实解析，$R_p$ 在二次图内局部实解析，用同稿“全局图解析性”一节中取中心积分以前的长度尾和复调和估计。$\Lambda Z_p$ 的导数也用该长度尾与 $v_p$ 的普通范数解析性。只须局部界，且在每个正紧段对切线一致。

对光滑两变量函数 $F$ 写
$$
 b_q F=-F+q F_q-\tfrac12 q^2 F_{qq},\qquad
 \mathcal L F=p^2q^2(pF_p+qF_q)
       +\frac{p^2-q^2}{4}(p^2 b_q F-q^2 b_p F).
$$
把 $R_q$ 配到 $Y_p$，先用 $M^2+q^2$ 再补 $c-q^2$，得到
$$
 \mathcal B_{p,q}(Y_p,R_q)
   =\tfrac12p^2q^2(K(p,0)-K+2qK_q)
       +\tfrac14 p^2(p^2-q^2)(K(p,0)+b_qK).
$$
加上对换式及 $Y,Y$ 项，(3) 给出
$$
 \mathcal B_{p,q}(U_p,U_q)
  =c(B_p+B_q)+\mathcal L K+\mathcal B_{p,q}(R_p,R_q).                \tag{4}
$$

现在不使用齐次性。令 $s_m$ 为 $S$ 的被积函数，$d=(p^2+m^2)(q^2+m^2)$，$a=m^2+pq$。直接求导得
$$
 \mathcal L s_m
   =-(m^2+c)p^3 q^3\,\frac{a^3-3a m^2(p-q)^2}{d^3}.
$$
也可先将 $s_m$ 写成 $2pq(p/(p^2+m^2)+q/(q^2+m^2))/(p+q)^3$ 再代入。右边恰为两份 $R$ 偏振配对被积函数的负值，由 $(p+im)(q-im)=a+im(q-p)$。参数在正紧段时各导数至多 $C/(1+m^2)$。故 (4) 末两项合为 $\mathcal L(K-S)$。在 $p=q$ 处 $K-S$ 有二阶零点，得到
$$
                 \|U_p\|^2+\|h_p\|^2=2 B_p.                        \tag{5}
$$
这也说明在这里不需要把换轴能量的平均等号另当作单纤维输入。

## 2　正源的特征线

在 $p>q>0$，取
$$
 x=p+q,\qquad y=p-q,\qquad
 w=(p^2-q^2)^2/(pq),\qquad G(x,y)=w(K-S).
$$
有如下共轭公式
$$
 \mathcal L F=\frac{p^2q^2(p^2-q^2)}{8w}
                     (\partial_p^2-\partial_q^2)(w F).
$$
二阶项直接展开，一阶项用 $w_p/w=4p/(p^2-q^2)-1/p$ 和交换式，零阶项用 $(w_{pp}-w_{qq})/w=-2(p^2-q^2)/(p^2q^2)$。由 (4)–(5) 及 $\partial_p^2-\partial_q^2=4\partial_x\partial_y$ 得
$$
 \boxed{\begin{aligned}
 -\partial_x\partial_y G(x,y)&=\frac{p^2-q^2}{p^3q^3}\,\mathcal D(p,q),\\
 \mathcal D(p,q)&=c\|U_p-U_q\|^2+pq\|h_p-h_q\|^2\\
                &\hspace{12mm}+\tfrac12(p-q)^2(\|h_p\|^2+\|h_q\|^2).
 \end{aligned}}                                                     \tag{6}
$$
正号来自 $2(c(B_p+B_q)-\mathcal B_{p,q}(U_p,U_q))=\mathcal D$，尤其质量槽需先除以各自的动量。

$G(x,0)=0$。对固定 $y$，$x\to\infty$ 时 $K=O(1/x)$ 由对角和 Cauchy，$S$ 同阶，$w=O(y^2)$。故 $G(\infty,y)=0$。记 (6) 右侧为 $d(x,y)$。对有限矩形先积分，再送右端至无穷得
$$
 \boxed{\qquad
       G(x,y)=\int_x^\infty\!\int_0^y d(a,b)\,db\,da ,
                       \qquad 0<y<x .
 \qquad}                                                          \tag{7}
$$
因此 $G$ 在固定和时随间隔递增，在固定间隔时随和递减。还给出跨任意两个动量矩形的四角差符号。若 $X$ 非固定，$b(X)>0$，于是 03 [相对比较][rel] 中可取依赖该 $X$ 的有限包络比，得每个 $p>0$ 的 $N_p\ne0$。换轴为酉、内部无零质量，所以 $h_p\ne0$。由 (6) 最后一项，上述积分严格正，两个方向均严格。这证明 (1)，换序处理 $p<q$。固定时 $Z=0$ 于正长度，[03 逐条等价 (1)][center] 适用。

## 3　对角极限与累计量

写 $p_0=x/2$。以 $y\downarrow0$ 展开，由 (1) 有
$$
 G(x,y)=\frac{2y^4 Q(p,q)}{p q^3}
         =2y^4 Q_{p_0}/p_0^4+O_x(y^5),\qquad
 d(x,y)=2y^3\mathcal E_X(p_0)/p_0^5+O_x(y^4).
$$
第一式中 $Q$ 的局部光滑性也可由 $K-S$ 的二阶消去作解析除法得到，所引三参数连续性确定对角值。于 (6) 比较 $y^3$ 系数即得 (2)。由 $Q_p=O(p)$，来自 (3)、$v_p,N_p$ 的 $O(\sqrt p)$ 上盖及 $B_p=O(p)$，有
$$
             Q_p=\frac{p^4}2\int_p^\infty
                              \mathcal E_X(u)\frac{du}{u^5}.         \tag{8}
$$

按实际单位换算，$Q_p=pQ_1(\sigma_{-\log p}X)$，$\mathcal E_X(p)=p\mathcal E_{\sigma_{-\log p}X}(1)$。记 $q_X(t)=Q_1(\sigma_t X)$，$e_X(t)=\mathcal E_{\sigma_t X}(1)$。则
$$
 \boxed{\quad
 q'_X+3q_X=e_X/2,\qquad
 q_X(t)=\tfrac12\int_{-\infty}^t e^{-3(t-s)}e_X(s)\,ds .
 \quad}                                                            \tag{9}
$$
这是逐轨道、带方向的总量式。对任一有限对数区间 $I$ 还有共同常数
$$
                \int_I b(\sigma_t X)\,dt
                       \le C\int_I q_X(t)\,dt+C .                   \tag{10}
$$
证明如下。在 $P(Y)\le K\sqrt{b(Y)}$ 的好点用 03 [相对比较 (1)][rel] 得 $\|U_1\|^2\ge c_K b(Y)$。为控制低质量，$N_1$ 在 $M\le m$ 的范数可先于长度 $R$ 截断。高长度尾 $\le C P(Y) R^{-1/2+\delta}$，由 [02 混合 (1)–(2)][mixed] 的单带证明，将 $\sqrt b$ 各尺度用该包络控制。低长度部分全范数 $\le C P(Y)$，按 [02 全偶首项 (1)][even] 在 $mR\le1$ 时低质量范数 $\le C\sqrt{mR} P(Y)$。先取 $R$ 大再取 $m$ 小。换轴保持质量，故 $e_Y(0)\ge\|h_1\|^2\ge c'_K b(Y)$。坏点用 $b<P^2/K^2$，按[负指数稿第 4 节](index.md)的区间吸收法，得 $\int_I b\le C\int_I e_X+C$。由 (9) 和 $q_X$ 一致有界即得 (10)。

**目前的限度。** (2) 确实给出严格的物理单调量。它有量纲。换算为固定单位下的同一观测量，损失恰为 $3q_X$。若把 $q_X$ 误读成累积熵，就会错误排除非固定周期。对任一有界正周期输入，(9) 本身允许正周期输出。在反例平衡测度上，(9) 积分给 $\int e=6\int q$，也可由 [02 换轴速度 (1)][speed]、(5) 和尺度变换得到。还缺能抵消这一项的第二个物理符号。

[vec]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[fiber]: ../../20261211-ising-c4-02-entropy/infinite/fiber.md
[speed]: ../../20261211-ising-c4-02-entropy/infinite/speed.md
[perm]: ../../20261211-ising-c4-08-even-spectrum/permutation.md
[vir]: ../../20261211-ising-c4-08-even-spectrum/residue/virial.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[kernel]: ../../20261211-ising-c4-02-entropy/infinite/kernel.md
[old]: ../../20261211-ising-c4-07-radial-comparison/wave/speed.md
[press]: ../../20261211-ising-c4-07-radial-comparison/wave/pressure.md
[rel]: ../../20261211-ising-c4-03-even-channel/ray/relative.md
[center]: ../../20261211-ising-c4-03-even-channel/ray/center.md
[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
