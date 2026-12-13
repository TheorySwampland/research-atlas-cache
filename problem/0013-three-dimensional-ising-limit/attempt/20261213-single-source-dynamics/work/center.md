# 从三分之一负权到质心处的一次幂

这条推导可脱离零双迹条件。重点是把混合交换子的一条腿再乘一次相同的位置读数。这样在右边插值时可以用到左边正在估计的局部质量。

## 结论

用[转动稿](trace.md)的记号。$P$ 为内部位置的居中概率，$G_h=P(h)$ 表示共同谱上的乘子，$Q=P(x^2)=\Lambda^2$，$\mathbb E_v$ 不除以向量范数平方。固定 $j\ge4$，取
$$
 v=J_\ell[(1+M^2)^{-j}]\quad\text{或}\quad
 v=J_\ell[M^2(1+M^2)^{-j-1}].
$$
可取上述向量的任意固定有限线性组合。令
$$
         f(x)=1-e^{-x^2},\qquad F=G_f\asymp P(\min(1,x^2)).
$$
则逐枚实际磁切线、一致于切线，有常数 $c_v\ge0$，使对某个 $\nu>0$ 和每个固定 Schwartz 窗 $\phi$ 有
$$
  \boxed{\quad
    \mathbb E_v F^2 P(\phi(Lx))
       =\frac{c_v}{L}\int_{\mathbb R}\phi
                         +O_\phi(L^{-1-\nu}),\qquad L\ge1 .
      \quad}                                                       \tag{1}
$$
特别 $\mathbb E_v F^2P([-d,d])\le C d$，而且缩放后的测度在质心处有唯一的平坦弱极限，允许该极限为零。每个固定 $\epsilon>0$ 上，$\mathbb E_v\mathbf1_{F\ge\epsilon}P([-d,d])\le C\epsilon^{-2}d$。

我们使用 02 [迹列三分之一负权](../../20261211-ising-c4-02-entropy/pencil/refine.md) (1)–(2) 和[长度与权重](../../20261211-ising-c4-02-entropy/front/graph.md) (4) 的逐切线乘子图、t16w [多项式图](../../20261211-conformal-locality/marginal/algebra.md) (4) 后的换槽递推及[逐切线版](../../20261211-conformal-locality/marginal/fiber.md)，连同所列前件。仅为下文最后的应用再用全偶首项。保留这些结果的候选状态。这里无需[转动稿](trace.md)新增的 (1)–(9)，尤其不用 $G_X\equiv0$。

## 两腿的不同代价

写 $J=MS,\ D=(1+M^2)^{1/2}$，$Jv=0$。选
$$
              1/3<r<2/5,\quad \theta=r/2,\quad s=1-\theta .
$$
由负权稿 (1) 与 $D,J$ 强对易，
$$
 \||J|^s Fv\|\le \|D^{-r}JFv\|^s\|D^{2-r}Fv\|^{1-s}\le C .          \tag{2}
$$
这里 $rs=(2-r)(1-s)$。第二类向量是第一类相邻两阶之差。

令 $g$ 为实 Schwartz 窗，Fourier 支在固定紧段，$g_L(x)=g(Lx)$，$H=G_{g_L}$，$\mathcal D_L=(L^2+M^2)^{1/2}$。负权稿 (2) 给
$$
              \|\mathcal D_L^{-1} JHv\|\le C L^{1/2}.
$$
事实上 $\mathcal D_L=L D_L$，对其 (2) 第一行只用 $D_L^{-1}\le D_L^{-r}$，并丢掉严格幂。对实窗 $a$，内部质量型给
$\|M G_a w\|^2=\Re\langle G_a M^2w,G_aw\rangle+
\langle w,(G_{(a')^2}-G_{a'}^2)w\rangle$
于二阶域上。特别 $\|\mathcal D_L Hv\|\le CL$。乘子 $F,H$ 在 $\mathcal D_L$ 图及其对偶上的范数均为 $O(1)$。为说明这一点，取算子 $U=G_a/C$，$V=(1-U^2)^{1/2}$，$C>2\|a\|_\infty$ 固定且对伸缩的 $a=g_L$ 取同一个常数。二次交换子按乘子函数的平方导数变化，故
$$
       \|M Uw\|^2+\|M Vw\|^2
        \le \|Mw\|^2+C'\|a'\|_\infty^2\|w\|^2 .
$$
这里 $V$ 是 $U$ 的函数，不要求它是某个位置窗的线性读数。该式由 $U^2+V^2=1$ 消去零阶项，对 $V$ 先用多项式一致逼近至一阶导数，再由闭性；也可用[内部型](../../20261211-ising-c4-02-entropy/review/internal.md)的光滑柱函数公式。$a=f,g_L$ 时 $\|a'\|_\infty\le C L$，即得所需界。

写
$$
 B(a,b)=G_{x a'b'-(ab)'}+G_{a'}G_b+G_{b'}G_a.
$$
逐切线平方递推及极化给
$$
       JFHv=FJHv+HJFv-B(f,g_L)v
$$
于 $D$ 图的对偶。$B(f,g_L)=O(L)$，$\|\mathcal D_L^{-1}JFv\|\le C$。因此
$$
 \|\mathcal D_L FHv\|\le C L,\qquad
 \|\mathcal D_L^{-1}JFHv\|\le C L^{1/2},\qquad
 \||J|^{1/2}FHv\|\le C L^{3/4}.                                    \tag{3}
$$
最后一项是前两项的几何平均上盖。这里不要求 $F$ 对所有向量保存 $J$ 图域。递推先对 $v,Fv,Hv$ 都在 $D,D^{-1}J$ 共同域的情形使用，正是上引换槽证明。常数加 Schwartz 窗可由紧支截断及负权稿 (1) 对固定窗半范数的连续性传入，恒等乘子直接保留。

## 用同一个 $F$ 作局部化

对 $[F^2,[J,H]]$ 取期望，利用 $Jv=0$、$JF^2v=2FJFv-B(f,f)v$，得
$$
     \mathbb E_v F B(f,g_L)
       = 2\Re\langle JFv,FHv\rangle-\mathbb E_v B(f,f)H.             \tag{4}
$$
谱带截断后 (2)–(3) 将配对中的 $|J|$ 以 $s,\theta$ 分配，故等于原来的型配对。左边的主项是 $L\,\mathbb E_v F^2 P(g'(Lx))$。这一步多出的 $F$ 使 (3) 可以配合主项自举。

假定 $0\le\beta\le1$ 时
$$
              \mathbb E_v F^2 P([-d,d])\le C d^\beta
                            \quad(0<d\le1).                          \tag{5}
$$
$\beta=0$ 平凡。任意固定快降窗的绝对值都可对应代入 (5)，用二幂分片即可。由概率 Cauchy，
$\|FHv\|\le C L^{-\beta/2}$。插值 (3) 得
$$
        \||J|^\theta FHv\|\le
              C L^{3\theta/2-(1-2\theta)\beta/2}.
$$
再者 $|B(f,f)|\le CF$，因为 $|x|f'(x)^2\le C f(x)$，$ff'$ 受 $Cf$ 控制。左边余项含 $F G_{f'}H$，其期望为 $O(L^{-\beta/2})$。其余项中 $(xf'-f)g_L'-f'g_L$ 的上确界至多 $C/L$，用 $f(0)=f'(0)=0$。由此将 (4) 除以 $L$，得
$$
 \left|\mathbb E_v F^2 P(g'(Lx))\right|
      \le C L^{-a},\qquad
          a=1-\tfrac32\theta+(\tfrac12-\theta)\beta .               \tag{6}
$$
各常数只需固定阶窗半范数，对共同紧频支撑一致。注意 $a\le 1+\beta/2$，且 $a<2$。

## 达到端点并取出系数

记有限正测度 $\lambda(dx)=\mathbb E_v F^2P(dx)$。对任意积分零 Schwartz 窗 $\psi$，(6) 仍给 $|\int\psi(Lx)d\lambda|\le C_\psi L^{-a}$。证明如下。在低频用环带分割，因 $\widehat\psi(0)=0$，频率 $m\le1$ 的二幂片写成 $m^2 g_m'(mx)$，$g_m$ 的固定阶半范数一致，频率在同一紧环。$mL\ge1$ 用 (6)，其余用总质量，分别为 $O(L^{-a}),O(L^{-2})$。频率 $m>1$ 的片有任意负幂系数，亦可和。

选非负 Schwartz 窗 $\phi$ 在 $[-1,1]$ 上至少为一。令 $Y(L)=\int \phi(Lx)d\lambda$，用 $\psi=2\phi(2\,\cdot)-\phi$ 得 $|2Y(2L)-Y(L)|\le C L^{-a}$。故 (5) 的指数可提升到 $\min(a,1)$，恰有 $a=1$ 时先取任意略小指数。由于
$$
       a(1)-1=\tfrac12-\tfrac52\theta>0 ,
$$
从零出发有限步即有 $a>1$，给出 (5) 的真正一次幂。再以 $\beta=1$ 取 $\nu=a(1)-1$，任一 $0<\nu<1/12$ 都可用。$LY(L)$ 在二幂上有极限且误差为 $O(L^{-\nu})$。对 $1\le t\le2$ 用积分零窗 $t\phi(t\,\cdot)-\phi$，极限即传到所有实 $L$。对任意另一窗减去 $\phi$ 的适当倍数也为积分零，故得 (1)，$c_v$ 是前述极限除以 $\int\phi$。

## 这对零双迹分支意味着什么

无须任何零谱条件，(1) 就推出正长度部分在质心没有原子，先对上述 $v$，再对整个迹谱嵌入的闭子空间。确实 $F>0$ 当且仅当 $\Lambda>0$，所以 $\mathbf1_{\Lambda>0}G_{\mathbf1_{\{0\}}}^{1/2}v=0$。置 $z=(1+M^2)^{-1}$，$z^4$ 乘多项式在迹谱的 $L^2$ 中稠密，因为 $z^8 d\rho_\ell$ 有限，推至 $[0,1]$ 后多项式稠密，且有限质量时 $z>0$。利用算子有界性即可。

在[质心环带稿](../../20261211-ising-c4-02-entropy/beam/annulus.md)的反例条件下，这个无原子结论还传给局部代表 $\zeta_X$。该稿 (1) 对紧余弦时间的归一迹波成立，且短长度误差 $O(l^{1/2+\eta})$ 一致。把长度单位换成 $R\to\infty$，固定 $\Lambda\le b$ 在新单位中为 $\Lambda\le b/R$，按该稿 (3) 前的范数换算，换回后的误差至多 $C\sqrt R(b/R)^{1/2+\eta}$，趋零。迹向量在换单位后仍在迹子空间，质心原子投影也不变。由此局部代表在每个有限正长度段上有相同结论。若单条切线没有全轨的归一化下界，则不使用这一步。

原环带障碍需要对**不带 $F^2$ 的读数**以及**迹波和局部代表之差**作一次幂估计。这里真正达到一次幂且有余量的是带权迹读数。$F$ 可因长度短而小，也可在长度固定时因极少数远样本承担全部二阶矩而小。例子是 $(1-\epsilon)\delta_0+\epsilon(\delta_{-\epsilon^{-1/2}}+\delta_{\epsilon^{-1/2}})/2$，其 $Q=1$ 而 $F\le\epsilon$。这是对比权重的概率例子，不主张它是实际切线。无原子结论本身无法给出原环带所需的速度。因而没有排除这个分支。
