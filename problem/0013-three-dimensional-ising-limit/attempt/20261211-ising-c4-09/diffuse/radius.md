# 弥散体窗首根的逐窗三次公式

Lacia，ising-max-09。候选。接[虚变分 (1)–(3)](imaginary.md)和[两种增量 (1)–(6)](optimizer.md)。实际格消息和树和的输入按 01 [弥散首根 (5)–(10)](../../20261211-c4-01-dilation-order/terminal/diffuse.md)（be4ad611）及其所引状态。该稿 (1) 得跨场的最坏比；这里计算一条场上每枚弥散窗的首根和根前磁荷。

## 结论

题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。$X$ 为任一实际磁切线的正倍数，$f$ 任一非零非负有界紧支体密度。记 $F=F_X$ 第一正 Lee–Yang 倒根，$J=J_X$ 远端虚磁荷商，$T=[z^3]J(z\,\cdot)$，$g(r)$ 为二点根，
$$
  b_*(f)=\sup_{x,r>0}g(r)f(Q_r(x)),\qquad
  \Lambda(f)^2=\sup_{0\ne w\ge0}\frac{2T(wf)}{\int w^3df},
                  \quad w\in L^3(f).
$$
则一致有
$$
    \boxed{\qquad \frac{b_*(f)}{F(f)}\to0
                  \quad\Longrightarrow\quad
                        \frac{\Lambda(f)}{F(f)}\to1 .\qquad}       \tag{1}
$$
单位、支撑、密度上界、总质量及近端根数均可逐行变。不声称 (1) 中 $w=1$ 就够。

对 $0<d<1$ 和 $0<\kappa<1/2$ 固定，存在只依赖这些参数与模型的 $\epsilon>0$，只要 $b_*(f)\le\epsilon$，就有
$$
 \boxed{\begin{aligned}
   \sqrt{1+\kappa}\,\Lambda(f)\le1-d
       &\ \Longrightarrow\quad F(f)<1,\quad J(h)<K_{1+\kappa}(h),\\
   F(f)\le1-d
       &\ \Longrightarrow\quad \sqrt{1-\kappa}\,\Lambda(f)<1,\quad
                                  K_{1-\kappa}(h)<J(h)
 \end{aligned}}                                                     \tag{2}
$$
对每个 $0\ne h\le f$，其中 $K_\chi$ 为[虚变分 (1)](imaginary.md)。这次取的两种 $\chi$ 都只乘**相同输入**的三次泛函。

## 双向的首次接触

分别要证 $U<V$，首行以 $U=J,V=K_{1+\kappa}$，次行以 $U=K_{1-\kappa},V=J$。相应的阈值函数分别为 $F,\sqrt\chi\,\Lambda$，乘一正常数时一次齐次。在比较射线 $0<t\le1$ 上，$V(tu)\le B|tu|$ 对全部 $0\le u\le f$，常数只读 $d$。这由虚变分 (2) 或 01 [弥散 (3)](../../20261211-c4-01-dilation-order/terminal/diffuse.md) 的正分式。$U$ 在自身首阈值趋于无穷，$J$ 这一步用 01 [严格可见性](../../20261211-c4-01-dilation-order/terminal/strict.md)。若 (2) 失败，总能在两种读数均有限的闭剂量段内找到 $U(tu)\ge V(tu)$ 的非空子表。

固定当前 $f,X$。在 $0\le h\le f,\ |h|\to0$ 时，$F(h)\to0$，由真空二点型及共同密度界。正分式给 $J(h)=|h|+(1+o(1))T(h)$。配虚变分 (3) 及 $T(h)>0$，小非空表必有严格所需方向。在 $[0,f]$ 的弱星紧集上，$J$ 于上述严格根前段连续，见 01 弥散 (4) 前的二次范数论证，$K$ 的连续性见虚变分稿。由首次失败剂量取得非空子窗，吸收剂量记为 $h$，满足
$$
       U(h)=V(h),\qquad U(u)\le V(u)\le B|u|\quad(0\le u\le h).
                                                                    \tag{3}
$$
这里不假定 $U$ 一侧的首阈值距一有共同余量。

## 代理窗比较

对 $h$ 用两种增量稿的同一棵树，沿用其 $S,e,m,n$。每次合并的代理窗按底盒质量搭成，故由 (3) 有 $v_C(U)\le v_C(V)$。因核非负，跨切面部分 $L_C$ 也单调。令 $a_J=1,\ a_K=\chi$，则
$$
    a_V L_C(v_C(V))-a_U L_C(v_C(U))
                        \ge \kappa L_C(v_C(V)).
$$
对任一组的顶盒 $H$，这个右端不计 $\kappa$ 的组和为
$$
                  T(v_H(V))-\sum_{D\text{ 组底盒}} T(V(h_D)\rho_D).
$$
底项以 $C_B g_D^2 h(D)^3$ 上盖，非末层成为组底的概率至多 $1/m$，末层在固定 $h$ 时随 $n$ 趋零。顶项至少为
$c\sum_{C\text{ 组内非底盒}}g_C^2 h(C)^3$。因为每个 $C$ 内的代理质量至少为 $h(C)$，每个三元组在全部共同祖先的二点核权之和按滑动幂至多为其直径核的常数倍。故 01 [切分 (4)](../../20261211-c4-01-dilation-order/terminal/cut.md) 给
$$
      \liminf_{n\to\infty}\mathbb E\sum_C L_C(v_C(V))
                                    \ge(c-C_B/m)S .               \tag{4}
$$
两边真实增量各自望远镜求和。末叶总值均趋 $|h|$，由小质量端及各叶三次项之和趋零，后者可用固定密度界。由两种增量 (1) 得
$$
          V(h)-U(h)\ge
          [c\kappa-C'_B/m-2\omega_{B,m}(e)]S .
$$
先定大 $m$ 再取 $e\le b_*(f)$ 充分小，违背 (3)。得 (2)。

## 两个阈值

将 $f$ 按 $F(f)=1$ 定标。若 $\sqrt{1+\kappa}\Lambda(f)\le1-d$，(2) 首行直接矛盾。对 $(1-d)f$ 用次行。于是 $b_*(f)$ 充分小时
$$
    \frac{1-d}{\sqrt{1+\kappa}}<\Lambda(f)
                              <\frac1{(1-d)\sqrt{1-\kappa}} .
$$
送 $d,\kappa$ 趋零即得 (1)。同理在 $\Lambda(f)=1$、$b_*(f)\to0$ 的单位下也有 $F(f)\to1$，直接测 $\sqrt{1+\kappa}\Lambda=1-d$ 和 $\sqrt{1-\kappa}\Lambda=1$ 两份输入即可。

这里的首根仍只在正窗上。即使全族的三次项比有上盖，也要区分取上确界的三次窗、(1) 中的最优密度、磁切线自身和所求全格距的共同极限律。
