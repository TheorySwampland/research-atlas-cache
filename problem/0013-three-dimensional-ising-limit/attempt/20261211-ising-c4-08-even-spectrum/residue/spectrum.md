# 临界热波的单倍率等号与幂混合

本端 ising-c2-08，Lacia。取[临界指数](critical.md)、[一阶响应](response.md)的单位距归一实际磁切线 $X$。模型为三维最近邻、单位耦合、精确临界、零场的无限体积自由态。以下在**同一个内菱形增广网**中工作，采用 t16w [单磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、02 [真实截锥的逐条二阶矩 (1)](../../20261211-ising-c4-02-entropy/review/orbit.md)及[内部型 (3)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)在单磁所处奇空间的候选结论。主结论的单倍率升级和从一次等式积分到全部参数，均使用真实抛物线的二重对易子等号。最后从幂混合排除多重维数见[单切线刚性](rigidity.md)。

## 记号与结论

令 $H=M^2$，$h=\Lambda^2$，$v_t=J_X[e^{-tm^2}]$，输入磁质量为 $m$，内积右线性。写
$$
 \begin{aligned}
    n_j(T)&=\int_0^\infty m^{2j}e^{-Tm^2}\,d\rho_X(m),\qquad n=n_0,\\
    g_t&=tHv_t+\frac{h v_t}{4t},\\
    V(t,s)&=g_s-e^{-(s-t)H}g_t\qquad(0<t<s).
 \end{aligned}
$$
$V$ 是[临界指数稿 (5)](critical.md#精确平方和)中圆盘一次系数去掉正指数、送 $c\downarrow0$ 后的一半。固定任意 $\alpha>1$。下面各条件等价。

1. 对所有 $t>0$ 有 $V(t,\alpha t)=0$。只需在正轴内有聚点的一列不同 $t$ 成立。
2. 对全部 $s>t>0$ 有 $V(t,s)=0$。
3. [一阶响应稿 (1)](response.md#首项的双积分)中的 $B_z$ 对 $z>0$ 为常向量，按质量负图读。

满足这些条件时，存在非零有限正测度 $\pi$，支在 $[\delta_-,\delta_+]\Subset(0,1/4)$，及内部等距包含
$$
 \boxed{\begin{aligned}
       n(T)&=\int T^{-\delta}\,d\pi(\delta),\\
       \mathcal I:\mathscr L
        &=L^2\!\left(\frac{2m^{2\delta-1}}{\Gamma(\delta)}
                                     \,dm\,d\pi(\delta)\right)
                                    \longrightarrow\mathcal K_X ,\\
       \mathcal I[f(m)]&=J_X f .
 \end{aligned}}                                                       \tag{1}
$$
这里 $f(m)$ 与 $\delta$ 无关。像空间同时约化 $H,h$，$H$ 作用为 $m^2$，$h$ 逐 $\delta$ 正好是 02 [参考磁波 (3)–(4)](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)的 Bessel 长度平方，取其中 $d=1/2+\delta$ 和保留奇幂的边界实现。更具体地，
$$
       \boxed{\quad
       e^{-(1-1/\lambda)h/(4r)}v_{\lambda r}
                   =\mathcal I[\lambda^{-\delta} e^{-rm^2}]
                  \qquad(r,\lambda>0).
       \quad}                                                        \tag{2}
$$
与单磁差型为零的关系只取下文实际证明的方向。没有从单磁压缩信息直接假定完整向量等式。

## 单倍率的磁压缩

由[热波的域](critical.md#热波的域)，$v_t,Hv_t,hv_t$ 在 $\Re t>0$ 全纯，因而可用解析唯一性将第一条的小范围条件扩大到全正轴。假设第一条成立，令 $P=\log\alpha$。对 $r>0$ 定义
$$
        b_r(x)=e^{-(r-u)H}g_u,\qquad u=e^{x-nP}<r .
$$
取充分大的正整数 $n$。由单倍率关系，这个向量与 $n$ 无关，关于 $x$ 具有周期 $P$。在任意 $(r,x)$ 的小邻域内可固定 $n$ 且 $r-u$ 留正余量，故在实变量中联合实解析，并且
$$
    b_s(x)=e^{-(s-r)H}b_r(x)\quad(s>r),\qquad b_r(\log r)=g_r.
$$
特别 $g_r\in\operatorname{Dom}H^j$ 对每个固定整数 $j$ 成立，并在各该图中实解析。这一表达无需把 $e^{uH}g_u$ 定义为普通向量。

固定 $T>0$，$0<t<T$，$s=T-t$，置
$$
             F_T(x)=\langle v_{T/2}, b_{T/2}(x)\rangle .
$$
若上式定义中取 $u<\min(t,T/2)$，移动质量热算子即得 $\langle v_s,g_t\rangle=F_T(\log t)$。此函数为实数，由楔实结构保持磁实波、质量及真实长度。令 $q(s,t)=\langle v_s,hv_t\rangle$，则
$$
      q(s,t)=4t\{F_T(\log t)-t n_1(T)\}.
$$
利用 $q(s,t)=q(t,s)$，写 $D_T(x)=F_T(x)-T n_1(T)$，得到
$$
                t D_T(\log t)=s D_T(\log s).                        \tag{3}
$$
左端在 $t\downarrow0$ 时趋于零，故 $D_T(\log T)=0$。再除以 $t$，右端趋于 $-D_T'(\log T)$，因而 $D_T(x)$ 在 $x\to-\infty$ 时有极限。周期性给 $D_T\equiv0$。所以
$$
      q(s,t)=4st n_1(T),\qquad
      \langle v_s,g_t\rangle=T n_1(T)
                                \qquad(T=s+t).                     \tag{4}
$$
至此只消去了可由单磁波直接测到的周期部分。

## 全重数上的周期消去

仍取 $T=s+t$。定义实解析双周期核
$$
       G(T;x,y)=\langle b_{T/2}(x),b_{T/2}(y)\rangle,\qquad
       C_2(T)=T^2 n_2(T)-T n_1(T) .
$$
在 $x=\log t,\ y=\log s$ 处，有
$$
 \boxed{\qquad T G+s G_x+t G_y=T C_2(T).\qquad}                      \tag{5}
$$
先给出型域和常数。由上一节，$h v_t=4t g_t-4t^2 Hv_t$ 在 $H$ 域，且在 $M$ 图中实解析。热波的长度图解析性给 $hHv_t=-(h v_t)'$。对 $k_t=h v_t/4$，抛物线型的二重交换子给
$$
     \langle (\partial_t+H)k_t,k_s\rangle
       +\langle k_t,(\partial_s+H)k_s\rangle
                      =\tfrac12 q(t,s).
                                                                    \tag{6}
$$
确实 $\tfrac12[h,[H,h]]=4h$。取 $v=v_t$ 先用有界光滑截断 $F_L(h)=h\chi(h/L)$，$\chi$ 在零附近为一。则
$$
      \|M F_L(h)v\|^2
        =\Re\langle Hv,F_L(h)^2v\rangle
                             +4\|\Lambda F_L'(h)v\|^2.
$$
可用[长度链式 (3)](energy.md#零长度和源)，或用 02 内部型作 Fourier 演算。对两个截断的差，右端因热波在所有长度幂域内而趋零。因此 $F_L(h)v\to hv$ 于 $M$ 图。对两枚实热波作实极化、移 $\partial_t,\partial_s$ 再除以 $16$ 就是 (6)。

记 $R_t=(\partial_t+H)g_t$。由 (4)，$R_t$ 与全部 $v_s$ 及其热导数正交，且
$$
 \begin{aligned}
   k_t&=t g_t-t^2 H v_t,&
   (\partial_t+H)k_t&=g_t+tR_t-2tHv_t,\\
   \langle g_t,Hv_s\rangle&=Tn_2(T)-n_1(T),&
   R_t&=t^{-1}(\partial_x b_t)(\log t).
 \end{aligned}
$$
代入 (6)，含两个 $g$ 的项为 $TG$，含 $R_t,R_s$ 的项为 $sG_x+tG_y$，用 $b$ 的半群性将热时两端移到 $T/2$ 即可。余下项为
$$
     -(T^2+2ts)(T n_2-n_1)+2tsT n_2 .
$$
右端为 $2ts n_1$，合并即得 (5)。

固定 $T>0$ 和任意实 $x$。把 (5) 中的 $G$ 及其偏导都求在 $(T;x,\log(T-t))$，保持 $s=T-t$。这是 $t$ 在零点附近的实解析等式，已知它在 $t=e^{x-nP}$、$n$ 充分大时成立。因而它对整个 $0<t<T$ 成立。这里没有把 $\log t$ 当作在零点实解析，第一变量 $x$ 已按周期固定。再令 $s=e^{y-nP}\downarrow0$，得
$$
                 G(T;x,y)+G_y(T;x,y)=C_2(T)
                                      \quad(x,y\in\mathbb R).
$$
周期性消去唯一可能的指数项，故 $G(T;x,y)=C_2(T)$ 处处成立。对任意 $r>0$ 取 $T=2r$，由 Gram 核为常数得 $b_r(x)$ 与 $x$ 无关。因此 $g_s=e^{-(s-t)H}g_t$ 在完整内部空间成立，证第一条推出第二条。

## 与预解响应的等价

由[一阶响应 (1)](response.md#首项的双积分)第二条直接推出第三条。反向若 $B_z$ 在质量负图中为常数，将其首式
$$
                 (H+z)^{-2}B_z=\int_0^\infty e^{-zt}t g_t\,dt
$$
关于 $z$ 求导，得到
$$
             t^2g_t=2\int_0^t e^{-(t-u)H}u g_u\,du .
$$
可先投到每个固定的 $H$ 有界带，再用 Laplace 唯一性。热波的长度及质量上盖使 $u g_u$ 在零端局部可积且大端至多多项式增长。在固定带内对最后一式求导即得 $\partial_t g_t=-H g_t$。带内积分后穷尽得到第二条。

## 从一次式积分到所有正参数

现设第二条成立。由 $(\partial_u+H)g_u=0$ 和 $h v_u\in\operatorname{Dom}H$，
$$
                  [H,h]v_u=u^{-1}h v_u-4u H v_u .                  \tag{7}
$$
取 $\lambda>1,\ u=\lambda r,\ p=(1-1/\lambda)/(4r)$，记 $u_r^\lambda=e^{-ph}v_u$。有
$$
  (\partial_r+H)u_r^\lambda =
      e^{-p h}\big((1-\lambda)Hv_u
               -p[H,h]v_u+(p/r-4p^2)h v_u\big)=0 .                 \tag{8}
$$
为核验正的衰减指数，在 02 内部型 (3) 中对 $e^{iah}v_u$ 取任意公共型域测试，以 (7) 将一次型写为普通配对。公共型域在 $M$ 图中稠密，可按[点源稿 (1) 后](../screen/source.md#两种参数的交换子)先作紧传播的质量平滑。故
$$
         H e^{iah}v_u=e^{iah}(Hv_u+ia[H,h]v_u+4a^2 h v_u)
$$
在普通向量中成立。将 $e^{-px}$ 在 $x\ge0$ 的函数延为整线 Schwartz 函数后 Fourier 反演，即可对 $e^{-ph}v_u$ 使用所需的二次展开。普通向量的微分和 (7) 给 (8)，因 $4up=\lambda-1$，$1/r-4p=1/u$。

故 $u_{r'}^\lambda=e^{-(r'-r)H}u_r^\lambda$ 于 $r'>r>0$。对每个固定 $r$，$u_r^\lambda$ 对 $\Re\lambda>0$ 全纯。确实当指数为增长时，所需的实正增长率为 $(\Re(1/\lambda)-1)/(4r)$，严格小于余弦带分片给的 $\Re(1/\lambda)/(4r)$。在任一紧段都保留正余量。故这一热时传递式也对 $0<\lambda\le1$ 成立。

## Hankel 核与长度

取 $\lambda>1>\mu>0$，先固定 $r+s=T$。由刚得的传递，$\langle u_r^\lambda,u_s^\mu\rangle$ 只依赖 $T$，可将两端同时追溯到任一较小的共同热时后移动热算子。取
$$
                    \frac{s}{r}=\frac{\lambda(1-\mu)}
                                                 {\mu(\lambda-1)} .
$$
两端的长度指数恰好相消，且 $\lambda r+\mu s=\lambda\mu(r+s)$。再用实解析性得到
$$
            \langle u_r^\lambda,u_s^\mu\rangle=n(\lambda\mu(r+s))
                              \qquad(r,s,\lambda,\mu>0).           \tag{9}
$$
尤其令 $r=s=1/2$、$w_x=u_{1/2}^{e^x}$，则 $\langle w_x,w_y\rangle=n(e^{x+y})$。在有限线性组合上作平移 $T_a w_x=w_{x+a}$。这是良定义的对称映射，因为任一平移后的范数平方等于平移前与双倍平移后的配对，零关系仍为零。对固定有限和 $w$ 反复用 Cauchy，
$$
     \|T_a w\|\le\|w\|^{1-2^{-k}}\|T_{2^k a}w\|^{2^{-k}},
     \qquad
     \|T_b w\|\le C_w(e^{-\delta_- b}+e^{-\delta_+ b}).
$$
第二式由真实磁谱累计上盖。令 $k\to\infty$，得 $\|T_a\|\le\max(e^{-\delta_- a},e^{-\delta_+ a})$。每个 $T_a=T_{a/2}^2$ 为正，逆为 $T_{-a}$，由 (9) 及局部有界性知强连续。故 $T_a=e^{-aD}$，其中 $D=-\log T_1$ 谱支在 $[\delta_-,\delta_+]$，先对有理参数用正根唯一性即可。取 $w_0$ 的 $D$ 谱测度即得 (1) 的 $\pi$。

对 $m^2$ 的 Laplace 唯一性给出 (1) 所写的质量测度在 $\delta$ 上的积分恰为 $\rho_X$。按 (9)，$\lambda^{-\delta}e^{-rm^2}\mapsto u_r^\lambda$ 等距。这些函数张成稠密，例如将共同因子 $e^{-m^2}$ 吸入有限测度，用 $e^{-\delta},e^{-m^2}$ 的多项式在相应紧矩形上逼近。于是得到 $\mathcal I$ 及 (2)，$\lambda=1$ 即是单磁嵌入。热时传递说明 $H$ 按 $m^2$ 约化，另有
$$
             e^{-a h}u_r^\lambda
               =u_{r/(1+4ar)}^{\lambda(1+4ar)}
                                          \qquad(a\ge0).
$$
右端由指数合并直接核对。在 (1) 的参考侧这正是 Bessel 长度平方的热核作用，按 02 参考磁波稿 (3) 乘 $e^{-aR^2}$ 后改回 Gaussian 参数即可。两种自伴半群在稠密族上的等式给出所述约化。至此仍允许 $\pi$ 不止一个支点。
