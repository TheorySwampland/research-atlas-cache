# 单点法向通量同轴动量的有限差分

仍取同一枚实际切线 $X$。沿用[单点能量稿](gram.md)、[动量稿](momentum.md)的正高度能量上盖，以及 c4-05 [法向通量 (4)][charge]、[镜奇消去 (1)][odd] 和[二次矩 (3)][sum]。以下不需轨道平均或伸缩协变。$\mathcal H_0$ 取单点能量空间的复化，内积第一槽线性。以 $\mathcal N_t(f)=\int f(x)[T_{33}(x,t)]_0\,d^2x$ 记正高度法向通量，至多二次增长的权按二幂环截断。

## 结论

令 $e$ 为固定水平单位方向，$a=e\cdot x$，$p\ne0$ 为实数。定义
$$
    U_t(p)=p^{-2}\mathcal N_t(e^{ipa}),\qquad
    D_t(p)=U_t(p)+\mathcal N_t(a^2/2).
$$
$\mathcal N_t(a^2/2)$ 与[单点能量稿](gram.md)的 $Q_0(t)$ 不同，这里只取一个轴向的二次权。存在 $\mathcal H_0$ 值函数 $D$，在非零实轴上有
$$
  \boxed{\begin{aligned}
    &D_t\longrightarrow D\quad\text{于 }C^1_{\rm loc}\quad (t\downarrow0),\\
    &\|D_t(p)\|\le C |p|^{1/2},\qquad
                      \|D_t'(p)\|\le C |p|^{-1/2}.
  \end{aligned}}                                                    \tag{1}
$$
$D(0)$ 置零。对每个 $t>0$ 和固定 $p\ne0$，记 $A_p(q)=\langle D(q),U_t(p)\rangle$，则
$$
  \boxed{\qquad
     q^2 A_p(q)-(p-q)^2 A_p(p-q)
                =p(2q-p) A_p(p) \qquad(q\in\mathbb R).\qquad}         \tag{2}
$$
特别有
$$
 \boxed{\begin{aligned}
      \langle D'(p), U_t(p)\rangle&=0,\\
      p^2\langle D'(p),D_t'(p)\rangle&=2\langle D(p),U_t(p)\rangle,\\
         p^2\|D'(p)\|^2&=\|D(p)\|^2 .
 \end{aligned}}                                                     \tag{3}
$$
式 (2) 对把 $U_t(p)$ 换成 $\int e^{ip e\cdot x}[F_x]_0\,d^2x$ 仍成立，$F_x$ 是任一固定有界正高度紧支读数的水平平移。这里求导是 $p$ 的实导数。**不能**从 (2) 推出 $D'$ 为零，因为 $q^2$ 的二阶导数仍给 $2 A_p(p)$。

## 去掉低次项

记
$$
          R_p(x)=e^{ipa}-1-ipa+\tfrac12 p^2a^2 .
$$
由[单点能量稿的仿射消去](gram.md)，$p^2 D_t(p)=\mathcal N_t(R_p)$。在半径 $r$ 的二幂环上记尺度范数 $\|f\|_r=\sup(|f|+r|\nabla_x f|)$。由[单点上盖 (8)](gram.md)，乘固定形状的环带截断 $\chi_r$ 后
$$
            \|\mathcal N_t(\chi_r f)\|\le C r^{-5/2}\|f\|_r
$$
一致于全部 $t>0$。$t\gtrsim r$ 时也可直接按[该稿 (4)](gram.md)用 $C r^2 t^{-9/2}\|f\|_r$。同时
$$
   \|R_p\|_r+|p|\|\partial_pR_p\|_r
         \le C\min\{(|p|r)^3,(|p|r)^2\}.
$$
第一种幂来自小半径 Taylor 展开，第二种幂在大半径同时支付指数项的一次空间导和一次动量导。每个固定环带的零高度极限是[零高度真空三点 (1)][triple]给出的强极限 $G_0$。由一致范数上盖和 $p$ 在固定紧段的紧性，函数与第一导数都在紧段上一致收敛。两个端点的级数按 $r^{1/2}$ 及 $r^{-1/2}$ 求和，得 (1)。特别 $U_t'(p)=D_t'(p)$。此处没有要求在动量上存在两阶强导数。

## 两个零高度槽的交换

令
$$
         K_p(z)=p^{-2}\int e^{-ip e\cdot x}
                               Q_{T_{33}(x,t)}(0,z)\,d^2x .
$$
$Q_F$ 是[法向通量稿 (4)][charge]的条件三点核。密度在固定能量位置零的值按水平平移选取，即 $Q_{F_x}(y,z)=Q_F(y-x,z-x)$。$T_{33}(x,t)$ 在正高度用同一枚局部壳代表平移。按[镜奇消去 (1)][odd]与[二次矩稿 (3)][sum]的环带计算，
$$
       \int |Q_{T_{33}(x,t)}(0,z)|\,d^2x
          \le C_t\begin{cases}
                 |z|^{-4+\epsilon}, & |z|\le1,\\
                 |z|^{-9/2}, & |z|>1 .
                    \end{cases}                                    \tag{4}
$$
这里只对固定 $t$ 使用。二次矩稿取迹的那一步仅用上确界和几何，不要求概念上把 $T_{33}$ 认作迹，故对任意固定正高度局部读数同样成立。可先对稍大的盒截断，$C_t$ 允许依赖读数及支撑。

由[反对称权 (4)](circulation.md)或[法向通量 (3)–(4)][charge]，对任意离零紧支的光滑 $f$，
$$
             \langle G_0(f), U_t(p)\rangle
                        =-\int f(z)K_p(z)\,d^2z .                   \tag{5}
$$
确实先在能量位置 $y$ 用任意紧支权测试，两槽支撑互隔，第二读数先取 $T_{33}(x,t)$。此式对零高度槽 $f$ 的平移也成立，由可数稠密族和能量上盖可在一个共同的满测 $y$ 集处理。乘 $e^{-ip e\cdot x}$ 后对 $x$ 积分。左侧用 (4) 型单点能量衰减及 Cauchy，右侧用本稿 (4)。把第一位置以及 $f$ 整体平移后，所得两边都只多出一个相位，故 (5) 对固定的零位置成立。

令 $f=R_q$，按 (1) 的求和及 (4) 的可积性，对 (5) 取全部环带便得 $q^2 A_p(q)=-\int R_q(z) K_p(z)\,d^2z$。由核对两槽的交换及平移不变性，
$$
                    K_p(-z)=e^{ip e\cdot z}K_p(z).
$$
因此把 $q$ 式和 $p-q$ 式相减，在关于零点的对称截断上两份指数项严格相消。常数项逐点消失。其余每一项都含 $2q-p$，系数与 $q$ 无关。整个差在去截断时存在，取 $q=p$ 计算其系数，即得 (2)。这里未将单独的一次项在零点作绝对积分。

## 不用二阶强导数

将 (2) 改写为
$$
        A_p(p+h)-A_p(p)=
               \frac{h^2}{(p+h)^2}\big(A_p(-h)-A_p(p)\big).
                                                                    \tag{6}
$$
以 $h$ 除后送零得 (3) 第一式。再对 (6) 的 $h$ 微分一次，按 (1)，$A_p(-h)=O_{p,t}(|h|^{1/2})$，$A_p'(-h)=O_{p,t}(|h|^{-1/2})$。故
$$
        \lim_{h\to0} h^{-1}
         \langle D'(p+h)-D'(p),U_t(p)\rangle
                          =-2 A_p(p)/p^2 .
$$
从 $\langle D'(p+h),U_t(p+h)\rangle=0$ 减去同式在 $p$ 的值，使用 (1) 与 $U_t'=D_t'$ 得 (3) 第二式。

由于 $U_t$ 在 $t\downarrow0$ 时不要求有界，不能直接用 $D_t$ 替换第二式右边的 $D$。固定 $t>0$，由 (3) 第一式，
$$
       \partial_p\langle D(p),U_t(p)\rangle
                         =\langle D(p),D_t'(p)\rangle .
$$
导数一致有界，因为 (1) 的两份幂恰好相消。左边的原函数在 $p\to0$ 时趋零，由 (3) 第二式及 (1) 有 $O(|p|)$。从零积分到 $p$，再由支配收敛送 $t\downarrow0$，得到 $\int_0^p\langle D(v),D'(v)\rangle\,dv$。取实部即为 $\|D(p)\|^2/2$。同一极限在 (3) 第二式左边由 (1) 直接得到，证末式。

## 当前边界

(3) 允许 $|p|^{-1/2}D(p)$ 在对数坐标作非定常运动。它单独没有排除任何一条具有尺度律的切线。还须把不同轴向的交换式和应力迹的标量正交关系放在一起，才能检验该等式对非尺度分支的约束。

[charge]: ../../../20261211-ising-c4-05/energy/trace.md
[odd]: ../../../20261211-ising-c4-05/energy/cancellation.md
[sum]: ../../../20261211-ising-c4-05/energy/sum.md
[triple]: ../../../20261211-ising-c4-05/energy/triple.md
[pair]: ../../../20261211-ising-c4-03-even-channel/plane/pair.md
