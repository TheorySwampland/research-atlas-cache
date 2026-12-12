# 加权单站热浴与整面物理时间的放大

采用[精确边权](metric.md)、[有号预测标定 (1)](calibration.md)和所列原格候选输入。另用 t13s [格面预测强收敛 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)及真实平面的平移半群。全篇只用一份固定在原格的权。这里的单站热浴有随其余整张图样变化的速率。

## 一个原格半群

令 $L_U$ 为[标定稿](calibration.md)中闭型 $\mathcal E_U$ 的非负自伴算子，$B=I-T^2$。$T$ 是原格竖向一步平移的条件期望，$0\le T\le I$。柱函数上的型写成
$$
       \mathcal E_U(f)=\sum_j
           E_\pi\!\left[c_j\,\operatorname{Var}(f\mid\eta_{\ne j})\right],
 \qquad
  c_j=\frac{E_\pi[U_j\mid\eta_{\ne j}]}
                  {\operatorname{Var}_\pi(\eta_j\mid\eta_{\ne j})}.
$$
速率 $c_j$ 随位置平移协变、几乎必然严格正，且在原面律下有全部固定有限阶的正负矩，由 (3) 及有限能。柱函数作截断后型值不增，常数能量为零，故热半群保持非负、常数和上确界压缩。此处只用闭型的实现。没有假定存在从每一张异常初态出发的逐站时钟构造。

**结论。** 固定 $0<t_0<t_1<\infty$，对某个 $\epsilon>0$，原格有
$$
 \boxed{\quad
   \sup_{t_0\le t\le t_1}
   \ \sup_{\substack{|f|\le1\\ f\text{ 只读半宽 } R\text{ 的面片}}}
     \big\|e^{-tR L_U/2}f-T^{\lfloor tR\rfloor}f\big\|_2
                      \le C_{t_0,t_1} R^{-\epsilon}.
       \quad}                                                      \tag{1}
$$
这里 $R\ge1$，面片位置任取，测试可以用到片上的每一个自旋。时间单位 $1/2$ 对应 $I-T^2$ 用两步作差。没有选择依赖切线的速度。此结果比单个远端读数上的能量标定多用了[双后验 (6)](metric.md)对**全部**柱函数的单侧型序。

## 半群比较

记 $\mathcal Q=\mathcal E_U-\mathcal D\ge0$，其中 $\mathcal D$ 是 $B$ 的型。若 $g=T^h f$，$f$ 如 (1)，$1\le h\le R$，则
$$
 \sup_{s\ge0}\mathcal Q(e^{-sB}g)
               \le C(1+R/h)^4 h^{-1-\delta}.                     \tag{2}
$$
确实 $e^{-sB}g$ 是 $T^{h+2k}f$ 按参数 $s$ 的 Poisson 权平均，每一项都是相同的面片移至更高层的预测。按[标定 (1)](calibration.md)使用，权平均时用非负二次型的凸性。级数在闭型空间收敛，因为 $\mathcal D\le\|\cdot\|^2$ 且每项的 $\mathcal Q$ 有相同上盖。

令 $u_s=e^{-sL_U}g$，$v_s=e^{-sB}g$，$z_s=u_s-v_s$。$s>0$ 时 $u_s$ 在算子域，$v_s$ 在型域，故
$$
   \frac12\partial_s\|z_s\|_2^2
       =-\mathcal E_U(z_s)-\mathcal Q(z_s,v_s)
       \le-\mathcal E_U(z_s)+\sqrt{\mathcal E_U(z_s)\mathcal Q(v_s)}
       \le \frac14 \mathcal Q(v_s).
$$
送下端到零后对 $s=tR/2$ 得
$$
       \|z_{tR/2}\|_2^2
          \le C_{t_1} R(1+R/h)^4 h^{-1-\delta}.                  \tag{3}
$$

再去掉 $T^h$。谱上 $(1-x^h)^2\le h(1-x^2)$ 对 $0\le x\le1$ 成立，故
$$
 \|(I-T^h)e^{-sL_U}\|_{2\to2}^2
     \le h\sup_{\|v\|_2=1}\mathcal D(e^{-sL_U}v)
     \le h\sup_{\|v\|_2=1}\mathcal E_U(e^{-sL_U}v)
     \le C h/s .
$$
转置便是去掉初端 $T^h$ 的费用。$L_U$ 换为 $B$ 也成立。取 $h=\max(1,\lfloor R^{1-\lambda}\rfloor)$，$0<\lambda<\delta/(5+\delta)$，则 (3) 和 $h/R$ 都是负幂。

最后，$tR\ge2$ 时
$$
 \sup_{0\le x\le1}
    | e^{-tR(1-x^2)/2}-x^{\lfloor tR\rfloor}|\le C/(tR).
$$
在 $x\ge1/2$，$-\log x=(1-x^2)/2+O((1-x)^2)$，乘指数衰减控制取整和展开余项即可。其余区间直接指数小。用 $T$ 的谱即得 (1)。

## 每一枚切线

令 $R\to\infty$ 沿某条实际磁切线 $X$，固定使可数面片迹依概率收敛的耦合。设 $\pi_X$ 为极限迹律，$P_t=e^{-t A}$ 为该切线按整面条件化的正时间半群。说格面变量 $f_R$ 强收敛于 $f\in L^2(\pi_X)$，指在上述耦合中二次收敛。弱收敛指范数有界，对每条强收敛测试的内积收敛至相应内积。此处也可以只对有限个有界连续面柱函数定义强逼近后作二次闭包。

对任意 $t>0$ 和 $f_R\to f$ 强收敛，有
$$
 \boxed{\qquad
                   e^{-tR L_U/2}f_R\longrightarrow P_t f
                                \quad\text{强收敛}.
       \qquad}                                                     \tag{4}
$$
在有界连续局部面柱函数上用 (1)，若支撑半宽为 $C R$，可相应调整时间常数。$T^{\lfloor tR\rfloor}$ 的像由[格面强收敛 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)趋于 $P_t f$，高度 $t$ 的面窗与零层片迹的联合收敛见[面迹稿](../../20261211-tangent-uniqueness/fk/trace.md)。一般强收敛变量用这批柱函数逼近及二次压缩。于是两半群也给同一组正时间分离的多点极限，在有界局部面柱函数上逐个时间间隙使用 (4) 和有界乘法即可。积分 (4) 还给正参数预解式的强收敛。

有相应的 Mosco 收敛，
$$
            (R/2)\mathcal E_U
                    \ \longrightarrow\ \|A^{1/2}\cdot\|_2^2 .
                                                                    \tag{5}
$$
给出证明，避免另假设格点与极限空间相同。对弱收敛 $u_R\to u$，任一 $t>0$，令 $S_R=e^{-tRL_U/2}$。有
$$
 \liminf_R (R/2)\mathcal E_U(u_R)
 \ge \liminf_R\frac{\langle u_R,(1-S_R)u_R\rangle}t
 \ge \frac{\langle u,(1-P_t)u\rangle}t .
$$
第二步以强收敛测试 $v_R\to v$ 代入
$2\operatorname{Re}\langle u_R,(1-S_R)v_R\rangle-\langle v_R,(1-S_R)v_R\rangle$
后应用 (4)，再取上确界。任何 $v$ 有一份强逼近，先对局部柱取再对角选取。令 $t\downarrow0$ 得下界。恢复列则取任一强逼近 $v_R\to u$，先固定 $t$ 用 $S_R v_R$。其型值趋于 $\|A^{1/2}P_tu\|_2^2$，由 (4) 的有界谱函数推广到 $x e^{-2tx}$，具体以 $e^{-tx}$ 的多项式作一致逼近即可。最后送 $t\downarrow0$ 并作对角选择，得上界。

## 范围

(1) 的 $U$ 由固定原格给出，既未调节耦合，也未假定某种纯幂归一化。左端的单站速度读取整面其它资料，不能换成统一速率一。即使 (4)–(5) 全部成立，两套算子也仍在按 $R$ 增长的时间和区域上读取同一个原格，尚未排除这些读数有多个放大极限。
