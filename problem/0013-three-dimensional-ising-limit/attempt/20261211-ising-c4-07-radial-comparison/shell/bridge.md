# 分离磁端跨过薄片的联合律

采用[强入口 (1)–(2)](entrance.md)，以下仍无须闭型入域。记 $K_X(r)=g(r)^2$，不要和标记传递的生成元 $K$ 混用。$B_t^x=b_{X(x,t)}$ 用正高度磁点的壳代表。先列任意厚度的质量和重心。

## 厚度固定

对 $t,s>0$，$T=t+s$，$R=(|x-z|^2+T^2)^{1/2}$，有
$$
 \boxed{\begin{aligned}
    E\int B_t^x(y)B_s^z(y)\,M(dy)&=m_T(x,z):=-T K_X'(R)/R,\\
    E\int y\,B_t^x(y)B_s^z(y)\,M(dy)&=\frac{s x+t z}{T}\,m_T(x,z).
 \end{aligned}}                                                     \tag{1}
$$
确实按[平方标定 (2)](../../20261211-ising-c4-05/energy/square.md)第一行为 $\langle u_{X(z,s)},A u_{X(x,t)}\rangle$，第二行以 $L_y$ 代 $A$。第一行是 $-\partial_t K_X(R)$。第二行第 $i$ 分量用[法向仿射通量](../../20261211-conformal-locality/choice/comparison/flux.md)的刚体旋转公式，是
$$
            (-x_i\partial_t+t\partial_{x_i})K_X(R)
            =-(s x_i+t z_i)K_X'(R)/R .
$$
对磁点可先用径向窄体窗，固定正高度时分离壳代表有一致上盖并收敛，故两次配对和一阶权的绝对可积性均传到点。

## 两端同时靠近真面

取光滑紧支非负非零面权 $f,g_0$，两支撑有正距。记
$$
 \begin{split}
   d\Lambda_\xi(x,z)&=f(x)g_0(z)k(x,z)\,M_1(dx)M_1(dz),\\
          Z&= E\iint d\Lambda_\xi >0,\qquad
   d\mathbb P_*=\pi(d\xi)d\Lambda_\xi/Z .
 \end{split}
$$
$\Lambda_\xi$ 是同一张面上的正测度。$k M_1 M_1$ 在参考窗变动下不变。对任意确定性有界面权 $q$，$T\downarrow0$ 时
$$
 \boxed{\quad
  \frac{\int q(y)B_t[f](y) B_s[g_0](y) M(dy)}{2 T}
     -\iint\frac{s q(x)+t q(z)}T\,d\Lambda_\xi(x,z)
         \ \longrightarrow\ 0\quad\text{于 }L^1(\pi).
      \quad}                                                       \tag{2}
$$
该极限不要求 $s/t$ 收敛。位置在第一端和第二端的权分别为 $s/T,t/T$，面记录在两边都按相同的 $\mathbb P_*$ 重权。结论是积分意义的，未将某一张固定图样上的点密度当作普通随机变量。

**证明。** 以 $U$ 为 $f$ 支撑的紧邻域，$V$ 为 $g_0$ 支撑的紧邻域，彼此分离。限在 $U$ 内，先以
$$
          K_{g_0}(y)=\int k(y,z)g_0(z) M_1(dz)
$$
替换 $B_s[g_0]/(2s)$。按强入口 (2) 的一致二次误差和 (1) 给 $\int_U B_t[f]\,dM$ 的二次上盖，替换的一次误差趋零。然后按强入口 (1)，
$$
          \int_U q K_{g_0} B_t[f]\,dM
           \longrightarrow\int_U q K_{g_0} f\,dM_1
                 \qquad\text{于 }L^1(\pi) .
$$
对固定网格的每格用中心处 $K_{g_0}$ 乘二次收敛即可。其 Hölder 模由 $C M_1(\operatorname{supp}g_0)$ 上盖，属二次空间，故网格误差趋零。右边即 $\iint q(x)d\Lambda_\xi$。在 $V$ 上交换两侧得另一项。

最后用 (1) 第一行，整个平面取 $q=1$ 的左边首项均值趋于
$$
 \iint f(x)g_0(z)\frac{-K_X'(|x-z|)}{2|x-z|}\,d^2x\,d^2z=Z .
$$
等号由 t15g [两端分部 (2)](../../20261211-ising-c4-03-even-channel/plane/chain.md)的实际常数。刚证两邻域内的总和已有相同极限，故由非负性，补集上的一次费用趋零。这就给出 (2)。

## 一次跨越的严格凸差

取有界光滑实函数 $a$，令 $\Phi$ 为其闭值域凸包上的 $C^1$ 实函数。置
$$
 r_t(y)=\frac{B_t[f a](y)}{B_t[f](y)},\qquad
 p_a(z,\xi)=\frac{\int a(x) f(x) k(x,z) M_1(dx)}
                  {\int f(x) k(x,z) M_1(dx)} .
$$
后者即 $\mathbb E_*[a(x)\mid z,\xi]$。所有比值可在分母为零处任取值域中的一个值。定义
$$
   I(t,s)=\frac{E\int B_t[f] B_s[g_0] \Phi(r_t)\,dM}
                 {E\int B_t[f] B_s[g_0]\,dM}.
$$
则当 $T\downarrow0$，
$$
 \boxed{\quad
     I(t,s)=\frac sT\,\mathbb E_* \Phi(a(x))
            +\frac tT\,\mathbb E_*\Phi(p_a(z,\xi))+o(1).
      \quad}                                                       \tag{3}
$$
若 $\Phi$ 严格凸、$a$ 在 $\{f>0\}$ 上非常数，则两项的期望前者严格大于后者。确实，t15g [局部质量 (1)](../../20261211-ising-c4-03-even-channel/mass.md)给 $M_1$ 几乎必然满支撑，且 $k>0$，故给定 $z,\xi$ 的条件律在 $\{f>0\}$ 上满支撑。取 $\Phi(u)=u^2$，差额恰是 $\mathbb E_*\operatorname{Var}_*(a(x)\mid z,\xi)$。若 $a$ 有正下界且 $\mathbb E_* a(x)=1$，取 $\Phi(u)=u\log u$ 则差额是把 $a$ 重权的相对熵投影到 $z,\xi$ 时损失的量。

在 $U$ 中证明 (3)，先按 (2) 的证明用 $K_{g_0}$ 替换归一的远端。近端满足
$$
  \int_U B_t[f]|r_t-a(y)|\,dM\ \longrightarrow 0
            \quad\text{于 } L^2(\pi) .
$$
确实其平方至多
$$
 \left(\int_U B_t[f]\,dM\right)
 \int_U\big[B_t[f a^2]-2a(y)B_t[f a]+a(y)^2 B_t[f]\big]dM .
$$
这里用到了正线性磁响应。两项分别有二次上界和二次零极限，由强入口 (1)。故可把 $r_t$ 换成 $a(y)$，得第一项。限在 $V$，将函数 $v\Phi(w/v)$ 在 $v=0,w=0$ 定为零，在 $|w|\le\|a\|_\infty v$ 且比值属于相应凸包的锥上为 Lipschitz，因其两个偏导在内部有界。对 $v=B_t[f]/(2t),w=B_t[fa]/(2t)$ 同时用强入口 (2)，得 $K_f \Phi(p_a)$。它有二次可积的 Hölder 模上盖，无需对分母作负矩估计。以 (2) 的证明换掉另一端即可。其余区域由 $\Phi$ 有界及 (2) 处理。分母按 (2) 除以 $2T$ 后趋于 $Z$。

## 范围

(3) 在小厚度下无须标记热半群入域，可与[平移熵](entropy.md)的额外条件结果比较。其斜率系数为同一份条件概率的严格 Jensen 差。对任意一条已有尺度律的切线也会出现这样的差，故还不能把每档的正差直接当成对尺度漂移的惩罚。要对数尺度相加，仍需找出随重标定变化的参考费用。
