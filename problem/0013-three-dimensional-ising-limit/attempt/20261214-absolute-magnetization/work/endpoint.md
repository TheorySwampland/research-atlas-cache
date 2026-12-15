# 固定一个平均端点，反解全部窗的强度

本篇直接处理有限格点的正磁源。用对数强度作变量，得到可逆的端点分配，并给出逆映射的精确熵界。在[下一篇](tail.md)中只施加一张事先给定的正源表，把跨格距场律的比较化为这张表上的费用。与[齐次正场中的端点](pressure-current.md)不同，本篇固定的是整张非均匀表上的总均值。

## 有限正源

令 $V_i=\sum_x w_{ix}\sigma_x$，$1\le i\le n$，各行有限支撑、非负而且非零，支撑允许重合。以下只取零场有限铁磁 Ising 图的自由态及其自由耗尽极限。取
$$
 P(a)=\log E\exp\Big(\sum_i e^{a_i}V_i\Big),\qquad
 \pi_i=e^{a_i} E_a V_i,\qquad D=\operatorname{diag}(\pi).
$$
$E_a$ 为上式的实倾斜。向每个格站加上 $n$ 种到同一正鬼点的边，边强度为 $e^{a_i}w_{ix}$。在空源电流中令 $N_i$ 为第 $i$ 种边的总重数。把这些强度分别乘 $e^{b_i}$，由配分函数展开直接得
$$
       \log E_a^\star e^{b\cdot N}=P(a+b)-P(a),
       \qquad E_a^\star N_i=\pi_i .
$$
零项之外的总重数为偶数。归一到总均值一时，$\pi_i$ 是归一强度测度。等价取样法是先按总重数重权，再均匀抽一个端点。不能先条件非空再均匀抽取。

## 正定性和逆映射

在二次型序下有
$$
 \boxed{\quad
 \nabla P=\pi,\qquad D\preceq\nabla^2P=D+B\preceq2D,\qquad
 B_{ij}=e^{a_i+a_j}\operatorname{Cov}_a(V_i,V_j).
 \quad}                                                            \tag{1}
$$
$B$ 作为协方差阵半正定，FKG 又给逐项非负。由 GHS，沿从零到现有场的线段，$E V_i$ 的方向导数非增，故 $\sum_j B_{ij}\le\pi_i$。对任意实向量 $u$ 使用 $2u_iu_j\le u_i^2+u_j^2$ 即得上界。此处没有对不同格距的截断二点作大小假定。

给定任意严格正向量 $\nu$，$P(a)-a\cdot\nu$ 有唯一极小点 $a(\nu)$。确实，由 GKS 或 FKG 对递增指数的乘积下界，$P(a)\ge\sum_i\log(1+e^{2a_i}EV_i^2/2)$。对任意大 $\nu_i$ 可把二阶换成足够大的偶阶，故目标函数在无穷远一致趋于正无穷。由 (1) 和隐函数定理，$\nabla P$ 是全空间到正锥内部的解析双射，在极小点 $\pi=\nu$。写
$$
      P^*(\nu)=a(\nu)\cdot\nu-P(a(\nu)),\qquad
      E(\nu)=\sum_i\nu_i(\log\nu_i-1).
$$
矩阵求逆给 $\frac12\nabla^2 E\preceq\nabla^2P^*\preceq\nabla^2 E$。沿两种指定端点数的线段积分两次，若 $Q_\nu$ 表在 $a(\nu)$ 下全部端点计数的联合律，则
$$
 \boxed{\quad
 \tfrac12 d(\nu,\mu)\le D_{\rm KL}(Q_\nu\Vert Q_\mu)\le d(\nu,\mu),
 \quad d(\nu,\mu)=\sum_i\left[\nu_i\log\frac{\nu_i}{\mu_i}-\nu_i+\mu_i\right].
 \quad}                                                            \tag{2}
$$
确实中项的对数密度比为 $(a(\nu)-a(\mu))\cdot N-P(a(\nu))+P(a(\mu))$，取期望即为 $P^*$ 的一阶余项。$d$ 是独立 Poisson 计数的相对熵。真实计数不独立，甚至可只取偶总数，两个常数仍与剂量、表长、温度、格距和支撑重叠无关。式 (2) 两端都在同一个底模型上调整强度。

## 一个平均端点的磁化单位

取 $J(0)=0$。对非零正权磁化 $V$ 令
$$
              J(V)=\min_{u>0}\ \frac{E e^{uV}}{u}.
$$
记解为 $u(V)$。它恰好满足 $u E_u V=1$，这是 (1) 的单变量情形。对由 (1) 的各窗组成的 $V=\sum_i e^{x_i}V_i$，最优强度 $a=x+\log u(V)\,\mathbf1$ 满足 $\sum_i\pi_i=1$。令 $H(x)=\log J(V)$，则
$$
 \boxed{\quad
 \partial_i H=\pi_i,\qquad
 \operatorname{Var}_{\pi}(v)\le v^T\nabla^2 H\,v\le2\operatorname{Var}_{\pi}(v).
 \quad}                                                            \tag{3}
$$
这里 $\operatorname{Var}_\pi(v)=\sum\pi_i v_i^2-(\sum\pi_i v_i)^2$。对 $H(x)=\min_b [P(x+b\mathbf1)-b]$ 用包络公式，再用
$$
              v^T\nabla^2H\,v=\min_c(v+c\mathbf1)^T(D+B)(v+c\mathbf1)
$$
及 (1) 即得。任意指定正概率表都可作为 $\nabla H$ 的值，源比唯一。

沿用上述 $x$ 和 $\pi$，对 $b_i\ge0$ 有有限幅度的双边比较
$$
 \boxed{\qquad
 \sum_i\pi_i b_i
 \le\frac{J(\sum_i b_i e^{x_i}V_i)}{J(\sum_i e^{x_i}V_i)}
 \le\left(\sum_i\pi_i b_i^2\right)^{1/2}.
 \qquad}                                                           \tag{4}
$$
下界也可由 $J(V)=\inf_{\lambda>0}\lambda E\exp(V/\lambda)$ 的联合凸性及齐次性得到。直接验算 $v\mapsto J(\sum v_i V_i)$ 的 Hessian，乘以两侧对角阵 $\operatorname{diag}(v)$ 再除以 $J$，得 $\nabla^2 H-\operatorname{diag}(\pi)+\pi\pi^T\succeq0$。同理 $y\mapsto J(\sum\sqrt{y_i}V_i)^2$ 的 Hessian 经相同变换为 $\frac12\nabla^2H-\operatorname{diag}(\pi)+\pi\pi^T\preceq0$。在原点表取两条支撑超平面给 (4)，允许 $b_i=0$ 由连续性。该结果允许按单站分块，也可先将站点合为任意窗。

若 $z=u(V)\sqrt{EV^2}$，用 GHS 与单窗配分下界得
$$
       1\le z\le\sqrt{2(e-1)},\qquad
       1/2\le\log E e^{u(V)V}\le1 .                              \tag{5}
$$
确实 $1=u E_u V\le u^2 EV^2$，且沿射线的平均磁化为凹函数，从零到现强度的积分介于终值乘长度的一半和全值之间。再用 $1+z^2/2\le E e^{uV}$。故 $J$ 和 $L$、$A$ 一样，在正锥上与二范数有普适双侧比较。

## 对数尺度上的精确公式

对一个有限正窗表，将剂量的对数 $x_i(t)$ 看作时间曲线，由 (3)
$$
       H'=\sum_i\pi_i x_i',\qquad
 \sum_i\pi_i x_i''+\operatorname{Var}_\pi(x')
       \ \le\ H''\ \le\
 \sum_i\pi_i x_i''+2\operatorname{Var}_\pi(x').                     \tag{6}
$$
例如固定物理高斯窗，$R=e^t$，格点剂量为 $e^{x_z}=R^{-3}\exp(-|z|^2/(2R^2))$，$V_z=\sigma_z$。记 $W_z=|z/R|^2$。对 $H(t)=\log J(M_{1/R}(e^{-|\cdot|^2/2}))$ 有
$$
       -H'=3-E_\pi W,\qquad
       -2E_\pi W+\operatorname{Var}_\pi W
       \le H''\le -2E_\pi W+2\operatorname{Var}_\pi W.               \tag{7}
$$
有限支撑先截断到格盒。固定 $t$ 附近剂量及一、二阶导数在格点绝对可和，故最优解及导数可传到全格。这里的 $\pi$ 恰是原图在总端点均值一时，抽取一个端点所见的位置律。

更精确地，(6) 左端与 $H''$ 的差是
$$
 \min_c\left[(c+E_\pi x')^2+
       \operatorname{Var}_{a}\Big(\sum_i (x_i'+c)e^{a_i}V_i\Big)\right]\ge0.
$$
因此一侧尺度弦差可以用端点位置方差和同场一次磁方差来检验。仅有 (6) 的常数不够给出符号。

## 单位比、弦差和高斯卷积反演

对任一非零正窗 $f$ 写 $J_R(f)=J(M_{1/R}(f))$。有
$$
 \boxed{\quad \mathrm C\ \Longleftrightarrow\
       \forall f\in\mathcal P,\quad
       \lim_{R\to\infty}J_R(f)/J_R(p)\ \text{存在}.\quad}             \tag{8}
$$
这里无需调用[分散的端点表](tail.md)。(5) 与[零场配对矩界](absolute.md)足以沿紧序列传递 $J$。同样的界说明若两枚实际场在某个恒定换单位后每个正窗有相同的 $J$，则远窗比较可以取到任意多个独立副本。具体地，由 (6) 号[滑动红外界](noise.md#对角和混合的伸缩序)和 MMS，互隔 $D$ 的两枚固定形状正窗的协方差为 $O(1/D)$，由[正关联估计](absolute.md#由-fkg-得到独立性)即可。也可沿用该篇的大盒平均法。

取 $U=X(f)$ 和 $V=Y(f)$，标准正态 $G$ 独立。先对等权副本用中心极限定理，$J(\sigma G)=\sqrt e\,\sigma$ 给 $\|U\|_2=\|V\|_2$。再保留一枚窗，让其余副本产生任意方差的高斯，故对 $s\ge0$ 下式两场相等：
$$
 \log J(U+\sqrt{s}G)=
       \min_{u>0}\left\{\log E e^{uU}+\tfrac12 su^2-\log u\right\}.
$$
在此极限中，复制和的标准差有界，次高斯上界一致，允许传递指数矩。目标函数严格凸，唯一解 $u_s$ 满足 $s u_s^2\le1$。包络导数为 $u_s^2/2$，故读回 $u_s$ 和 $E e^{u_s U}$，当 $s\to\infty$ 时 $u_s\to0$。解析性、极化和紧性恢复全律。

因此[三尺度弦差 (1)](chord.md)同样适用于 $J$。证明仅需正齐次、三角不等式、正锥保序、单位可比和以上反演。对数剂量归一化还使其有[平滑单位 (2)](noise.md)的严格负对数斜率。确实，在某切线 $T$ 上取 $U_t=T(D_{e^t}f)$，固定 $u=u(U_0)$，由伸缩凸序及 $\cosh''(ux)$ 关于 $x$ 的二阶导数下界 $u^2$（即 $(d/dx)^2\cosh(ux)\ge u^2$），
$$
  E e^{uU_0}-E e^{uU_t}\ge \tfrac12 u^2(EU_0^2-EU_t^2)\ge c_f t .
$$
比较同一 $u$ 给出 $J(U_0)-J(U_t)\ge c'_f t$。另一方向由一阶窗导数的矩界。原格导数经包络公式和指数一致可积传到每条切线，遂有 (2) 型估计。

## 端点位置的不等式

给定严格正、快降的物理窗 $f$，令 $A(x)=-3-x\cdot\nabla\log f(x)$、$B(x)=-x\cdot\nabla A(x)$。先取 $A,B$ 至多多项式增长的情形。对 $x_z(t)=-3t+\log f(e^{-t}z)$ 有 $x_z'=A(e^{-t}z),x_z''=B(e^{-t}z)$。对每个尺度以总端点均值一的实场 $\alpha_z=\exp(x_z+\log u)$ 计算。由 (6) 后的精确公式，若
$$
 \limsup_{R\to\infty}\left[
      E_{\pi} B+\operatorname{Var}_\pi A+
      \min_c\left\{(c+E_\pi A)^2+
       \operatorname{Var}_{\alpha}\Big(\sum_z(A(z/R)+c)\alpha_z\sigma_z\Big)\right\}
 \right]\le0 ,                                                      \tag{9}
$$
则这个窗满足一侧弦差。确实括号是对数半径二阶导数，按[正三角核](chord.md#沿整条伸缩轨道)积分即可。若在全部此类窗成立，则足以推出每枚切线的尺度律，因任意紧支正窗加上任意小正高斯后都属于该类，可先到切线再送尾系数到零。反向在每条切线上固定时，括号趋零，原因是格点的前两阶窗导数均由 Schwartz 窗给出，最优强度与隐式导数传到切线，而 $\log J$ 在该轨道精确仿射。这里需要 $f$ 连同其一、二阶伸缩导数属于 Schwartz，以上可取 $f\in\mathcal S$。

式 (9) 涉及正场端点的一个常规位置方差与消去总数后的磁方差。正性给这两项下界，尚缺与 $-E_\pi B$ 精确匹配的上界。
