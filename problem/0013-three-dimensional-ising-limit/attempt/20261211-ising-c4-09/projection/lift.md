# 加一枚外角提升整个方向

Lacia，ising-max-09。候选。用[局部稿 (1) 的首行](local.md)（c137f13b）、[启动 (1)](../rank/start.md)（71cd759d）、05 [复鞅差 (2)–(4)][mart]（49a80232）。证明[局部稿 (1) 的次行](local.md)可以彻底删除外部上确界项。另给对称平均的二阶控制，后者用到实际切线的外部点插入。

## 正方向

题定三维临界零场原格，$Q_{5L}(o)$ 不碰有限非负角表 $u$ 及非负测试 $w$，$F(u)<1$。沿用原格单位，写
$$
       q_j=-D_j\log M(u),\quad p_j=D_wq_j,\quad
       A_P(u)=E[e^{i\sigma(u)}\mid\sigma_P]/M(u).
$$
存在模型常数 $d,c,\eta>0$，使 $q_o\le d g_L$ 时
$$
 \boxed{\begin{aligned}
     |p_j-p_o|&\le C(|j-o|_\infty/L)^\eta p_o
                          &&(|j-o|_\infty\le cL),\\
     \|D_w A_{Q_L(o)}\|_\infty&\le C p_o/g_L .
 \end{aligned}}                                                     \tag{1}
$$
$w$ 也可为无穷远磁标，此时 $p_j=D_j J$。不限制任何终点距首根的余量。

只需证 $w=e_y$，再用线性和正权。把 $u_y$ 增加 $\theta\ge0$，取
$$
    \lambda=\frac{\sin\theta}{\cos\theta-q_y\sin\theta},\qquad
                  0\le\theta<\arctan(1/q_y).
$$
$q_y=0$ 时右端取 $\pi/2$。$\lambda$ 可取遍 $[0,\infty)$，而且逐图样都有精确恒等式
$$
 \begin{aligned}
    q_j(u+\theta e_y)&=q_j(u)+\lambda\,p_j,\\
    A_P(u+\theta e_y)&=A_P(u)+\lambda D_y A_P(u).
 \end{aligned}                                                      \tag{2}
$$
这只用 $e^{i\theta\sigma_y}=\cos\theta+i\sigma_y\sin\theta$。同一更新见[单站移角 (3)](../row/walk.md)。新角表在首根前。确实在 $r\in[0,1]$ 上其配分除以原 $M(ru)$ 为 $\cos(r\theta)-q_y(ru)\sin(r\theta)>0$，因 $q_y(ru)\le q_y(u)$。

现在只选一次 $\lambda=d g_L/p_o$，$p_o\ge G_{oy}>0$。原角及新角都满足中心 $q_o\le2d g_L$，故可取 $d$ 充分小让两者同时适用[局部稿 (1) 首行](local.md)和[启动 (1)](../rank/start.md)。两份局部变化相减即得 (1) 首行。由启动和[复鞅差][mart]两份 $A_{Q_L}$ 上确界均为 $O(1)$，相减得次行。固定格表送远时可逐图样读导数，或只传递 (1) 所给的配对估计。也可对[正钉相位](../rank/start.md)求导，由 $|A_P(+)|\ge1$ 得 $D_w\Phi_P\lesssim p_o/g_L$，$P\subset Q_L(o)$。

## 在定小比例上取对称平均

设 $l=\lfloor\rho L\rfloor$，$0<\rho<c$ 固定，$f$ 是 $Q_l(o)$ 上均匀概率表。在 (1) 的条件下，
$$
 \boxed{\quad
       |p_f-p_o|\le(C\rho^2+o_{L\to\infty;\rho}(1))p_o .
 \quad}                                                             \tag{3}
$$
$o(1)$ 对全部允许的角表、外方向和盒心一致。先选 $\rho$，再令 $L$ 充分大。没有在原格上断言任意格宽的二阶差分有一致的导数界。

所需输入为 t13s [整张核 (1)][kernel]（176765b9）及 t16w [点插入末式][point]（e7114716，另见 t16v [整壳导数 (1)][derivative]，ede363bd）。对任意只读 $Q_L(o)$ 内壁的实或复 $H$，$\|H\|_\infty\le1$，先证
$$
      \left| E[(\sigma(f)-\sigma_o)H]\right|
          \le(C\rho^2+o_{L\to\infty;\rho}(1))g_L .                 \tag{4}
$$
平移到 $o=0$。任取 $L\to\infty$，抽磁化场收敛的子列，格单位 $g_L$。内端为 $Q_{L/4}$，外端为 $Q_{L/2}$ 外。用整张核稿的独立边际耦合，把 $H$ 先在外侧对极限场条件平均，再沿子列弱星收敛到一份外侧 $H_*$，$\|H_*\|_\infty\le1$。对内端光滑紧支测试 $a$，有
$$
      E[X_L(a)H]\longrightarrow E[X(a)H_*] .
$$
确实先在独立边际中把 $K_L$ 换成 $K$，用二次范数收敛和内端的统一二矩。再换内测试，用二矩一致可积和边际耦合，最后对外端应用弱星收敛。若逐行耦合空间不同，作条件平均后的函数均在同一外场边际上。指示盒平均可由二点局部可积性和光滑逼近传递。中心单站可先用更小的固定比例光滑平均代替，误差在 $g_L$ 单位下随比例趋零。具体地，把两站各用其距离量级小盒上的预测代替，磁系数相同、预测上确界至多 $C g_{\rm 距离}$，再用 t13s [有号投影 (2)][signed]，如[局部稿 (3)](local.md)所用的预测步骤。它在此处对任意 $H$ 只需绝对误差。

极限外测 $H_*$ 距中心有固定间隔。[点插入][point]给 $z\mapsto E[X(z)H_*]$ 在中心小邻域内的二阶导数统一有界。对称平均的一次项为零，故 (4) 沿任意序列的上极限都满足同一上盖。最后在 (4) 中取由 (1) 次行归一的 $D_w A_{Q_L}$，它只读内壁，和内站自旋配对为 $i p_j$。得到 (3)。

## 一个站的方向乘积

$w,y$ 为任意两份非零非负外表，$p_j=\Gamma_{jy}, r_j=\Gamma_{jw}$，仍假设 $q_o\le d g_L$。则
$$
       \boxed{\quad
            \frac{p_o r_o}{\Gamma_{yw}}\le C g_L^2 .
       \quad}                                                       \tag{5}
$$
以小固定倍 $L$ 上的均匀概率窗 $f$ 用 01 [删根 (0)][inc]，左侧 $r_f\asymp r_o$，右侧的行和 $\Gamma_{fj}\lesssim g_L^2$ 用 $\Gamma\le G+q q^\top$、二点可积及[局部 (1)](local.md)，分母 $p_j\asymp p_o$ 也由 (1)。有界 $L$ 可用单站版。故在 $y$ 送远、取 $J$ 为时间时，若 $o$ 距两份源至少 $R$，$q_o$ 不超过充分小的格常数，则
$$
      (D_oJ)\,\frac{d q_o}{dJ}\lesssim g_R^2+q_o^2 .              \tag{6}
$$
取最大允许的二幂 $L\le R/6$ 即可，$g_L\asymp g_R+q_o$。后续[方向增长](growth.md)还需要 (3) 的二阶收益。

[mart]: ../../20261211-ising-c4-05/zero/martingale.md
[kernel]: ../../20261211-tangent-uniqueness/box/kernel.md
[point]: ../../20261211-conformal-locality/local/point.md
[derivative]: ../../20261211-tangent-uniqueness/harnack/rotation/derivative.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[inc]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
