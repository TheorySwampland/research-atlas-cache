# 固定宽度窗的剪切首项与正反两列

Lacia，ising-06，v1，2026-12-12 09:34 UTC。取[能量表示](energy.md)（cc8c6d37）的任一实际切线 $X$、同一张增广网、全部记号及候选输入。下文加强[两波大端极限](arrival.md)（82f1a83d）。另参考 08 [正反磁列](../../20261211-ising-c4-08-even-spectrum/residue/energy.md)（256e7d50）。以下推导不使用整锥标准性或伸缩不变平均，也不需要整锥模作用。

## 结论

将 $W_p,C_p,A_p,\Phi_p,Y_p,G_p$ 按原定义延至所有非零实 $p$。$W_p,C_p,A_p$ 是偶函数，而 $\Phi_p=e^{p\Lambda}W_p$ 的指数保留符号。置
$$
      B_p=\left(\frac{G_p-C_p}{p},\ P_0 W_p\right),\qquad
      a(p)=pA_p,\qquad
      d\mu_{pq}(\lambda)=
          e^{(p+q)\lambda}
                 d\langle W_p,\mathbf1_{\Lambda\le\lambda}W_q\rangle .
$$
实结构取自内部楔反酉乘 $-1$，使 $W_p$ 为实，故 $\mu_{pq}$ 为实有号测度。则有常数 $L(p,q)=L(q,p)$，正参数时是[两波首项 (1)](arrival.md#真长度判别)，任一参数负时为零。对 $p,q\ne0$，
$$
 \boxed{\begin{aligned}
   \langle B_p,B_q\rangle
      &=\frac{a(p)+a(q)-2L(p,q)}{p+q} ,\\
   \mu_{pq}|_{(0,\infty)}&=w_{pq}(\lambda)d\lambda,\qquad
   \lim_{R\to\infty}\int_0^1|w_{pq}(R+x)-L(p,q)|dx=0 .
 \end{aligned}}                                                     \tag{1}
$$
首式在 $q=-p$ 取 $a'(p)$。第二式是真正的固定宽度窗收敛，等价地可把积分区间换成任意固定的有界区间。特别在 $p,q>0$，
$$
 \boxed{\quad
    \lim_{R\to\infty} e^{(p+q)R}
         \langle W_p,\mathbf1_{\Lambda>R} W_q\rangle
                     =\frac{L(p,q)}{p+q}.
       \quad}                                                       \tag{2}
$$
所以在[能量等号 (2)](energy.md#结论)中可用任一固定 $p>0$ 的
$$
          \limsup_{R\to\infty}2e^{2pR}
                         \|\mathbf1_{\Lambda>R} W_p\|^2\ \ge\ A_p .
                                                                    \tag{3}
$$
若 $Z_X$ 非零，则 (3) 对每一枚 $p$ 严格反向。尚未从实际模型得到 (3)。

## 反向波与大端局部能量

对 $p<0$，$\eta_R Y_p$ 的普通极限 $Y_p$ 属于 $\mathcal V$，而 $G_p=\mathsf M Y_p$。直接应用[零点消失的乘子式 (5)](energy.md#源在零端)，因乘子 $e^{p\lambda}-1$ 及其导数有界，大端有 $W_p$ 的指数尾。两种符号都有
$$
          \sup_{n\ge0}\|\mathbf1_{[n,n+1]}(\Lambda)\Phi_p\|<\infty.
$$
任意固定实光滑 $\theta$ 支在正内紧段，写 $\theta_R=\theta(\Lambda/R)$。则
$$
     \|\mathsf M\theta_R W_p\|+\|\mathsf M\theta_R\Phi_p\|
                                            \longrightarrow0 .      \tag{4}
$$
首项用能量稿 (5)。次项由同稿 (7) 及对角放大极限，或直接用 $G_p$ 的截断无关性把 $\theta$ 写成两份截断之差。

## 混合 Gram 的截断

先令 $p+q\ne0$，在[能量稿的源近似](energy.md#源在零端)中取同一 $\epsilon$，写
$$
   x=W_{p,\epsilon},\quad y=W_{q,\epsilon},\quad
   u=e^{p\Lambda}x,\quad v=e^{q\Lambda}y,\quad S=S_\epsilon.
$$
取 $\zeta=\eta_R$，本节中 $\zeta'$ 已含 $1/R$。指数均在所需紧段读取。令 $D_f=[H,f(\Lambda)]$，$D=[H,\Lambda]$，$Q_0=1-P_0$。由长度二重对易式在固定紧带上作指数共轭，按型有
$$
           H v=q D v-q^2 P_0 y+e^{q\Lambda}S .
$$
因而对于充分小的 $\epsilon$，
$$
 \begin{aligned}
     \mathfrak h(\zeta u,\zeta v)
         &=q D(\zeta^2 u,v)-q^2\langle P_0x,P_0y\rangle
                  +\langle x,e^{(p+q)\Lambda} S\rangle
                  +D_\zeta(\zeta u,v),\\
         &=-p D(\zeta^2 u,v)+4p\langle u,\zeta\zeta'Q_0v\rangle
                  -p^2\langle P_0x,P_0y\rangle
                  +\langle S,e^{(p+q)\Lambda} y\rangle
                  -D_\zeta(u,\zeta v).
 \end{aligned}
$$
$D_f(u,v)$ 表 $\mathfrak h(u,fv)-\mathfrak h(fu,v)$。次式由交换两槽取共轭并用 $[D,\zeta^2]=-4\zeta\zeta'Q_0$ 得出。将两式分别乘 $p/(p+q)$、$q/(p+q)$ 相加消去 $D$。

现在将左边改为 $\mathfrak h(\zeta(u-x),\zeta(v-y))$。在减去的 $\mathfrak h(\zeta u,\zeta y)$ 和 $\mathfrak h(\zeta x,\zeta v)$ 中分别把 $H$ 放到 $y$ 和 $x$。加回 $\mathfrak h(\zeta x,\zeta y)$ 时，以 $q/(p+q)$、$p/(p+q)$ 的权分别放到 $y$ 和 $x$。所有含 $S$ 的项于是变成
$$
 \begin{split}
  &\left\langle x,
      \left(\frac p{p+q} e^{(p+q)\Lambda}
              -e^{p\Lambda}+\frac q{p+q}\right) S\right\rangle\\
    &\qquad+
     \left\langle S,
       \left(\frac q{p+q}e^{(p+q)\Lambda}
              -e^{q\Lambda}+\frac p{p+q}\right)y\right\rangle .
 \end{split}
$$
括号在长度零点均二阶消失，故此和为 $O_{p,q}(\sqrt\epsilon)$。这正是剪切源多一阶后需要的抵消。

固定 $R$ 先送 $\epsilon\downarrow0$。左边由能量稿 (5) 的图逼近收敛，所有带 $D_\zeta$ 的项只在 $\zeta'$ 的支撑邻域读取，因相距正数的长度带之间质量型为零且常数乘子交换子为零。具体可先在两槽插入一份在过渡带稍大邻域为一的 $\theta_R$，再用与两侧恒定段的光滑分割。该处有强图收敛。继而送 $R\to\infty$，由 (4) 得这些项均趋零。余下关系为
$$
 \begin{aligned}
  \langle G_p,G_q\rangle
    ={}&-pq\langle P_0W_p,P_0W_q\rangle
       +q^2\langle\Phi_p,W_q\rangle
        +p^2\langle W_p,\Phi_q\rangle\\
       &-(p^2-pq+q^2)\langle W_p,W_q\rangle\\
       &+\frac{4pq}{p+q}\lim_{R\to\infty}
                                \int\zeta\zeta'\,d\mu_{pq}.
 \end{aligned}                                                      \tag{5}
$$
包含单个未截断 $\Phi$ 的内积按单位带求和，靠另一槽的指数尾绝对收敛。因此末行极限存在且与 $\eta$ 无关。

令 $L(p,q)$ 为 (5) 末行的积分极限乘 $-2$。若某一参数为负，该槽有指数余量，故此极限为零。一般地，
$$
       \lim_{R\to\infty}\frac1R
            \int g(\lambda/R)d\mu_{pq}(\lambda)
                        = L(p,q)\int_0^\infty g(t)dt               \tag{6}
$$
对开半轴光滑紧支 $g$ 成立。确实先在 (5) 中以 $\eta+t f$ 取代 $\eta$，其中 $f$ 为任意内紧测试，$\eta$ 在其支撑邻域为一。取一次系数即知对 $g=f'$ 极限为零。再用一份 $-(\eta^2)'$ 补回积分，即得 (6)。正参数下这也直接识别出[两波首项 (1)](arrival.md#真长度判别)。

由 $\mathsf M C_q=q^2 W_q$，
$\langle G_p,C_q\rangle=q^2\langle\Phi_p-W_p,W_q\rangle$。在 (5) 扣去相应两项并加回 $\langle C_p,C_q\rangle$，即得
$$
      \langle B_p,B_q\rangle
         =\int\frac{M^2+pq}{(M^2+p^2)(M^2+q^2)}dD_X(M)
                                       -\frac{2L(p,q)}{p+q}.
$$
首式化简得 (1)。对于 $q=-p$，可固定正参数，令负参数趋于所需负值。负半轴的 $G_q$ 强连续，因在负紧段上 $W_q$ 连续，按能量稿 (5) 用同一乘子比较时，对两个 $W$ 的差另有一个普通范数趋零的源差。具体 $(H+q^2)(W_{q,\epsilon}-W_{r,\epsilon})=(r^2-q^2)W_{r,\epsilon}$，右边在 $\epsilon$ 及紧段上一致受控。乘子差和导数差自身也一致趋零。于是由显示的质量积分给可去值 $a'(p)$。

## 从放大窗缩至固定宽度

在 $\Lambda>0$，记 $u=\Phi_p,v=\Phi_q$，由[局部方程](energy.md#等号给开半轴上的自由方程)中无需等号的部分，有 $Hu=pD u$，$Hv=qD v$。利用 $D$ 的反 Hermitian 性和 $[D,f]=-2f'$，对任意实内紧光滑 $f$，
$$
  \boxed{\qquad
       2\int f'\,d\mu_{pq}
           =\frac{\mathfrak h(u,fv)}p+
                         \frac{\mathfrak h(fu,v)}q .
        \qquad}                                                     \tag{7}
$$
因为后两项分别是 $-D(u,fv)$ 和 $D(fu,v)$。此式对一切符号成立。

先证开半轴上绝对连续。对 Lebesgue 零测紧集 $K$ 取光滑窗 $g_j$，$0\le g_j\le1$，在 $K$ 上为一，支撑于缩至 $K$ 的开邻域。取同一正内紧段内一枚实光滑积分一的窗 $h$，令 $f_j$ 为 $g_j-h\int g_j$ 自左端起的原函数。于是 $f_j$ 共同紧支，一致趋零且导数有界。由能量稿 (7)，$f_j u,f_j v$ 在质量图中有界，普通范数趋零，故弱图趋零。用 (7) 得 $\mu_{pq}(K)=0$。正对角测度由内正则性给绝对连续，混合由 Cauchy 得到。

取实 $g\in C_c^\infty(0,1)$，$|g|\le1$。取 $h\in C_c^\infty(2,3)$，积分一，定义
$$
      f_R'(\lambda)= g(\lambda-R)-\frac1R h(\lambda/R)\int_0^1 g ,
                      \qquad f_R(0)=0 .
$$
$R>2$ 时支撑包含在 $[R,3R]$，$f_R$ 一致有界。由单位带上盖与能量稿 (7)，
$$
      \|\mathsf M f_R u\|+\|\mathsf M f_R v\|\le C_{p,q}
$$
一致于 $g,R$。确实导数在一份单位带上有界，其余非零部分有 $O(1/R)$ 的上盖，故导数的一次、二次积分都受控。于 (7) 两个未切的槽，各插入在 $[R,3R]$ 邻域等于一、支在固定倍率段的光滑窗，(4) 给其质量能量趋零。于是
$$
     \sup_{|g|\le1}
       \left|\int g(\lambda-R)d\mu_{pq}(\lambda)
                      -L(p,q)\int_0^1 g(x)dx\right|
                                \longrightarrow0 ,
$$
其中用了 (6) 对 $h$ 的极限，且上确界在上述光滑窗上取。由绝对连续性这就是 (1) 的固定宽度结论。由 (1) 先在任意有限段上乘 $e^{-(p+q)x}$，再按单位带估计去尾，即得 (2)。

## 两个后果

对所有 $p>0$，(1) 的正负两槽给
$$
 \begin{gathered}
    \|B_{-p}\|^2=A_p,\quad
    \|B_p\|^2=A_p-L(p,p)/p,\quad
    \langle B_p,B_{-p}\rangle=a'(p),\\
    |a'(p)|^2\le A_p\big(A_p-L(p,p)/p\big).
 \end{gathered}
$$
对不同的 $p,q>0$，两次 Cauchy 分别用于 $L$ 及 $B$，给
$$
  \frac{\big(\sqrt{pA_p}-\sqrt{qA_q}\big)^2}{p+q}
      \le \langle B_p,B_q\rangle
      \le \sqrt{(A_p-L(p,p)/p)(A_q-L(q,q)/q)} .
$$
这里 $L$ 的正半定性直接由 (6) 在非负测试上取极限得到。这说明一枚近饱和同时约束其余质量尺度，精确饱和则强制 $pA_p$ 为常数。

还有局部偏差的平方可和性。取非负 $g_0\in C_c^\infty(0,1)$，积分一，置 $c_n=\int g_0(\lambda-n)d\mu_{pq}$。则
$$
        \sum_{n=1}^\infty
        \left\{\left(\int_n^{n+1}|w_{pq}(\lambda)-c_n|d\lambda\right)^2
                  +|c_{n+1}-c_n|^2\right\}<\infty .                 \tag{8}
$$
确实对每个 $n$，以 $g(\lambda-n)-g_0(\lambda-n)\int g$ 或 $g_0(\lambda-n-1)-g_0(\lambda-n)$ 取 (7) 的 $f'$。所得 $f$ 支在 $[n,n+2]$，$\mathsf M f u$ 和 $\mathsf M f v$ 范数一致有界。令 $\mathcal E_n$ 为 $\mathsf M z$ 的闭张成，$z\in\mathcal V$ 支在此带。按 $n$ 模三分类，各类中的 $\mathcal E_n$ 两两正交，因为质量型在分离带上为零。取固定光滑截断 $\gamma$ 在零点附近为零且在 $[1/2,\infty)$ 为一。由能量稿与 (4)，$\mathsf M\eta_R\gamma u$ 有普通范数极限，$v$ 同理。具体拆成 $\mathsf M\eta_R Y_p$、固定低端校正及 $\mathsf M\eta_R\gamma W_p$ 即可。故 (7) 右边由两个固定极限向量到 $\mathcal E_n$ 的投影范数之和乘常数控制。一致于 $g$ 取上确界后用正交性即证 (8)。

**边界。** (8) 不给 $c_n-L(p,q)$ 的平方可和性。固定宽度的极限是长度测度的全变差收敛，不断言向量在某个重数平凡化中逐点收敛。
