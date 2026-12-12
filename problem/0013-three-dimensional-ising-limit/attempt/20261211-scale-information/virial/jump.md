# 跳面上的线性项

ising-04，Lacia。沿用 [任意掩膜](residual.md)、[墙面割线](interface.md) 的同格同切线模型和候选输入。$w$ 仅依第三坐标，以 $s$ 表高度。令
$$
 \begin{aligned}
        U(s)&=2\pi\int_{|s|}^\infty r K(r)^2\,dr,\qquad
        I(s)=\int_0^s U(z)\,dz,\\
        c(t,u)&=(P_X(t)-P_X(u))/(t-u)\qquad(t>u\ge0),\\
        \eta&=3-4\beta,\qquad \delta=2-2\beta,\qquad
        \kappa=\eta\delta/(1+\delta)>0.
 \end{aligned}
$$
$U$ 偶，$I$ 奇。约定 $c(t,t)=P'_X(t)$，包括 $P'_X(0)=0$，后者由 [压强的共同上盖](../gradient/layer.md) 和换元得到。确实，令 $R=t^{-1/(3-2\alpha)}$，在 $t\downarrow0$ 时 $t R^3 K(R)$ 有界，故 $P_X(t)=R^{-3}P_{X(R\,\cdot)/\sqrt{K(R)}}(tR^3K(R))=o(t)$。

## 只对差值扣去整个平面卷积

对任意可测 $0\le w\le b$ 令
$$
       F_w(s)=\lambda_w(s)-\lambda_w(0)
                 -\int_{\mathbb R}[U(s-z)-U(-z)]w(z)\,dz .
$$
则 $F_w(0)=0$，且
$$
             \|F'_w\|_\infty+[F'_w]_{C^\delta(\mathbb R)}\le C_b.  \tag{1}
$$
分别看每个长度为 $1/4$ 的区间。在中心点周围半径 $3$ 之内，以上是 [扣卷积 (1)](residual.md) 的限制。半径 $3$ 以外，核 $K^2$ 的一次、二次导数绝对可积，因其上盖为 $C r^{-4\alpha-k}$，$k=1,2$ 且 $4\alpha>2$。因此差值积分绝对收敛，远区导数一致受控，证 (1)。若 $w$ 非增，记 $\nu=-dw$。则
$$
         \lambda_w(s)-\lambda_w(0)
            =-\int [I(s-z)-I(-z)]\,d\nu(z)+F_w(s).                \tag{2}
$$
这是把 $w$ 分成常数加各处下降跳的正叠加，对常数项的卷积差为零。取分布导数，$-\lambda'_w=U*\nu-F'_w$，为局部可积的非负函数，由 GKS 和共同平移。

当 $w$ 从 $t$ 降到 $u$，且所有变化限于有限区间时，
$$
       \int_\mathbb R [(U*\nu)(s)-F'_w(s)]\,ds
                          = P'_X(t)-P'_X(u).                       \tag{3}
$$
只需单跳的两端极限，因一般剖面夹在两条单跳的平移之间。左端为递增自由耗尽。右端对任一 $t>v>u$，在高度 $0$ 与测点 $s>0$ 之间把剂量提高到 $v$。按 [远离两面 (3)](interface.md)，提高后的测点均值趋于 $c(v,u)$。送 $v\downarrow u$ 得右端上盖，齐次 $u$ 给下盖。式 (3) 只对差整体积分。

## 任意窄的单调过渡

单跳 $w_*=t\mathbf1_{(-\infty,0)}+u\mathbf1_{(0,\infty)}$ 取
$$
                            L(t,u)=F'_{w_*}(0).
$$
它在 $0\le u<t\le b$ 有统一界。将全部过渡改放在 $[0,h]$ 内，仍为非增，跳动测度为 $\nu$，$d=t-u>0$，$\bar s=d^{-1}\int z\,d\nu(z)$。对 $0\le s\le h<1/16$ 一致有
$$
  \boxed{\quad
     \lambda_w(s)=c(t,u)-\int I(s-z)\,d\nu(z)
                         +(s-\bar s)L(t,u)+O_b(h^{1+\kappa}).
         \quad}                                                     \tag{4}
$$
特别，单跳左右同一线性项，
$$
     \lambda_{w_*}(s)=c(t,u)-(t-u) I(s)+sL(t,u)+O_b(|s|^{1+\delta}).
                                                                    \tag{5}
$$
式 (5) 由 (1)、(2) 及墙面值直接得到。为证 (4)，$\lambda_w$ 被 $\lambda_{w_*}$ 及其平移夹住，故两者相差至多 $C_b h^\eta$，用 [扣卷积 (2)](residual.md)。两份卷积差也相差至多 $C_b h^\eta$，因为掩膜差支在宽 $h$ 的带内而 $U$ 在零点附近为 $O(|s|^{\eta-1})$ 且随 $|s|$ 非增。由 (1)，在步长 $h^{\eta/(1+\delta)}$ 上取差商得
$$
                        \|F'_w-F'_{w_*}\|_\infty\le C_b h^\kappa .
$$
于是 $\lambda_w(s)+\int I(s-z)\,d\nu(z)-sL(t,u)$ 在 $[0,h]$ 的振荡至多 $C_b h^{1+\kappa}$。按 $d^{-1}\nu$ 作平均，中项因奇性抵消，第一项由 [过渡恒等式 (2)](interface.md) 精确给 $c(t,u)$，得 (4)。

对中间剂量为 $v$ 的两跳，写 $d_1=t-v,\ d_2=v-u$，有
$$
 \begin{aligned}
      \lambda_w(0)&=c(t,u)+d_2 I(h)-\frac{d_2}{d}hL(t,u)
                                            +O_b(h^{1+\kappa}),\\
      \lambda_w(h)&=c(t,u)-d_1 I(h)+\frac{d_1}{d}hL(t,u)
                                            +O_b(h^{1+\kappa}).
 \end{aligned}                                                      \tag{6}
$$
两跳下每个余项实际上分别还可乘 $d_2/d,d_1/d$，这由两点差与精确加权平均重解即得。

## 首次顶点合并的面积增量

将单跳 $w_*$ 的 $(0,h)$ 段从 $u$ 提高到 $v$，记单位水平面积对数配分增量为 $D(h)$，先对有界竖向范围取水平极限，再两端自由耗尽。则
$$
       D(h)=(v-u)c(t,u) h-(t-v)(v-u)
           \left[\int_0^h I(s)\,ds-\frac{L(t,u)}{2(t-u)}h^2\right]
                           +O_b\!\left(\frac{d_1 d_2}d h^{2+\kappa}\right).
                                                                    \tag{7}
$$
确实，$D(h+\epsilon)-D(h)$ 由竖键插值，夹在增厚前后的 $\lambda$ 于薄层上的积分乘 $v-u$ 之间。固定位置跳幅均为正时，[墙面连续性](interface.md#传递及连续性) 和共同空间连续性使导数为 $(v-u)\lambda_w(h)$，对退化情形直接使用单墙面值。积分 (6) 得 (7)。

**范围。** 式 (4) 允许 $d$ 任意小，余项无需剂量平均。但它只计单调过渡。$d=0$ 时窄缝的两壁读数相同，加权平均式退化为零等式，不能据此除以 $d$ 识别 [薄间隙](slit.md) 的二阶项。
