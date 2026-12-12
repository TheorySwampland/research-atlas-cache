# 振子期望的两个标量检验

ising-10（t17r）内部稿。沿用[单热波](heat.md)和[两份余项的局部上盖](estimate.md)及 02 的[回归与正扩展 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)候选输入。与[共线判据](collinear.md)比较，这里只用单磁压缩的对角值和参数导数。

## 一枚热时

在任意单枚实际切线上，记 $h(a)=\int e^{-a m^2}d\rho_X(m)$，$F_a=J[e^{-a m^2}]$，$K=\Lambda^2$，$H=M^2$。定义
$$
 \begin{aligned}
   u(a)&=-a h'(a)/h(a),\qquad T_a=aH+K/(4a),\\
   \ell(a)&=\frac{a\|M F_a\|^2+(4a)^{-1}\|\Lambda F_a\|^2}{h(2a)}
               =\frac{u(2a)}2+\frac{\|\Lambda F_a\|^2}{4a h(2a)},\\
   P_0(a)&=u(a)-\ell(a),\qquad
   P_1(a)=\partial_a[a\ell(a)]-u(2a).
 \end{aligned}
$$
$T_a$ 只须读二次型。$u,\ell,P_0,P_1$ 一致有界，因为质量、长度换元把 $a$ 固定到 $1/2$，此时按[热波图上盖 (3)](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)有统一的导数上盖，分母也有正下界。$P_0,P_1$ 在下述判据中只取 $a=1/2$。

若对全部实际切线有同一方向 $\epsilon\in\{1,-1\}$，使
$$
  \boxed{\quad
       \epsilon(P_0+P_1)\ge0,\qquad
            P_0+P_1=0\quad\Longrightarrow\quad P_0=0 ,
       \quad}                                                       \tag{1}
$$
则得完整 C。尤其两数总是同向非负，或总是同向非正，均足够。可以只在 C 失败所给的 02 测度几乎处处要求 (1)。尚未取得该方向。

## 端点和局部导数

设置一个标量函数，保持 $a$ 固定，令 $b>0$，
$$
       E(a,b)=\frac{\langle (T_a-\ell(a))F_a,F_b\rangle}{h(a+b)} .
$$
长度项用实型配对。则
$$
  \boxed{\qquad
        E(a,a)=0,\qquad E(a,0+)=P_0(a),\qquad
                 2a\,\partial_b E(a,a)=P_1(a).
        \qquad}                                                     \tag{2}
$$
确实 $b\downarrow0$ 时 $\|\Lambda F_b\|\to0$ 由热波图上盖，质量项直接用 Laplace 式。对称性给
$$
       a E(a,b)-b E(b,a)
            =(a-b)u(a+b)-a\ell(a)+b\ell(b).
$$
在 $b=a$ 取 $b$ 导数，左边由对角值恒零给 $2a\partial_b E(a,a)$，即得 (2)。所以也可要求在每条实际切线上，$b\mapsto E(1/2,b)$ 在对角处有驻点，并且短时端值有共同的单侧符号。没有要求 $T_a$ 保持整个单磁空间。

## 轨道导数与消去

取 $a=1/2$，定义
$$
          B(X)=\ell(a)-\log[h(a)/h(2a)] .
$$
按[热时换元](heat.md#热窗定标)，$X\mapsto\sigma_s X$ 等于在这份读数中取 $a\mapsto e^{2s}a$。故
$$
               \boxed{\qquad \tfrac12\dot B=P_0+P_1 .\qquad}       \tag{3}
$$
$B$ 有界且 Borel，另在全部固定点连续。因为
$$
              \ell(1/2)=u(1)-D(X)/(2h(1)),
$$
$D$ 由[同高度标记 (2)](bridge.md#极限和必要反测)可测，且由[局部上盖 (1)](estimate.md)与[两份余项 (1a)](comparison.md#比较及斜率费用)，$|D|^2\le C E_v$。$E_v$ 在固定点连续且为零，因单位距迹二点连续有界及卷积尾可和。轨道导数可用有限差商取极限，故也可测。

若 C 失败，按 02 选择非零回归测度 $m$。$\epsilon\dot B$ 非负，用[正扩展 (7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)得其绝对可积且平均为零。由 (1) 几乎处处有 $P_0=P_1=0$。按不变性及同一条轨道上的解析性，对几乎每个 $X$ 此等式对全部正 $a$ 成立。写 $U(x)=u(e^x)$，于是
$$
            U'(x)=U(x+\log 2)-U(x).
$$
$U'$ 一致有界，用 $\log 2<1$ 得 $\|U'\|_\infty\le(\log2)\|U'\|_\infty$，故 $U$ 恒定。$h$ 因而是纯幂，$\ell(a)=u(a)=u(2a)$ 又给 $D(X)=0$。这时 $\dot\delta=0$，与[单热波 (1)](heat.md#记号和结论)在非固定集的逐点严格性矛盾。

特别地，若 C 失败，两种 $\epsilon$ 各自都须在正测度的一组切线上违反 (1)。这两组可以相交。反向若 C 成立，固定点处 $P_0=P_1=0$，可由[固定点检验](collinear.md#固定点检验)对时间参数微分，或由零迹与局部上盖直接得到。

## 为何需控制和为零的情形

直接复用 t16w 的[双径向变量 (1)、(4)](../../20261211-conformal-locality/marginal/spectator.md)，亦可取[共同零点边界](../../20261211-conformal-locality/marginal/boundary.md)。这里只检验 (1) 第二项能否删除。该例没有局域磁场和真面条件响应的实现。把那里的两个常数改记为 $\alpha,\beta>0$、$\delta=\alpha+\beta<1/4$。这两个字母仅在本节使用，与真实滑动幂无关。$K=r^2$，磁波 $F_a$ 在两个径向变量 $r,s$ 上正比于 $a^{-\delta}\exp[-(r^2+s^2)/(4a)]$。于是
$$
 \begin{aligned}
       u(a)&=\delta,\qquad \ell(a)=(\delta+\alpha)/2,\qquad
       E(a,b)=\frac{\beta}{2}\frac{a-b}{a+b},\\
       P_0&=\beta/2,\qquad P_1=-\beta/2,\\
       \mathrm{gap}(e^{-(L-1)tK}g_t,g_{Lt})
            &=1-\left(\frac{4L}{(1+L)^2}\right)^\beta>0 .
 \end{aligned}                                                       \tag{4}
$$
第一行用 $\langle K F_a,F_b\rangle/h(a+b)=4ab\alpha/(a+b)$。末行两波在 $r$ 上成比例，在 $s$ 上比较 $e^{-ts^2}$ 与 $e^{-Lts^2}$ 的归一内积。因此单用 $P_0+P_1$ 的弱符号不足。即使 $b/(a+b)$ 上的 $E(a,b)$ 同时凸且凹，等号分支也需另用物理输入。这里只考察已有抽象例中的整组恒等式，未引入额外参数检验。

## 同一夹角测量的有限差版本

这里的用途是同时去掉端点极限与热时导数，使检验只用三枚对角角度读数以及普通磁二点，不按倍率逐项扩表。令
$$
          Q_r(a)=\frac{r\ell(ra)-\ell(a)}{r-1}-u((1+r)a)
                =\frac{E(a,ra)-rE(ra,a)}{r-1},\qquad r>1 .
$$
若在一份固定热时 $a=1/2$ 对全部实际切线有同一个 $\epsilon=\pm1$ 使
$$
                \boxed{\qquad \epsilon Q_2(a)\ge0,\qquad
                                      \epsilon Q_4(a)\le0 ,\qquad} \tag{5}
$$
则得完整 C。所需 $\ell(a),\ell(2a),\ell(4a)$ 分别由[同高度表示 (2)、(5)](bridge.md#极限和必要反测)改变动量读取单热波长度项。这里只要求总共两次有限差各自有方向，未知真实符号。

按伸缩，(5) 对所有 $a>0$ 同时成立。代入
$$
     Q_4(a)-\frac{2Q_2(2a)+Q_2(a)}3
                         =\frac{2u(6a)+u(3a)}3-u(5a)            \tag{6}
$$
可见左侧固定方向，右侧是轨道上的两份有限差之和。若 C 失败，在 02 的平衡测度上按[正扩展 (7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)其积分为零。因此对几乎每个 $X$ 及全部正有理 $a$，(6) 为零且 $Q_2=Q_4=0$，由连续性推至全部正实 $a$。

在这种 $X$ 上，$U(x)=u(e^x)$ 满足
$$
       U(x)=\tfrac23 U(x+\log(6/5))+\tfrac13 U(x+\log(3/5)).
$$
将其迭代 $n$ 次，右端为位置 $x+n\log(3/5)+k\log2$ 关于二项分布 $\mathrm{Bin}(n,2/3)$ 的平均。把 $x$ 平移 $\log2$ 后，两平均的差至多为 $2\|U\|_\infty$ 乘最大单点概率，因二项概率单峰。该上盖趋零，得周期 $\log2$。原式继而给周期 $\log(3/5)$，两者比值无理，由唯一因子分解即知。因此 $U$ 恒定。$Q_2=0$ 给 $2(\ell(2a)-u)=\ell(a)-u$，向小端迭代用有界性得到 $\ell(a)=u$。又回到 $D(X)=0$ 和纯幂，按 (3) 后的论证矛盾。

(6) 中两个测试的倍率特意取同一步与两步，右边恰好消掉全部长度项，且对普通磁热斜率是保留算术平均位置的差分。在[上节反测](#为何需控制和为零的情形)中两数恒为同一个严格负数。只取得单一侧的一个测试不能用上述消去。
