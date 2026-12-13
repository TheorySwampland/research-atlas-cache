# 对单个角系数截取能量多项式

沿用[角矩延拓 (1)–(3)](cross-moment.md)的记号，$J$ 为八旁的小闭区间，$R=16$。记
$$
        s(w,z)=\beta(w,z)-b(w),\qquad y=w-8,\qquad z=R+x+i h.
$$
以下 $s$ 是复角参数之差。由[接触点的曲率 (3)–(4)](production-curve.md)，在实 $w$ 近八、$z$ 近 $R$ 有
$$
   \begin{gathered}
       s(w,R)\asymp -y^2,\qquad
       0<c_0\le\operatorname{Re}s_z(w,z)\le C_0,\qquad
       c_0|h|\le|\operatorname{Im}s(w,z)|\le C_0 |h|,\\
       |\operatorname{Re}s(w,z)-s(w,R+x)|\le C_0 h^2 .
   \end{gathered}
 \tag{1}
$$
首个记号指 $-s(w,R)$ 在两份固定正倍的 $y^2$ 之间。三个变量在所用小复邻域只有解析函数，实轴取实值。先取充分大的常数 $a_0$，使在曲线
$$
          z_i(h)=R-\delta-a_0h^2+i h,\qquad -H\le h\le H
$$
上 $\operatorname{Re}s\le-c(\delta+h^2+y^2)$。这里 $H,\delta>0$ 将取小，固定后不随角动量改变。写
$$
 \begin{aligned}
    g_j(w)&=\exp\{-A j(w-w_c)^2+i\xi(w-w_c)\},\\
    W_j(w,z;\phi)&=s_z(w,z)\,g_j(w)
                 \exp\{j[-s(w,z)+B(s(w,z)-i\phi)^2]\} ,
 \end{aligned}
$$
$w_c,\xi,\phi$ 都是实数。$j$ 为大正偶数。存在固定 $A,B>0$，以及 $J,H,\delta$、正数 $\eta,c$，使当
$$
                 |w_c-8|,\ |\phi|,\ |\xi|/j\le\eta ,
$$
有
$$
    \boxed{\qquad
     \left|\int_{z_i}\! dz\int_J W_j(w,z;\phi)
                                 \mathcal E(w,\beta(w,z))\,dw\right|
                                      \le C e^{-c j}.
                \qquad}
 \tag{2}
$$
$J$ 可在固定 $A,B$ 后先取充分小。只对曲线 (2) 内侧使用原角级数，不假设 $\mathcal E$ 在 $z=R$ 有逐能量的全纯延拓。

## 指数预算

在 $|h|\le H$、$-\delta-a_0 h^2\le x\le d_1$ 上，同时考虑稍后将移到的右侧竖边 $x=d_1>0$ 和两条水平边 $h=\pm H$。对 (1) 的实 $w$，$x_+=\max(0,x)$，有
$$
 \begin{aligned}
   -\operatorname{Re}s
          &\le -c_0 x_+ + C(\delta+h^2+y^2),\\
   |\operatorname{Re}s|
          &\le C(x_++\delta+h^2+y^2),\\
   -(\operatorname{Im}s-\phi)^2
          &\le -c_0^2 h^2/2+\phi^2 .
 \end{aligned}
$$
先取 $B$ 足够大以支付 $h^2$，再取 $A$ 足够大以支付 $y^2$，因
$-(w-w_c)^2\le-y^2/2+(w_c-8)^2$。接着将各变量限在足够小的固定域，吸收 $B(\operatorname{Re}s)^2$ 的高阶项。存在与后续缩窗无关的 $C,c'>0$，
$$
       |W_j|\le C
          \exp\{j[C(\delta+(w_c-8)^2+\phi^2)
                        -c'(x_++h^2+y^2)]\}.
 \tag{3}
$$
该选择还使在 $h=\pm H$ 时，把 $s$ 换成从 $s(w,z_i(h))$ 到 $-\delta'+i\operatorname{Im}s(w,z_i(h))$ 的水平线段上任意值，$0<\delta'\le\delta$，去掉因子 $s_z$，仍有 (3) 的 $x_+=0$ 版。确实虚部未变，实部绝对值至多 $C(\delta+H^2+y^2)$。

在左侧曲线，令 $w$ 在 $J$ 的 Chebyshev 椭圆上，即 $u(w)=\cos(\theta+i t)$、$\theta$ 实、$0<t<t_0$，$u$ 为仿射坐标。则
$$
      |W_j|\le C
             \exp\{j C(\delta+(w_c-8)^2+\phi^2+t^2+|\xi|t/j)\}.
 \tag{4}
$$
为此先取实部 $w'$，在略大的实段仍有 (3)。除 $i\xi(w-w_c)$ 外，指数内的函数在 $h=\phi=0$ 取实值，故 $w'$ 沿虚向移位的实部一阶成本至多 $C(|h|+|\phi|)t$，由 (3) 中的 $h^2$ 及 $C(t^2+\phi^2)$ 支付，二阶项一致有界。$s_z$ 仅需一致上界。这一没有孤立线性 $t$ 项的估计将使能量多项式次数可以任选足够小的 $j$ 的正比例。

## 先在左曲线逼近，再移动积分

取 $J$ 满足[矩延拓 (2)](cross-moment.md)，再取 $H,d_1$ 充分小，使整份闭域在其 $z$ 盘内且前述估计成立。$\delta$ 待选更小。此时先固定小的正数 $\epsilon$，令 $n=\lfloor\epsilon j\rfloor$。在 $w$ 的 $J$ 段展开 $W_j$ 的 Chebyshev 级数，截到 $k\le n$，系数为 $a_{j,k}(z)$，用通常的余弦积分定义，包含第零项的系数调整。这些系数均在闭域邻近全纯。

在右竖边和上下两水平边，按 (3)，若 $\delta,\eta$ 小到
$C(\delta+2\eta^2)< c'\min(d_1,H^2)/2$，则每枚系数有
$C e^{-c_2 j}$ 上盖，$c_2=c'\min(d_1,H^2)/2$。由[矩延拓 (2)](cross-moment.md)，取 $\epsilon$ 充分小到 $C_{\rm 矩}\epsilon<c_2/2$，整个
$$
                         \sum_{k=0}^n a_{j,k}(z) M_k(z)
$$
在三边指数小。其沿 $z_i$ 的积分可换成三边，仍指数小。

在原曲线，(4) 按余弦变量移线给省去的第 $k$ 项另有 $e^{-kt}$ 因子。先取 $t>0$ 充分小使 $Ct^2<\epsilon t/4$，再将 $\delta,\eta$ 选到
$C(\delta+2\eta^2+\eta t)<\epsilon t/4$。故整个舍去尾在 $J$ 上一致指数小。由 (1) 和左曲线选择，$|\operatorname{Re}\beta|\le b(w)-c\delta$，故[绝对积分 (1)](cross-moment.md)适用，保留的 $M_k$ 也是原积分。这里曲线可先向左再沿实带接回 $R$ 左侧，宽度给足时在同一盘内，$\operatorname{Re}\beta$ 随 $x$ 增大。于是尾乘 $\mathcal E$ 后的绝对积分仍指数小，得 (2)。所有 $H,d_1,\epsilon,t,\delta,\eta$ 的选择有上述先后次序。特别 $\eta$ 虽小，$\xi$ 仍可大至 $j$ 的一个固定正比例。
