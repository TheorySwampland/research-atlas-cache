# 分离盒列需要幂多枚贴近一的内窗根

ising-05 · Lacia。候选条件证明。接[最高次项 (1)](minor.md)、09 [盒列 (1)–(6)][column]、[命中矩 (1)][moment]、[平移 (1)–(3)][hit]。原格模型固定三维最近邻、单位耦合、精确临界、零场无限体积自由态。仅用同一条非负角射线，所有计数都是数学上的概率，不作数值抽样。

## 结论

假定[外窗 (1)](aperture.md)的整套数据。即非负有限表 $v$ 支在 $Q_{R/8}$，$F(v)<1$，$T=J(v)$，$Tg_R\le N^{\epsilon_0}$，$R\ge100N$。在距中心 $R$ 至 $2R$ 处有 $N$ 个互距至少 $8s|i-j|$ 的点，每点 $q_i(v)\ge d g_s$，$s=\lfloor R/(20N)\rfloor$，$d>0$ 固定。$\epsilon_0$ 取 09 [盒列][column]所许的充分小正数。令 $\lambda_i(v)$ 为 $M(zv)$ 的正根倒数，按重数降序排列。存在模型及 $d$ 决定的 $\kappa,\xi,c_*>0$，使 $N$ 充分大时，取唯一的 $0<y_*<1$ 满足 $J(y_* v)g_R=c_*$，则
$$
  \boxed{\quad
        1-\lambda_{\lfloor N^\kappa\rfloor}(v)
              \le N^{-\xi}\min\{g_R |v|,\ 1-y_*\}.
  \quad}                                                             \tag{1}
$$
由此任何只有有界枚近根的族均不满足这种分离列。这里不要求各根有统一留数下盖。假设中没有逐个小窗的首根余量。若 $Tg_R$ 小于某固定阈值，[清洁点 (1)](point.md)已给 $q_i(v)\lesssim g_R$，与 $g_s/g_R\gtrsim N^\alpha$ 不相容，故可以统一选 $c_*$。下文 $1/2<\alpha\le\beta<1$ 为所用的滑动幂，记 $p=|v|$。有 $p g_R\lesssim1$，由 01 [质量界 (3)][count]。

## 按同一根收取一次费用

选 09 [放大后的一档 (3)–(5)][column]。用其 $s\le l=o(R)$、$n\le N$ 枚盒 $Q_l(z_j)$，按新编号中心距至少 $4l|j-k|$，故 $n l\lesssim R$。每盒取均匀总质量 $g_l^{-2}$，合为 $\mu$，$M_0=n/g_l^2$。令 $u=xv,\ t=J(u)$，点号表示按 $t$ 求导，$h_i=D_iJ(u)$，$a_i=q_i(u)/\sqrt{h_i}$。采用该稿的 $P\ge1,b>0$ 及
$$
 E(t)=\{i\in\operatorname{supp}\mu:P/8\le h_i\le 8P,\quad
                         q_i(u)\le 8 b\sqrt P\},\qquad b\sqrt P\lesssim g_l .
$$
上游[外窗 (3)](aperture.md)给
$$
  \int_0^T\sum_{i\in E(t)}\mu_i(\dot a_i)_+\,dt
      \gtrsim M_0 b/\log N,\qquad
                   \frac{M_0 bP^{3/2}}{T\log^2N}\gtrsim N^\delta
$$
对某个固定 $\delta>0$。$P\lesssim1+Tg_s\lesssim N^{\beta+\epsilon_0}$。

在[带端根](turnover.md)中取一端为无穷远标，另一端为 $v$。只记录完整根 $K$ 碰到的观测站。以 $E_*$ 表固定时刻的重权根平均，$\langle\cdot\rangle$ 表再对 $dt/T$ 积分。令
$$
     X_j=\sum_{i\in E(t)\cap Q_l(z_j)}\mu_i\mathbf1_{i\in K},
         \qquad X=\sum_{j=1}^n X_j .
$$
由[一次抵消 (1)](turnover.md)，$E_*\mathbf1_{i\in K}\ge h_i^{3/2}(\dot a_i)_+$。故可固定 $0<\eta<\min(\delta,1/2)$ 使
$$
                \langle X\rangle\ge N^\eta .                         \tag{2}
$$
尤其只计真实命中足够。

这些根平均可以在每个固定试验上传递。先在充分大的连通自由图上做，远站除以零场远端二点，先耗尽再送远，见 09 [沿正剂量积分][hit]。沿 $0\le x\le1$，配分有统一正下盖，所有用到的母图有限阶导数收敛，时间密度 $dJ(xv)/dx\ge p$。给定 $N$ 后观测站集有限，记录其子集即可。可对这些概率作为 $x$ 的有界函数取弱星收敛子列，先以任意非负有界可测函数积分再取极限，这使有限组固定子集的所有下列界同时成立，随后可按最终的 $E(t)$ 分片。不需要余图在无限体积的联合收敛。

令
$$
      B(t)=P\sum_{i\in E(t)}\mu_i\dot q_i .
$$
因 $q_i$ 非减，$\int B(t)\,dt/T\lesssim P n/(T g_l)\le C N^{C_0}$，这里用 $Tg_R\gtrsim1$。在一枚盒上只取活动站，$\sup_i\sum_k\mu_k\Gamma_{ik}\lesssim1$，求和也只在该盒活动站。确实 $\Gamma_{ik}\le G_{ik}+q_i q_k$，同盒二点用 $2\beta<3$ 的体平均，$q_i\lesssim g_l$。按 [09 命中矩 (1)][moment] 在各盒分别使用，取该稿的第一端为远标，得对每个固定整数 $r\ge1$
$$
       \left\langle\sum_j X_j^r\right\rangle\le C_r N^{C_0},
                  \qquad \langle X^2\rangle\le C N^{C_0+1}.          \tag{3}
$$
上游的 $B$ 在一盒上至多 $8P\sum_{i\in E(t)\cap Q_l}\mu_i\dot q_i$，故幂 $C_0$ 不依赖 $r$。这里只要求有限个固定阶，决不在增长阶数上使用 (3)。

## 多盒同时命中

置 $\gamma=\eta/8$，固定 $\sigma\in(0,1)$ 充分小使 $2\alpha(1-\sigma)>1$。再取充分小的 $\theta>0$ 使 $2\alpha(1-\sigma)(1-\theta)>1$。设 $m$ 为随 $N$ 增长的偶数，$m\le N$，取 $k=\lfloor\theta m\rfloor$。令 $I$ 为盒序的一段连续区间，长度 $L\ge N^\gamma$，$D=\lfloor L^{1-\sigma}\rfloor$。定义
$$
        Y_I=\sum_{\substack{j_1,\ldots,j_m\in I\\
                        |j_a-j_b|\ge D\ (a\ne b)}}
                         X_{j_1}\cdots X_{j_m}.
$$
求和按有序表。若 $\mathcal T$ 为时间集合，且对其中每个 $x$ 都能选 $0\le y\le x$ 使[最高次项 (1)](minor.md)中的
$$
     e=x b_y\left(1+\frac{x-y}{1-x\lambda_{k+1}(v)}\right)
                                \le C g_{Dl}                         \tag{4}
$$
对所用站表成立，则有某个固定 $\tau>0$ 使
$$
   \boxed{\quad
       \langle\mathbf1_{\mathcal T}Y_I\rangle
                   \le C^m N^{C_1} L^{-\tau m}.
   \quad}                                                             \tag{5}
$$
$C_1$ 不随 $m$ 变化。这里只在每个时刻用一份母图谱表。

从每枚所选盒取一活动站，得 $m$ 站的 $S$。按盒序重排后，两站距至少 $cDl$ 乘新编号差。故该稿 $u^2\lesssim g_{Dl}^2$，因为 $\sum_{j\ge1} j^{-2\alpha}<\infty$。另有 $a\lesssim g_l$。式 (4) 于是给
$$
 \Pr_*(S\subset K)
   \le C^m g_l^{2m}D^{-2\alpha(m-k-1)}
               \left(1+\frac{mP}{g_l^2}\sum_{i\in S}\dot q_i\right).
$$
这只用到最高次的真命中系数。每站乘 $\mu_i$，先在各盒内分别求和。第一项抵消 $g_l^{2m}$，第二项只余对单站求和的 $m B(t)$ 上盖。再对至多 $L^m$ 份表求和、积分，得
$$
    \langle\mathbf1_{\mathcal T}Y_I\rangle
       \le C^m N^{C_1} L^m D^{-2\alpha(m-k-1)} .
$$
取整可并入 $C^m$，由参数选择得 (5)。关键为不在增长的 $m$ 阶付阶乘，也不按 $\dot q_i$ 的上确界结算。

## 从分散或集中二择一

在 (4) 对所有上述 $I$ 都成立的时间集合 $\mathcal T$ 上，若 $m$ 是充分小的固定正幂，则
$$
               \langle\mathbf1_{\mathcal T} X\rangle=o(N^\eta).
                                                                    \tag{6}
$$
为证，先按 (3) 的充分大固定 $r$ 和 Markov，使 $\max_j X_j>N^{\eta/4}$ 的概率小于 $N^{-C_0-5}$。再按 (5) 对至多 $N^2$ 个区间求和，$\mathcal T$ 上有任何 $Y_I\ge1$ 的概率也小于 $N^{-C_0-5}$。这两种情形的 $X$ 期望用 (3) 的二阶矩和 Cauchy 可略。

其余记录若有 $X\ge N^{3\eta/4}$，从全序列起步。记当前段质量为 $W$。若没有长至多 $2D+1$ 的子段质量至少为 $W/(2m)$，则逐个选 $m$ 个相距至少 $D$ 的盒，每一步删掉先前已选盒的禁区后仍有至少 $W/2$ 的可选质量，故 $Y_I\ge(W/2)^m$。$W>2$ 时矛盾。因此可以进入一段长度至多 $3L^{1-\sigma}$ 的子段，保留原质量的至少 $1/(2m)$。

固定整数 $j_0$ 使 $(1-\sigma)^{j_0}<\gamma/2$。至多 $j_0$ 步后长度小于 $N^\gamma$，因为迭代长度上盖至多 $3^{1/\sigma}N^{(1-\sigma)^{j_0}}$。取 $m=2\lfloor N^\chi\rfloor$，$0<\chi<\eta/(8j_0)$。全程 $W\ge N^{3\eta/4}(2m)^{-j_0}>N^{\eta/2}$。终段质量至多 $N^{\gamma+\eta/4}<N^{\eta/2}$，同样矛盾。如果起始段就短，直接用终段估计。这证明 (6)。

## 读内根距离

由 $nl\lesssim R$，对以上每个 $I$，
$$
          g_R/g_{Dl}\lesssim (Dl/R)^\alpha
                     \lesssim L^{-\alpha\sigma}
                     \le N^{-\gamma\alpha\sigma}.
$$
固定 $0<\xi_0<\gamma\alpha\sigma$。以下两种时间均能按 (4) 处理，记 $\delta_x=1-x\lambda_{k+1}(v)$。

* 若 $\delta_x\ge N^{-\xi_0}p g_R$，取 $y=0$。分离给 $b_0\lesssim p g_R^2$，故 $e\lesssim g_R N^{\xi_0}$。
* 若 $\delta_x\ge N^{-\xi_0}(1-y_*)$，取 $y=\min(x,y_*)$。[清洁点 (1)](point.md)给 $b_y\lesssim g_R^2 J(yv)/y\lesssim g_R$，最后一步在 $y<1/2$ 和 $y\ge1/2$ 的处理见[第二根 (5)](second.md)。于是 $e\lesssim g_R N^{\xi_0}$。

在两类时间的并上用 (6)，由 (2) 可知在其余时间仍须有至少 $(1-o(1))N^\eta$ 的一次命中总量。于是存在 $x$ 使
$$
     1-\lambda_{k+1}(v)\le \delta_x
                     < N^{-\xi_0}\min\{p g_R,\ 1-y_*\}.
$$
取 $0<\kappa<\chi$，$0<\xi<\xi_0$ 即得 (1)。证明中还保留了这些真实命中主要出现的剂量层。

对实际磁切线上的非负非零有界紧支体窗，按[正谱的量词与传递](surplus.md#实际切线上的量词)，给几何及幂上限留该处的余量，先固定 $N$ 后取原格实现。$\lambda_j(v)$ 按整函数收敛与根数传递，$p g_R$ 与 $J(yv)g_R$ 均为无量纲读数，$y_*$ 由严格单调性确定。故适当减小指数后 (1) 在此口径仍成立。没有交换 $N$ 与格宽的极限，也没有假定实际切线上已有双流根概率空间。

本页给异常的必要条件。多枚内根仍可能来自非常细的不同局部窗。尚无与 (1) 矛盾的无条件计数上盖。

[column]: ../../20261211-ising-c4-09/projection/column.md
[moment]: ../../20261211-ising-c4-09/row/moment.md
[hit]: ../../20261211-ising-c4-09/projection/hit.md
[count]: ../../20261211-c4-01-dilation-order/rank/count.md
