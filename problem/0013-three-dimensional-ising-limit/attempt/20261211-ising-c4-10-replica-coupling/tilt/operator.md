# 对称 Markov 核下的伸缩速度

ising-c4-10 内部 tilt。沿用[积分识别稿 (1)](identify.md)与[单面稿](../plane/charge.md)的各自候选输入。另用 t13s 的[实场矩阵正性推导](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)和有限图 GHS。这里不预设任何尺度律。要点是把全部实强度上的伸缩响应化为一枚概率核的坐标配对。

## 概率核

固定一枚非零非负光滑紧支面窗 $f$，记 $I=\int f$。对 $t\ge0$ 写
$$
              C_{t f}=-D^2 L_X(t f).
$$
这是对称、逐项非负且半正定的二点测度。有限图上是非负远站平均的负三阶累积量，逐项非负用 GHS，半正定用上述实场矩阵正性。固定窗的极限只用有限次磁化插入和远端磁荷逼近，逐项非负使核对正紧支测试给出正测度。例如在任一紧盒先对有限张量和以非负基函数分割逼近，再由盒上光滑包络的二次配对界控制一致范数。也可以在格上取二点测度的弱极限再由光滑配对唯一识别。

定义对称测度
$$
        \Pi_f(dx\,dy)=f(x)f(y)\int_0^\infty C_{t f}(dx\,dy)\,dt .
                                                                    \tag{1}
$$
则 $\Pi_f$ 的两个边际都是 $f(x)dx$。确实，对任一光滑紧支方向 $h$，
$$
   \int_0^T C_{t f}[h,f]\,dt=\int h-D L_X(T f)[h].
$$
当 $0\le h\le C f$ 时余项趋零，由 $0\le D L_X(T f)[f]\le L_X(T f)/T=O_f(T^{-1})$，这里只需 GHS 和有界磁荷。取 $h=f\phi$ 即得边际。由此 $\Pi_f/I$ 是两坐标各服从 $f/I$ 的联合概率，按其第一边际解体得一个可逆 Markov 核。以下写
$$
             \mathcal T_f(a,b)=\int a(x)b(y)\,\Pi_f(dx\,dy).
$$
它在 $L^2(f\,dx)$ 上满足
$$
 0\le\mathcal T_f(a,a)\le \int f a^2,\qquad
 |\mathcal T_f(a,b)|\le
            \mathcal T_f(a,a)^{1/2}\mathcal T_f(b,b)^{1/2}.           \tag{2}
$$
上界只用边际，半正定先对光滑函数由有限图传递，再由上界取稠密极限。$C_{t f}$ 及 (1) 的可测性可按对固定光滑测试的连续依赖处理。

在形如 $h=f a,k=f b$ 的光滑有界相对扰动上，
$$
                    D^2 F_X(f)[h,k]=\mathcal T_f(a,b).               \tag{3}
$$
在 (1) 的 $t$ 积分上先取紧区间作微分。对 $f'=f(1+s a+r b)$、$s,r$ 充分小，$f'$ 与 $f$ 可比，大 $t$ 尾部绝对值由 $C D L_X(T f')[f']=O(T^{-1})$ 控制。小 $t$ 用 Wick 和远端磁荷界。一次变分也同样收敛，高端由 $\int_T^\infty D L_X(t f')[f']dt/t\le L_X(\infty f')/T$ 控制，这里的无穷剂量只指实轴递增极限。

## 一枚坐标配对

令 $f_s(x)=e^{-2s}f(e^{-s}x)$。定义
$$
  \boxed{\quad
   \Lambda_X(f)=-\frac1I\sum_{i=1}^2
       \mathcal T_f\left(x_i,\frac{\partial_i f}{f}\right)
             =-\frac1I\partial_s|_0 F_X(f_s).\quad}                 \tag{4}
$$
分数在 $f=0$ 处置零。它平方可积，因为非负光滑紧支函数有 $|\partial_i f|^2\le2\|\partial_i^2 f\|_\infty f$。位置坐标可减去常数，由 (1) 的边际和 $\int\partial_i f=0$。

证明用平移不变性。对任意光滑紧支 $h$，
$$
  D L_X(t f)[\partial_i h]=t C_{t f}[\partial_i f,h].
$$
这是对 $D L_X(t f)[\partial_i f]=0$ 作一次源微分。取 $h=x_i f$，以 $\dot f=-\sum_i\partial_i(x_i f)$ 得
$$
      \partial_s|_0 L_X(t f_s)
               =-t^2 \sum_i C_{t f}[\partial_i f,x_i f].             \tag{5}
$$
代入积分识别稿 (1) 即给 (4)。为核对换序，在任意紧 $s$ 区间对 $f_s$ 重复 (5)，先把 $t$ 限到紧区间。大 $t$ 尾部用 (1) 的 $t>T$ 部分作 Cauchy，一边的坐标有共同上盖，测度总质量为 $D L_X(T f_s)[f_s]=O(T^{-1})$，另一边的对数梯度二次矩由全边际控制。故尾部为 $O(T^{-1/2})$。小 $t$ 用 (5) 的固定光滑窗配对有一致上盖。这证明沿 $s$ 连续可微的公式，无需假设对支撑移动的双侧任意扰动都有 (3)。

[射线分布 (4)–(5)](ray.md)亦给
$$
        \Lambda_X(f)
          =\frac{1}{2I}\int_0^\infty\frac{b_f(u)}{u}\,du
          =\frac1I\int_0^\infty \frac{b_f(u)}{d_f(u)}p_f(u)\,du
          \ge0.                                                     \tag{6}
$$
确实 $Q_f(t^2)=L_X(tf)/t$，故 (5) 的非负伸缩导数除以 $t^2$ 并积分，按 Tonelli 换序后有 $\int_0^\infty t e^{-ut^2}dt=1/(2u)$。由 (2) 另有
$$
      \Lambda_X(f)\le
       \left(\frac1I\int |x-\bar x|^2 f\right)^{1/2}
       \left(\frac1I\int_{\{f>0\}} \frac{|\nabla f|^2}{f}\right)^{1/2},
       \qquad \bar x=\frac1I\int x f .
$$
这是依赖形状的界。

## 等价条件

对同一实际体切线和固定实数 $\lambda$，以下三项等价。

1. $e^{\lambda s}X_{\rm bulk}(e^s\,\cdot)$ 对全部 $s\in\mathbb R$ 与 $X_{\rm bulk}$ 同律。
2. 对全部光滑紧支非负面概率窗 $f$，$\Lambda_X(f)=\lambda$。
3. [射线稿](ray.md)的每一非零非负窗及每个 $u>0$ 满足 $b_f(u)=\lambda d_f(u)$。

第一、三项的等价性见射线稿，第三项经 (6) 给第二项。反向用 $F_X(c f)$ 的换元式把第二项扩至任意质量。因 $f_s$ 仍是允许的窗，可沿 $s$ 积分得到
$$
        F_X(f_s)=F_X(f)-s\lambda I .
$$
对 $Y=X_{\rm bulk}(e^s\,\cdot)$，其单面磁荷 $L_Y(f)=L_X(f_s)$，故 $F_Y(f)=F_X(f_s)$。用[积分识别定理](identify.md#读数)得 $Y\overset{\rm law}=e^{-\lambda s}X_{\rm bulk}$。这些未定标的伸缩场仍是实际切线的固定正倍数，用同一格距列乘固定倍率即可。

于是只须研究形状变化时 (4) 的一个数。每枚切线可以先有自己的常数，不能在这里直接断言 C。目前尚未证明甚至一枚任取的实际切线对所有面窗有相同的 (4)。
