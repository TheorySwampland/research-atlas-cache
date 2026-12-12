# 一张固定分隔面和横向高阶差分

Lacia，ising-12。固定三维最近邻、单位键、精确临界、零场、无限体积自由态的任一实际磁切线 $X$。在[平移面稿 (1)–(6)](plane.md)和[有界压缩 (1)–(10)](clamp.md)的原格及候选输入上，使用 02 [两光坐标 (1)–(3)](../../20261211-ising-c4-02-entropy/isolate/mixed.md)、t16w [线段双原函数 (1)](../../20261211-conformal-locality/light/single.md)和本端[逐纤维压力 (1)–(3)](../cone/fiber.md)。本页把单个纤维的压力作为**一份**定面有号平方的首项。两槽是同一实标记，横向支撑可任意窄。没有假设磁质量有密度。

## 原格量及结论

沿产生 $X$ 的格距列取每单位 $N$ 格。令 $s>0$ 任意固定，$n\ge1$ 整数，
$$
        r_n=\sqrt{2n/s},\qquad d_n=r_n/2 .
$$
先固定 $n$ 和 $\epsilon>0$。零层取以 $x=R$ 为心、半径 $R$ 的开盘 $A$，$R/N\to1/(2c)$，$c>0$ 充分小。记 $\Sigma$ 为竖直分隔格面 $x=m=\lfloor c a_0 N\rfloor$，$a_0\in\mathbb R$ **不随 $n$ 或 $\epsilon$ 改变**。用[平移面稿](plane.md#原格的预测方差)的 $\mathcal B$，即 $\Sigma$ 及 $A$ 与零层 $x>m$ 半面的对称差。取 $F$ 为下列零层读数，也用作盘内乘法矩阵，
$$
   F=\frac{1}{\epsilon^n\sqrt{G(N)}}\sum_{j=0}^n(-1)^{n-j}{n\choose j}
           \sigma_{(0,\lfloor d_nN\rfloor,\lfloor (j-n/2)\epsilon N\rfloor)} .
$$
整数取整方式不影响各固定分离点的极限。记
$$
      g_F=E[F\mid\Sigma],\qquad
      f_F=E[F\mid\mathcal B],\qquad
      \mathcal S(F)=E f_F^2-\operatorname{tr}(\sqrt{\rho_A}F\sqrt{\rho_A}F).
$$
$\mathcal S(F)$ 有[有号平方 (3)](plane.md#有号的预测差平方)的有限矩阵式。使用[纤维稿](../cone/fiber.md)的 $g(s),l(s),q(s),j(s),R_X(s)$。则
$$
 \boxed{\quad
  \lim_{n\to\infty}\lim_{\epsilon\downarrow0}
  \limsup_{c\downarrow0}\limsup_{N\to\infty}
    \left|\frac{\mathcal S(F)}{c r_n E g_F^2}
                -(2s a_0-1-q(s))\right|=0 .
       \quad}                                                     \tag{1}
$$
$E g_F^2$ 可换为 $E f_F^2$。分母在固定 $n,\epsilon$ 后、充分小 $c$ 和充分大 $N$ 下严格正。也可在分子中换成 $E g_F^2-\Gamma_A(F)$，或用[压缩稿 (8)](clamp.md#投影选择不会改变一阶)的 $2\langle g_F,Cg_F\rangle$，只须投影的两族分别包含 $F$ 与其关于 $\Sigma$ 的镜像。

取
$$
                a_*=\frac{1+j(s)-l(s)}{2s} .                         \tag{2}
$$
这只用二点磁质量。在此平移量下，(1) 右边所近似的数正是 $R_X(s)\ge0$，且为零当且仅当 $X$ 整场固定。因而在所列候选输入下，一枚非固定切线对每个固定 $s$ 都给严格正的一阶有号平方。若每枚实际切线只须有一处 $s$，令 (1) 不取绝对值的有号比上极限在 (2) 时至多为零，即得完整 C。这里的上极限按 (1) 的嵌套次序。没有证明该原格上盖。

## 两个任意横坐标

固定深度 $d=r/2$，以 $y,z$ 表两枚横坐标，$u=y-z$，$D=\sqrt{r^2+u^2}$。写
$$
      k_r(u)=K_X(D),\qquad H_r(u)=-\partial_r k_r(u),\qquad
      p_r(u)=rP_X(D,1/2) .
$$
对实有限符号测度 $h$，先只取有限点的和，$k_r(h,h)$ 表核对 $h(dy)h(dz)$ 的积分，另两核同理。令 $F_h$ 用 $h$ 的系数代替上面标记中除 $1/\sqrt{G(N)}$ 外的系数。则
$$
 \begin{aligned}
    E g_{F_h}^2&=k_r(h,h)+O_h(c)+o_N(1),\\
    \mathcal S(F_h)
       &=c\left[4p_r(h,h)
              -2(d^2-a_0)H_r(h,h)-2H_r(y^2 h,h)\right]+o_h(c).
 \end{aligned}                                                      \tag{3}
$$
末项表示先对 $N$ 取绝对值上极限，再除 $c$ 趋零。固定有限个横坐标时，[贴壁式 (1)](plane.md#原格的预测方差)的证明仍适用，距轴 $O_h(N)$ 的部分用 $O_h(1/c)$ 片，每片宽 $O_h(cN)$，与每个标记相隔 $\gtrsim_h N$。更远的部分照用两端贴壁。给 $\Sigma$ 后两点的普通预测配对为 $k_{r-2ca_0}(u)$ 至 $o_N(1)$。对实际盘，02 [混合稿 (2)](../../20261211-ising-c4-02-entropy/isolate/mixed.md#两条独立光坐标)给一阶为
$$
             2\left(d^2+\tfrac12(y^2+z^2)\right)H_r(u)-4p_r(u) .
$$
把两个一阶相减即证 (3)。去窗、同切点夹逼按平移面稿逐个点的和、差。有限横位置下外部镜像的 (5)–(8) 也照用，因固定平行移位不改变楔图序，互补一阶允许任一固定楔内点。故 (3) 同时可由压缩稿的 (8) 读取。

## 横向差分给同一个正权

写 $M$ 为磁质量，规范 $K_X(D)=2\pi D^{-1}\int e^{-D M}d\rho_X(M)$。取实变量 $v>0$，由 Gaussian 积分及线段稿，
$$
 \begin{aligned}
 k_r(u)&=2\sqrt\pi\int_0^\infty
        v^{-1/2}e^{-(r^2+u^2)v}g(2v)\,dv ,\\
 H_r(u)&=4\sqrt\pi r\int_0^\infty
        v^{1/2}e^{-(r^2+u^2)v}g(2v)\,dv ,\\
 p_r(u)&=2\sqrt\pi r\int_0^\infty
        v^{1/2}e^{-(r^2+u^2)v}D_X(1/(8v),1/(8v))\,dv .
 \end{aligned}                                                       \tag{4}
$$
这里 $D_X(a,b)$ 按 t16w 线段稿表示磁质量导数型减真实长度型，不是主稿的单变量压力。由 $u_s=J[e^{-M^2/(4s)}]$，
$$
        D_X(1/(4s),1/(4s))=g(s)\frac{l(s)-q(s)}{2s}.                \tag{5}
$$
确实质量导数平方范数为 $\int M^2 e^{-M^2/(2s)}d\rho_X/(4s^2)=g(s)l(s)/(2s)$。$l,q$ 连续有界，由[纤维稿 (1)–(3)](../cone/fiber.md)及滑动幂。故 (4) 在离零的 $r$ 上可对 $u$ 作任意阶微分，近零端以 $v^{-1/2}g(2v)$ 支配。$k_r$ 和 $H_r$ 都严格正定于不同点的系数，因每个正 $v$ 的 Gaussian 有严格正 Fourier 密度。

令 $h=h_{n,\epsilon}$ 为上述中心差分测度，$\epsilon\downarrow0$。对每个 $v$，直接求导得
$$
 \begin{aligned}
  \partial_y^n\partial_z^n e^{-v(y-z)^2}\big|_{0,0}
      &= C_n v^n,\qquad C_n=(2n)!/n!,\\
  \partial_y^n\partial_z^n\big(y^2e^{-v(y-z)^2}\big)\big|_{0,0}
      &=-n(n-1)C_{n-1}v^{n-1}.
 \end{aligned}
$$
第二式 $n=1$ 时为零。用核光滑性取差分极限，三核的主项均含同一正的 $C_n v^n$。记
$$
    Z_j=\int_0^\infty v^{j+1/2}e^{-r^2 v}g(2v)\,dv ,
      \qquad E_j[\cdot]=Z_j^{-1}
          \int_0^\infty [\cdot]\,v^{j+1/2}e^{-r^2 v}g(2v)\,dv.
$$
用箭头表示差分极限，则
$$
 \begin{aligned}
   \frac{H_r(h,h)}{k_r(h,h)} &\longrightarrow 2r Z_n/Z_{n-1},\\
   \frac{4p_r(h,h)}{H_r(h,h)}
       &\longrightarrow E_n[(l(2v)-q(2v))/(2v)],\\
   d^2+\frac{H_r(y^2h,h)}{H_r(h,h)}
       &\longrightarrow
      \frac{r^2}{4}-\frac{n(n-1)}{2(2n-1)}\frac{Z_{n-1}}{Z_n}.
 \end{aligned}                                                       \tag{6}
$$

## 两份大项的消去

一次分部积分给
$$
               r^2 Z_n/Z_{n-1}=n+\tfrac12+E_{n-1}l(2v).
$$
现在用 $r^2=2n/s$。$E_n,E_{n-1}$ 都弱趋于 $v=s/2$ 的点质量，并且 $v^{-1}$ 一致可积。确实除 $g(2v)$ 外是形状 $n+3/2,n+1/2$、率 $2n/s$ 的 Gamma 权。均值趋于 $s/2$，方差为 $O_s(1/n)$。权函数在该点附近有正下界，在全部正轴有固定多项式上盖，相应正、负固定阶矩由 Gamma 递推一致有界于充分大的 $n$。这也给带 $v^{-1}$ 的结论。

所以 (6) 第一行除 $r$ 后趋于 $s$，第二行趋于 $(l(s)-q(s))/s$。末行的两项均为 $O_s(n)$，必须先相消。代入分部积分后得到
$$
   \frac{r^2}4\left(1-
     \frac{2n(n-1)}{(2n-1)(n+1/2+E_{n-1}l(2v))}\right)
           \longrightarrow \frac{1+l(s)}{2s}.
$$
回代 (3)，有号首项趋于
$$
          s\left[\frac{l(s)-q(s)}s
                      -\frac{1+l(s)}s+2a_0\right]
               =2s a_0-1-q(s),
$$
即 (1)。若用未平移的 $a_0=0$，得到严格负的 $-1-q(s)$，仍未达到 (2) 的目标。所有极限都先固定每一张差分表，不能将日益增大的次数直接带入未定量的去窗极限。
