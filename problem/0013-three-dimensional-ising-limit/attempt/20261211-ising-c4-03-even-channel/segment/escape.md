# 纯角带中的超线性质量逃逸

本端 ising-03，Lacia。采用[平方根法向尾](power.md)、[大质量矩](mass.md)、02 [单切线调和估计](../../20261211-ising-c4-02-entropy/balance/energy.md)、[全轨道角尾](../../20261211-ising-c4-02-entropy/balance/spin.md)、[图移频 (6)](../../20261211-ising-c4-02-entropy/review/chirp.md)及其各自候选前件。记 $M$ 为内部质量，$S$ 为有号自旋。使用[倾斜波](../tilt.md)的方向约定，
$$
 \begin{gathered}
      D_v=(1+M^2/v^2)^{1/2},\qquad K_v=-2MS/(v^2+M^2),\qquad K=K_1 ,\\
      N_v=G(1-e^{ivx})Z,\qquad
      U_v=\mathscr R(v)N_v,\qquad
      E=U'_1-2M^2(1+M^2)^{-1}U_1,\qquad
      L_v(f)=G(f(x)e^{ivx})Z .
 \end{gathered}
$$
$G(g)=\mu(g)$ 在内部位置上取值。此处 $K$ 是有号角量，与[法向稿](normal.md)中的 $K_*=\sqrt{2ab}$ 不同。以 $\mathcal V$ 表 $D_1$ 图范数。

## 结论

给定 $f\in C_c^\infty(\mathbb R^\times)$。存在 $\eta>0$，使对任意 $R\ge2$，
$$
       \boxed{\quad
          \sup_{v\ge2}
         \|\mathbf1_{M>R v^2} D_v L_v(f)\|\le C_f R^{-\eta}.
        \quad}                                                       \tag{1}
$$
在每一枚指定切线上成立，常数可共同选取。在 02 全轨道的平衡测度上也成立，允许总质量无穷，常数可依赖该测度，指数可以减小。下面 (2)–(3) 在平衡测度上陈述。

给定 $0<c<C<\infty$，写
$$
       P_{v,R}=\mathbf1_{\{cv\le |K|\le Cv,\ M>Rv\}} .
$$
再减小 $\eta>0$，有
$$
 \boxed{\begin{aligned}
       \sqrt v\,\|P_{v,R}U_1\|_{\mathcal V}&\le C_{c,C} R^{-\eta},\\
       \sqrt v\,\|P_{v,R} E\|_{\mathcal V}&\le C_{c,C} R^{-\eta}
                                      \log(2+vR)
                 \qquad (v,R\ge2).
 \end{aligned}}                                                     \tag{2}
$$
特别存在固定有限 $A>0$，令
$\mathcal O=\{|K|\ge2,\ M>|K|\log^A(2+|K|)\}$，则
$$
      \boxed{\quad
               \||K|^{1/2}\mathbf1_{\mathcal O}U_1\|_{\mathcal V}
                 +\||K|^{1/2}\mathbf1_{\mathcal O}E\|_{\mathcal V}
                        <\infty .
             \quad}                                                 \tag{3}
$$
可同时将 $U_1,E$ 换为 $N_1,W=\mathscr R(1)E$。所以当 $B>0$ 时，[有号角带下盖 (1)](../band.md)在 $M\le |K|\log^A(2+|K|)$ 内仍然成立。若 [02 联合尾 (2)](../../20261211-ising-c4-02-entropy/review/joint.md)中的原子权重律有 $\beta(\{0\})>0$，其图能量必须在从定质量窗逃走的同时服从 (2) 第一式。即按 $|K|\asymp v$ 归一的图质量，$M/v$ 仍有一致紧性。尚没有证明 $M$ 本身紧。

## 带频率的局部测试

固定一枚切线 $X$，在 $X_s$，$0\le s\le1$ 的中心窗上积分 $ds$。写 $c_s=e^s$，所用完整位置剖面为
$$
                 g_s(y)=f(c_s y)e^{ivc_s y}.
$$
原剖面的[法向范数](normal.md#结论)在 $p=v$ 时有共同上盖。对紧包含于楔的有界 Hermitian 光滑测试 $A$，支撑在
$d^{-1}\le-u,v_{\rm long}\le d,\ |Y|\le d$，
这里 $v_{\rm long}$ 是纵坐标，$d\ge2$。令 $z$ 为其真空波经固定宽度的推进 Gaussian 平滑再投到 $1\le b\le2$。由[平方根稿 (1)](power.md)得
$$
    \|\mathbf1_{M>R v^2}D_v G(g_s(Y+\,\cdot\,))z\|
          \le C_f d^{C_0}R^{-1/2}
                            \left(\|A\|+\|(1+a+b)^2 A\Omega\|\right).
                                                                    \tag{4}
$$
此处 $D_v\le C K_*/v$ 于所取高带，$M\le K_*$。在该稿 (2) 令楔余量为 $1/(8d)$，体积项的常数只多付 $O(d^{1/4})$，粗窗 $O(d^{3/2})$，大壳的直接上盖多付 $O(d^{3/4})$。由 (3)–(5) 后的内端替换只需 $\|ba A\Omega\|$。低动量段不需要估计，因 (6) 对所有 $L>0$ 成立。中心变剖面按[统一单位](germ.md#统一单位)处理，真空范数先用各纤维的质量增长 $\rho_j([0,r])\le Cr$。对复测试按有限个实测试求和。

还用到对任意带内向量 $w$ 的直接图乘子界
$$
          \|D_v G(g_s(Y+\,\cdot\,))w\|\le C_f\|D_v w\| .             \tag{5}
$$
因 $M$ 不微分 $Y$，可逐 $Y$ 用内部型的互补平方根界。只需剖面的振幅及一次导数除以 $v$ 一致有界，对内部剖面也一样。于是若输入是紧支实应力真空波 $T(F)\Omega$ 的同一推进平滑及带投影，按 [07 极截断逼近](../../20261211-ising-c4-07-radial-comparison/wave/insertion.md#从有界算子到紧支应力)和[大质量矩稿的有限窗解释](mass.md#所需的楔内估计)，有固定 $m_1,m_2,m_3$ 使
$$
   \|\mathbf1_{M>Rv^2}D_v G(g_s(Y+\,\cdot\,))z\|
               \le C_f d^{m_2}(n^{-1}+n^{m_3}R^{-1/2})
                                    \sum_i p_i(F),\qquad n\ge d^{m_1}.
                                                                    \tag{6}
$$
这里 $p_i$ 是有限组固定阶 Schwartz 半范数。具体先归一这些半范数，再在小菱形作分片、作极截断和 $1/n$ 尺度群平滑，保留固定有限阶消矩。输入误差在固定二阶平移图中为 $O(d^m n^{-1})$，由 (5) 足够。各有界代表的算子范数与固定阶平移图范数为 $O(d^m n^{m'})$，代 (4) 即得其余项。Gaussian 平滑仅付固定指数矩，局部化的片数、群导数费用和楔余量的倒数都为 $d$ 的固定多项式。这里不对 $g_s$ 的高次导数作逼近，故没有产生额外横频损失。

## 接触波的一致逼近

取 $0<\epsilon<1/2$。使用[大质量矩稿 (6)](mass.md#单应力列)的紧局域应力真空波及其推进平滑 $x_\epsilon$，不在输入中引入频率 $v$。支撑参数 $d$ 和 (6) 所需固定阶半范数均为 $O(\epsilon^{-C'})$。在 $1\le b\le2$、$|Y|\le\epsilon^2$ 上，令 $c(b)$ 为该稿取定的非零标量。则每一纤维一致有
$$
  \left\|D_v\left(
    e^{-ivc_sY}G(g_s(Y+\,\cdot\,))x_\epsilon(b,Y)
              -c(b)G(g_s)Z_{X_s}\right)\right\|\le C_f\epsilon^{1/4}.
                                                                    \tag{7}
$$
逐项核对频率。原稿去掉低频项、分式误差、$k^2$ 自变量误差在内部一阶图中已经有 $O(\epsilon^{1/4})$ 的上盖，乘剖面时用 (5)。剥掉外部相位后，剖面的变化是
$$
            \big(f(c_s(Y+x))-f(c_s x)\big)e^{iv c_s x}.
$$
其振幅及一阶导数除以 $v$ 都为 $O_f(|Y|)$，故图乘子误差在 $D_v$ 图中只需 $C_f |Y|\epsilon^{-3/4}$ 乘推进参数的固定指数。同样 $\chi(\epsilon Y)$ 的变化量为 $O(\epsilon^3)$。最后对[原稿 (4)](mass.md#正长度逼近的速率)，本处的 $g_s$ 满足
$$
        |g_s(x)|\le C_f\min(1,x^2),\qquad
          |g_s'(x)|\le C_f v\min(1,|x|).
$$
故在 $\Lambda\le C l$ 的零积分余弦差 $V$ 上，$0<l\le1$，
$$
   |G(g_s)|\le C_f\Lambda^2,\qquad \Gamma_{g_s}\le C_f v^2\Lambda^2,
       \qquad \|D_v G(g_s)V\|\le C_f l^{1/2}.
$$
末式由 $\|V\|\le C l^{-1/2}$、$\|M^2V\|\le C l^{-5/2}$ 代入质量型，前两项分别给 $O(l^{3/2})$ 的底范数和 $O(v^2l)$ 的质量范数平方。对 $l\ge1$ 用直接图上盖和离零剖面的调和估计。余弦分片和 Gaussian 平均按原稿求和即证 (7)。

在上述 $b,Y$ 盒内对 (7) 作光滑概率平均，先除 $c(b)$。误差仍为 $O_f(\epsilon^{1/4})$。所平均的第一项带外相位，但该相位与内部质量对易。概率平均的 $L^2$ 代价至多 $C\epsilon^{-1}$。故 (6) 给
$$
   \|\mathbf1_{M>Rv^2}D_v G(g_s) Z_{X_s}\|_{[0,1]}
       \le C_f\left(\epsilon^{1/4}+
                   \epsilon^{-m_4}(n^{-1}+n^{m_3}R^{-1/2})\right).
$$
先取 $n$ 为 $\epsilon^{-m_5}$ 向上取整，$m_5$ 足够大使 $n\ge d^{m_1}$ 且 $m_5>m_4+1$。再令 $\epsilon=R^{-\tau}$，$\tau>0$ 充分小。用固定常数吸收有界 $R$ 段，得到 $O_f(R^{-\eta})$。

由 [02 单位换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)、[质量列 (5)](../../20261211-ising-c4-02-entropy/balance/fiber.md)及[正长度定义 (1)](../../20261211-ising-c4-02-entropy/balance/zero.md)，搬回 $X$ 后质量为 $c_s M_X$，$G(g_s)$ 变成 $G_X(f e^{iv\cdot})$，$Z_{X_s}$ 变为 $\sqrt{c_s}\, Z_X$。最后一式也可先在正长度截断上对剪切列和余弦窗作换元，再由剖面消去零端。因为 $1\le c_s\le e$，中心窗所得左侧不小于 $X$ 自身相同门槛的范数。这就证明逐切线的 (1)。

## 无穷测度与纯角带

单切线上由内部 Jensen 及[调和估计](../../20261211-ising-c4-02-entropy/balance/energy.md)得
$$
           \|D_v L_{v,X}(f)\|
              \le C_f\sum_{\lambda\in2^\mathbb Z}
                 \min(1,\lambda)\|\mathbf1_{\Lambda>\lambda}Z_X\| .
$$
这里对剖面及其导数除以 $v$ 使用同一离零紧窗指示的上盖。右侧由 [02 包络 (3)](../../20261211-ising-c4-02-entropy/balance/spin.md#具有可积包络的增量)一次可积。对 (1) 的平方中一份用此包络、另一份用共同幂界，给全轨道的 (1)，可将指数减半。

在全轨道上，[02 图移频 (6)](../../20261211-ising-c4-02-entropy/review/chirp.md#图移频)给
$$
          \|D_v(L_v(f)+\mathscr R(v) f(K_v)U_v)\|
                                                    \lesssim_f v^{-1/2}.
$$
取 $f$ 在 $c\le|x|\le C$ 上为一。因 $\mathscr R(v)$ 保质量，且 $U_v$ 在质量表示为 $U_1(m/v)$，有
$$
           \sqrt v\|P_{v,R}U_1\|_{\mathcal V}
                      \le C_{c,C}(R^{-\eta}+v^{-1/2}) .
$$
当 $v\ge R^\delta$ 时右侧为所需幂界。当 $v<R^\delta$ 时用[大质量矩 (1)](mass.md#结论)的某个 $\eta_0>0$，上盖改为 $C\sqrt v(Rv)^{-\eta_0}$。取 $0<\delta<\eta_0$ 再适当减小 $\eta$ 即得 (2) 第一式。

对第二式，固定 $v,R$ 及投影，在参数 $q$ 的固定实邻域 $1/2\le q\le3/2$ 上有
$$
             \|P_{v,R}U_q\|_{\mathcal V}
                    \le C_{c,C}v^{-1/2} R^{-\eta}.
$$
这是质量表示的同一换元，$K(qm)/K(m)=q(1+m^2)/(1+q^2m^2)$ 在非零自旋时有共同双侧界，只需略扩原角带与质量带。有界 $R$ 区间也可直接用 [02 联合尾 (2)](../../20261211-ising-c4-02-entropy/review/joint.md#纯角尾)的上盖。在同一实段的固定小复邻域上，[图全纯界](../strip.md)给出无投影的固定常数上盖。由 [02 固定角窗导数 (5)](../../20261211-ising-c4-02-entropy/review/chirp.md#固定角窗里的导数)的两常数法，投影后在以一为心、半径 $c'/\log(2+vR)$ 的复盘上仍有实轴上盖的固定倍。Cauchy 求导得 (2) 第二式。这里 $2M^2/(1+M^2)$ 为有界乘子。

最后取 $v=2^j$，$c=1$、$C=2$，$R$ 取 $j^A$ 的充分小固定倍，$2A\eta>3$。由 (2) 可求和，故有 (3)。这也说明在任一固定有号角段上，(3) 所去掉的部分在乘 $v$ 后的图平方趋零。

**限制**　(2) 不排除 $M\asymp |K|$ 或更慢的无界逃逸。没有证明 $\beta(\{0\})=0$，亦未排除处于固定质量的正权重原子。
