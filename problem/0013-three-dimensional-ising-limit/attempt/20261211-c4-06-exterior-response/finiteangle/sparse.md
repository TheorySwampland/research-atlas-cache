# 单个高角阶的复相位与二点纯幂

Lacia，ising-max-06，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，$K(1)=1$。采用同批[逐格耗散 (1)、(4)–(7)](flow.md)的候选输入及记号。这里只用该稿前半的盘内实性、二点谱和条带构造，不用两截锥交、共向投影、模差极限或逐格定值。用到的 12 谐导数、角测度、纤维稿和 02 轨道稿的版本见[同批版本](flow.md#使用边界与版本)。

## 稀疏角的结论

若二点 $K$ 不是纯幂，则对任意 $0<c<d<\infty$，
$$
   \boxed{\qquad
       \liminf_{R\to\infty}\;
           \inf_{cR^2\le m\le dR^2}
                          m\,\frac{T_m(R)}{G_m(R)}>0 .
      \qquad}                                                       \tag{1}
$$
其中 $T_m$ 是以二点外函数校准过的模对数，$G_m$ 是相应磁波范数平方。即使只取每个 $R$ 的一枚角阶，同一列上的 $T_m/G_m=o(1/m)$ 也足以迫使 $X$ 的二点为纯幂。没有由此得到 $X$ 的整场尺度律。特别是纯幂二点而整场若非固定，[逐格耗散 (3)](flow.md)仍排除任一带内正比例的小量，但对单个例外角的结论尚缺。

## 真模时间之间的短弦

沿用 $z(y)=\tanh(y/2+i\pi/4)$，$\alpha(y)=z'(y)$，$u(y)=\operatorname{sech}y$，$\omega=\omega_{m,R}$，$m>0$。写
$$
     X_m(y)=\frac{V_m^+(y)}{\omega(y)\sqrt{G_m(R)}},\qquad
       Y_m(y)=e^{iy K_{D_R}} v_m/\sqrt{G_m(R)} .
$$
二者都是单位向量，$X_m$ 由二点给出全部 Gram 核，$Y_m$ 是一条酉轨道。由[逐格耗散 (4)](flow.md)，对任何固定紧区间 $I$ 有
$$
            \int_I\|X_m(y)-Y_m(y)\|^2dy
                            \le C_I\, T_m(R)/G_m(R).               \tag{2}
$$
对上边核仅用其正下界。实 $h$ 满足 $|h|\le1$ 时，把 (2) 用在稍大区间，得
$$
       \inf_{\lambda\in\mathbb C}
       \|\langle X_m(y),X_m(y+h)\rangle-\lambda\|_{L^2(I)}
                           \le C_I'\sqrt{T_m(R)/G_m(R)} .           \tag{3}
$$
确实 $Y_m$ 的同一内积与 $y$ 无关。

令 $\rho=-i(z(y+h)-\overline{z(y)})/2$。由双曲正切的减法公式，
$\rho^2=\overline{\alpha(y)}\alpha(y+h)\cosh^2(h/2)$。所以
$$
     \langle X_m(y),X_m(y+h)\rangle
       =\cosh^{-2m}(h/2)
             \frac{G_m(R\rho)}
              {G_m(R)\overline{\omega(y)}\,\omega(y+h)} .          \tag{4}
$$
确实在两个时间点配对时，平移动量单项式相同，给出 $\rho^{-2m}G_m(R\rho)$，可先以纯虚时间用 12 [谐导数 (2)](../../20261212-ising-12-scale-flow/spin.md)证明，再用 Laplace 全纯性。两份角窗系数恰为 $\overline{\alpha(y)}^m\alpha(y+h)^m$。

在 $I$ 上，(4) 最后的分式有一致展开
$$
      1+i h\,a_{m,R}(y)+O_I(h^2),\qquad
      a_{m,R}(y)=u(y)L_m(Ru(y))-\Im\frac{\omega'(y)}{\omega(y)} .
                                                                    \tag{5}
$$
这是因为 $\rho|_{h=0}=u(y)$，
$-2\,\partial_h\rho|_{h=0}/u(y)=\tanh y+i u(y)$。
分母的对数导数实部正为 $L_m(Ru(y))\tanh y$。同批 (6) 的相对复圆盘和反射估计控制剩余的二阶导数，所需常数对 $m/R^2\in[c,d]$ 一致。取 $h=1/\sqrt m$，则 $\cosh^{-2m}(h/2)\to e^{-1/4}$。由 (3) 得
$$
      \operatorname{dist}_{L^2(I)}(a_{m,R},\mathbb R)
             \le C_I''\left(\sqrt{m\,T_m(R)/G_m(R)}
                                       +m^{-1/2}\right) .           \tag{6}
$$
距离中的实数指常函数。

## 外函数只剩常数相位速度时

假定 (1) 不成立，沿相应子列取 $m/R^2\to 2s>0$。记
$$
       A(w)=\log o_s(w),\qquad
       \Re A(t)=\tfrac12\log g(s(1+t^2)),\quad t\in\mathbb R .
$$
这里 $o_s$ 是 12 [纤维稿 (2)](../../20261212-ising-12-scale-flow/cone/fiber.md)的下半面外函数。按同批 (6)，
$\omega(y)\to\alpha(y)^{-1/2}o_s(\sinh y)/\sqrt{g(s)}$ 连同紧段的一阶导数。因 $\partial_y\arg\alpha(y)=-u(y)$，代入 (5)，(6) 使极限为同一个常数 $C$。令 $t=\sinh y$，即
$$
       \frac{l(s(1+t^2))}{\sqrt{1+t^2}}
                    -\sqrt{1+t^2}\,\Im A'(t)=C .                   \tag{7}
$$
而 $\Re A'(t)=t\,l(s(1+t^2))/(1+t^2)$。于是下半面解析函数 $F(w)=(w-i)A'(w)$ 满足
$$
    \Re F(t)=l(s(1+t^2))-\frac C{\sqrt{1+t^2}},\qquad
    \Im F(t)=-\frac{Ct}{\sqrt{1+t^2}} .                             \tag{8}
$$

说明 $F$ 由这两份有界边值的 Poisson 积分给出。实部 $\Re A(w)$ 的绝对值由 Poisson 上盖至多为 $C_s'(1+\log(2+|w|))$。在实点 $t$ 的半径 $\epsilon(1+|t|)$ 的圆盘，边界函数 $\tfrac12\log g(s(1+t^2))$ 对实变量有全纯延拓和相同上盖，来自同批 (6) 的 $g$ 相对圆盘界，$\epsilon>0$ 固定充分小。以 $\Re A$ 减去这个延拓的实部，过实轴奇反射。在半径减半的圆盘由调和梯度上盖得
$|A'|\le C_s''(1+\log(2+|t|))/(1+|t|)$。其余点在深度与 $1+|w|$ 可比处，直接用内点梯度即可。故 $|F(w)|=O_s(1+\log(2+|w|))$。各部减去边值的 Poisson 积分后奇反射为整平面调和函数，增长至多对数，故为零。

特别 $\Re F$ 在下半面有界。由 (8)、Poisson 核及 Cauchy–Riemann 关系，
$$
  Y\frac{d}{dY}\Re F(-iY)
       = Y\partial_x\Im F(x-iY)|_{x=0}
       =\int_{\mathbb R}\frac{2v}{\pi(1+v^2)^2}\Im F(Yv)\,dv
       \longrightarrow -\frac{2C}{\pi}.
$$
若 $C\ne0$，沿对数半径积分即与有界矛盾。故 $C=0$，于是 $\Im F=0$，全纯 $F$ 为实常数。由 (8)，$l$ 在 $[s,\infty)$ 恒定。正轴实解析性使 $g(x)=c_0x^\delta$ 处处成立。由[角测度的 Gaussian 表示](../../20261212-ising-12-scale-flow/packet.md#外函数上盖)
$K(r)=2\sqrt\pi\int_0^\infty e^{-r^2v}g(2v)\,dv/\sqrt v$，
得 $K(r)=r^{-1-2\delta}$，与前提矛盾。

**边界。** 这里必须读 (4) 的复相位。只保留内积的模会消去 (5) 的一次项。所有结论以一枚实际切线为单位，尺度流变量未在证明中作遍历或积分。

## 同一阶的四分之一次模幂

以 12 [谐导数 (1)](../../20261212-ising-12-scale-flow/spin.md)的原记号 $\gamma_m(X_R),B_m^{\rm geom}(X_R)$ 表四分之一次模幂分数及其几何上盖，$X_R=X(R\,\cdot)/\sqrt{K(R)}$。令
$$
      \Delta_m(R)=1-\frac{\gamma_m(X_R)}{B_m^{\rm geom}(X_R)} .
$$
这两个读数取同一枚盘，开盘与外正则盘的版本各自单独成立。若二点非纯幂，还得到
$$
     \boxed{\qquad
       \liminf_{R\to\infty}\inf_{cR^2\le m\le dR^2}
                                 m\,\Delta_m(R)>0 .
          \qquad}                                                   \tag{9}
$$
这里不需要四分之一次模幂的高角带定值。事实上同批 (4) 的两边 $Z_m^\pm/\sqrt{G_m(R)}$ 均为单位向量，按中点 Poisson 权 $dy/(2\pi\cosh y)$ 作两份之和。记均值为 $\zeta$，由谐导数稿的中点插值，
$$
         \|\zeta\|^2=\gamma_m(X_R)/B_m^{\rm geom}(X_R),\qquad
     \sum_\pm\int_{\mathbb R}
         \left\|\frac{Z_m^\pm(y)}{\sqrt{G_m(R)}}-\zeta\right\|^2
                            \frac{dy}{2\pi\cosh y}=\Delta_m(R).
$$
将 (2) 的 $Y_m(y)$ 改成 $e^{iyK_{D_R}}\zeta$，右侧改为 $C_I\Delta_m(R)$ 即可。新轨道的范数至多一，其短弦配对仍与起点无关。故 (3)–(8) 原样适用，得到 (9)。这条证明只用内盘插值时就可用原开盘读数。对外正则盘，所有内窗仍定位在该代数中，且小面窗的中点极限用同一几何上盖对差控制，故可取该版本。

## 允许切线同时变化

(1)、(9) 在紧切线集中与二点纯幂子集分离的任意闭子集上一致。较精确地，设 $X_n\to X$ 为归一实际切线，$R_n\to\infty$ 且 $m_n/R_n^2\to 2s\in(0,\infty)$。若 $m_n\Delta_{m_n}(R_n)\to0$ 或 $m_n T_{m_n}(R_n)/G_{m_n}(R_n)\to0$，各项均取自 $X_n$，则 $X$ 的二点为纯幂。

确实，由归一二点的紧拓扑正距连续性，$K_{X_n}(r)\to K_X(r)$。由单磁质量公式和共同滑动幂，所对应的质量测度在紧段弱收敛（边界无质量的紧段），可先用 $e^{-M}$ 加权再按 Laplace 唯一性。大质量 Gaussian 尾和固定阶导数尾一致可略，所以 $g_{X_n}$ 在每个正实紧段连同固定阶导数趋于 $g_X$。同批 (5)–(7) 所用相对解析半径、增长上盖都可以统一，故 (5)–(6) 仍给极限 $X$ 对应的 (7)。其余论证不需要盘代数或角向量随切线连续。二点纯幂条件按共同指数紧区间闭，沿反例列取子列即得开头的一致性。
