# 纵向位移的二阶动量导数和应力列的交叉项

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 采用[两个动量导数 (1)–(5)](metric.md)、[纵向二次权 (6)–(8)](longitudinal.md)、[投影 (1)–(8)](projection.md)、[梯形公式 (4)–(6)](trapezoid.md)和 05 端[应力标架 (1)–(5)][frame]及其候选前提。固定一条实际切线。$\mathcal H_0$ 是水平原点的单点能量空间，$\mathcal K_k$ 是水平动量空间。用 $J_k:\mathcal K_k\to\mathcal H_0$ 为梯度等距映射，$U_k:\mathcal K\to\mathcal H_0$ 为三列应力的等距映射。$P_k=J_kJ_k^*$，$\Pi_k=U_kU_k^*$。有 $\Pi_k\le P_k$。

## 两份速度

沿用 $k=rn\ne0$，$\theta$ 为方向角，$m$ 为质量，$\lambda=(r^2+m^2)^{1/2}$。标架稿的 $\mathcal K$ 的三槽依次是迹和两份剪切，内积的测度为 $d\rho_0/2,d\rho_2/2,d\rho_2/2$。下面取常列 $c=(-1/2,1,0)$，未经截断时它只是记号。记
$$
  L_t=U_k(e^{-t\lambda}c),\qquad
  W_t(k)=r^2[L_t+Q_n(t)],\qquad
  W(k)=\lim_{t\downarrow0}W_t(k)=r^2D_n(k).
$$
$Q_n(t)=v_0((n\cdot x)^2/2,t)$。如[动量导数 (3)](radial.md)，纵向列的两份速度
$$
     \mathcal B(k)=
       \lim_{t\downarrow0}(1-\Pi_k)(r\partial_r L_t,\partial_\theta L_t)
                 =(r\partial_r D_n(k),F(k))
$$
在 $\mathcal H_0\oplus\mathcal H_0$ 强收敛。作用在两槽的投影取同一个。其平方范数与 $r$ 可比。对 $a(k)\in\mathcal K$，先限于[标架 (1)–(2)][frame]中的三类正高度输入的光滑系数组合，定义
$$
        \mathcal E_k(a)=(1-\Pi_k)
               (r\partial_r[U_k a],\partial_\theta[U_k a]).
$$
即只保留在全部应力列外的分量。它在每个 $k$ 仅依赖 $a$ 在该处的值。下式使用标架圈内和外部的两种内积，内积对第二槽线性，
$$
 \boxed{\quad
   (\mathcal E_k(a),\mathcal B(k))
      =4r^2\left(a,\left(0,\frac1{\lambda^2},0\right)\right)_{\mathcal K}
                                         -2(U_k a,D(k)).
       \quad}                                                        \tag{1}
$$
右边的 $D$ 是[投影稿](projection.md)的逆质量迹梯度余项。特别是左边这个线性或反线性配对有单独的连续延拓，算子范数至多 $C\sqrt r$。不需要假设 $\mathcal E_k$ 本身有界。

若只用迹列，令
$$
   a_{h,R}=\left(
          m^2\int_h^R \frac{\sinh(r(t-h))}{r}e^{-t\lambda}\,dt,\ 0,\ 0
                     \right),\qquad 0<h<R<\infty .
$$
有精确负值
$$
     \boxed{\qquad
       \lim_{h\downarrow0}\lim_{R\to\infty}
               (\mathcal E_k(a_{h,R}),\mathcal B(k))=-\|D(k)\|^2 .
             \qquad}                                               \tag{2}
$$
因此若每个动量都使该极限非负，则 $X$ 有尺度律。若采用[非定常平均](rotation.md#在非定常测度下的两个严格常数)，(2) 右边的平均为 $-(c_\parallel+c_\perp)r$，在 C 失败时严格负。这是与 (1) 剪切行不同的配对。这里仍缺 (2) 左边的反向估计。

## 二阶导数在全部梯度上的消去

对 $x$ 的光滑紧支环权 $b_k(x)$，若
$$
                       b_k(x)+e^{-ik\cdot x} b_k(-x)=0 ,
$$
则 $P_k P_0(b_k)=0$，这里 $P_0(b_k)$ 专指零高度单点能量向量，如[纵向稿 (6)](longitudinal.md)。确实[梯形公式 (5)](trapezoid.md)将 $\Lambda_k^{1/2}J_k^* P_0(b_k)$ 识别为面片双位移，右边按两端对称化为零。外层算子 $\Lambda_k^{1/2}$ 无核。

取动量开集 $\mathcal O\Subset\mathbb R^2\setminus\{0\}$。若 $Y(k)$ 为 $C^1$ 的 $\mathcal H_0$ 值函数，且 $P_kY(k)=Y(k)$，则有分布等式
$$
             \partial_i(Y,\partial_j W)
                                  =(\partial_i Y,\partial_j W),
                   \qquad \partial_i=\partial_{k_i}.
                                                                    \tag{3}
$$
事实上令 $p_k(x)=e^{-ik\cdot x}-1+i k\cdot x+(k\cdot x)^2/2$，有
$$
                   \partial_i\partial_j p_k=
                             x_i x_j(1-e^{-ik\cdot x}) .
$$
乘径向环带后是上述反对称权。故用有限环带的 $W=P_0(p_k)$ 时 (3) 逐点成立。按[动量导数稿](radial.md#三点核里的同一份差)给出的 $W$ 及一次导数局部一致收敛，送全部环带即可。这里二阶导数在 $\mathcal H_0$ 有范数极限并不是证明所需的条件。

同理，$W_t,\partial_jW_t$ 也局部一致趋向 $W,\partial_j W$，用同稿正高度的两端上盖及固定环的守恒。因此
$$
       \partial_i(Y,\partial_j W_t)-(\partial_i Y,\partial_j W_t)
                     \ \longrightarrow\ 0 \qquad\text{于分布}.       \tag{4}
$$
这是可以更换高度的步骤。光有逐个 $t$ 的二阶高度导数估计不保证 (4)。

## 在三列上求和

令 $Y=U_k a$。用[标架联络 (2)][frame]，记
$$
          \mathcal D_i b=\partial_i b+\frac{2m}{\lambda}
                     (\partial_i\theta)\,\mathsf J b,\qquad
                \mathsf J(b_0,b_1,b_2)=(0,-b_2,b_1).
$$
则 $\Pi_k\partial_i(U_k b)=U_k\mathcal D_i b$，且联络项反自伴。将 $W_t$ 写成
$$
         W_t=U_k b_t+v_0((k\cdot x)^2/2,t),\qquad
                    b_t=r^2 e^{-t\lambda}c .
$$
在 (4) 取 $i=j$ 后求和。对第一项直接用
$$
   \partial_i(a,\mathcal D_i b_t)_{\mathcal K}
        -(\mathcal D_i a,\mathcal D_i b_t)_{\mathcal K}
                            =(a,\mathcal D_i^2 b_t)_{\mathcal K}.
$$
二次多项式对两个方向的二次导数之和给 $2Q(t)$，其中 $Q(t)=v_0(|x|^2/2,t)$。极坐标下两方向的正交补内积之和给 $\mathcal E_k(a)$ 与 $\mathcal B(k)$ 的截断配对。确切地，
$$
 \begin{split}
 &\sum_i\big[\partial_i(Y,\partial_i W_t)
                              -(\partial_iY,\partial_i W_t)\big]\\
 &\quad =\Big(a,\sum_i\mathcal D_i^2 b_t\Big)_{\mathcal K}
          +2(U_ka,Q(t))\\
 &\qquad\qquad -
  (\mathcal E_k(a),(1-\Pi_k)(r\partial_r L_t,\partial_\theta L_t)).
 \end{split}                                                        \tag{5}
$$
这里只用标架的一次可微性，没有对 $U_k$ 的第二导数作假定。右边的 $b_t$ 本身可在质量空间直接微分。

在 $t\downarrow0$ 时依次计算。首先
$$
      \sum_i\mathcal D_i^2 b_t=
       (\partial_r^2+r^{-1}\partial_r)b_t
                   +r^{-2}\left(\frac{2m}{\lambda}\right)^2
                                                    \mathsf J^2 b_t.
$$
第一项在同 $a$ 配对后趋于 $4c$ 的相应配对，第二项把剪切行的 $4$ 改为 $4r^2/\lambda^2$。所得总量为
$$
       \left(a,\left(-2,\frac{4r^2}{\lambda^2},0\right)\right)_{\mathcal K}.
$$
此处第一槽 $a$ 在大质量端有固定正高度指数余量。第二个配对写成
$$
     2(U_k a,Q(t))=2(a,(e^{-t\lambda},0,0))_{\mathcal K}
                         -2(U_k a,T(k,t)-Q(t)),
        \qquad T(k,t)=U_k(e^{-t\lambda},0,0).
$$
按[投影稿 (5)](projection.md)，右边第二项趋向 $-2(U_k a,D(k))$，第一项正好消去上式中的 $-2$。最后一行配对按[动量导数稿 (9)–(10) 及末节](radial.md)取极限。各步在动量紧环上一致，包括 $\mathcal B$ 的趋近，因为高度差估计中的常数在这种环上一致。每个正高度的被投影导数由标架公式为连续向量，故所得函数连续。使用 (4) 即逐点得到 (1)。

右侧的剪切项对 $a$ 的范数上盖用
$$
                  \int r^4\lambda^{-4}\,d\rho_2(m)\le C r .
$$
$D$ 项按[投影稿 (5)](projection.md)有相同阶的上盖。标架稿的三类输入在每个动量处稠密，所以 (1) 确实给出唯一连续延拓。对 $a_{h,R}$ 可先作正高度输入的有限和。在有限正时间段，迹列和一次导数都可直接积分，由标架稿的逐环一阶导估计在该高度紧段一致成立。固定 $h>0$ 后 $a_{h,R}\to(e^{-h\lambda},0,0)$ 于 $\mathcal K$，用 $\int_0^\infty e^{-t\lambda}\sinh(rt)\,dt/r=1/m^2$。故 (2) 内限为 $-2(T(k,h),D(k))$。外限按[投影稿 (2)](projection.md)恰为 $-\|D(k)\|^2$。这里并未将 $h=0$ 时的常迹列送入 $\mathcal K$。

## 两个方向各自的交叉项

令 $C_r(k),C_\theta(k)$ 分别取 (2) 左边中径向、角向两项的同次序极限。有
$$
 \boxed{\begin{aligned}
       C_r(k)&=2(D(k),D_n(k))-2\widehat R_I(k)/r^2,\\
       C_\theta(k)&=-\|D(k)\|^2-C_r(k).
 \end{aligned}}                                                     \tag{6}
$$
为证此式，在 (4) 收缩 $n_i n_j$，即取同一射线上的二次径向导数。$\mathcal D_r=\partial_r$。与 (5) 同理，先在给定的光滑输入上得
$$
      ((1-\Pi_k)r\partial_r(U_k a),\,r\partial_r D_n)
         =\lim_{t\downarrow0}\big[2(a,c)_{\mathcal K}
                                        +2(U_ka,Q_n(t))\big].
$$
右侧常列只用于这些输入。用 $Q_n(t)=D_n(k,t)-U_k(e^{-t\lambda}c)$，得右边恰为 $2(U_ka,D_n(k))$。这也给出连续延拓。用 $a_{h,R}$，先送 $R\to\infty$，得 $2(T(k,h),D_n(k))$。按[动量导数稿 (5)](radial.md)，$(Q(h),D_n(k,h))\to-\widehat R_I(k)/r^2$，这里可以把第二槽换成 $D_n(k)$，由[纵向稿 (7)](longitudinal.md)的偶部误差和 $\|Q(h)\|\lesssim h^{-1/2}$。再用 $T(k,h)-Q(h)\to D(k)$ 得 (6)。

**范围与版本**　这里消去的是 (3) 中两枚导数压在标架的外部读数。并未从 (2) 的有界交叉极限推出迹列的两份速度各有范数极限。采用度量稿 ede3e107038c、动量导数 2f90ec786751、纵向稿 1c774a97340c、梯形公式稿 e2b268e1eed1、投影稿 3890173803ff 和 05 应力标架 6751e1b2a50f。

[frame]: ../../20261211-ising-c4-05/evolution/frame.md
