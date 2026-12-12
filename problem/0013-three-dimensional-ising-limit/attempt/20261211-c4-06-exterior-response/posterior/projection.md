# 逆质量波与环带原函数相加后的真实面向量

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 将 05 端 [单点能量标架 (1)–(5)][frame]、[有限余项 (1)–(5)][defect]接到本端[能量转移 (1)–(4)](gradient.md)及[逆时间谱 (1)、(6)](spectrum.md)。这些上游均为候选。固定实际切线 $X$，不要求有尺度律。

## 记号与结果

底面水平动量 $k\in\mathbb R^2$，$r=|k|$。令 $A$ 为时间生成元，$\Lambda_k$ 为纤维时间生成元，$\mathsf M^2=A^2-|\mathbf P|^2$ 为质量平方。用 $U_a$ 为高度 $a>0$ 的应力迹的真面预测，定义
$$
        q_a=\mathsf M^{-2}U_a,\quad
        S_a(k)=\sum_j e^{-a\Lambda_k}C_{j,k},\quad
        H_a(k)=\Lambda_k^{-1} S_a(k)\quad(k\ne0).
$$
$J_k:\mathcal K_k\to\mathcal H_0$ 是[能量转移 (3)](gradient.md)的等距嵌入，$P_k=J_k J_k^*$。它作用在全部中心化翻号偶面读数的能量空间，限制在 05 标架稿的迹列上得到其等距映射。写
$$
    \begin{aligned}
      T(k,a)&=J_k\Lambda_k^{1/2}q_a(k)\quad(k\ne0),&
      Q_a&=T(0,a)=\int_a^\infty(t-a)J_0\Lambda_0^{1/2}U_{t,0}\,dt,\\
      D(k)&=\lim_{a\downarrow0}(T(k,a)-Q_a),&
      D^\parallel(k)&=P_kD(k),&
      D^\perp(k)&=(1-P_k)D(k).
    \end{aligned}
$$
$T$ 为[05 有限余项稿][defect]中的 $S$。$Q_a$ 是[能量转移 (4)](gradient.md)的 $Q_a^{\rm en}$。$D(k)$ 为具有 $\|D(k)\|\le C\sqrt r$ 的连续向量函数，不是[谱密度稿](representative.md)的迹幅度包络。以下用 $\mathfrak a(t)=\sup_u\min(t/u,u/t)^\delta\sqrt{u^6 b_X(u)}$ 表示该包络。

对 $k\ne0$ 置
$$
                        B(k)=2\Lambda_k^{-1/2}J_k^*D(k).
$$
则
$$
 \boxed{\begin{aligned}
     H_a(k)+2q_a(k)&=e^{-a\Lambda_k}B(k),\\
        \|B(k)\|_k^2&\le C,\qquad
        \|\Lambda_k^{1/2}B(k)\|_k^2=4\|D^\parallel(k)\|^2\le C r .
 \end{aligned}}                                                     \tag{1}
$$
从而存在真实面上的平移协变有界映射 $B:L^2(d^2x)\to L^2(\pi_X)$。$f$ 光滑紧支时有 $\|A^{1/2}B(f)\|^2\le C\|f\|_{\dot H^{1/2}}^2$，且
$$
             H_a(f)+2q_a(f)=e^{-aA}B(f)\longrightarrow B(f)
                           \quad\text{于 }\operatorname{Dom}\sqrt A.
$$
分别取两个加数的极限时可能有累计迹发散。相加不需要它们各自有二次极限。

还得到两个实数极限，
$$
 \boxed{\quad
    \lim_{a\downarrow0} (T(k,a),D(k))
         =-\lim_{a\downarrow0}(Q_a,D(k))
         =\tfrac12\|D(k)\|^2 .
 \quad}                                                            \tag{2}
$$
特别地在每一固定非零 $k$，
$$
                 B(k)=0\iff D^\parallel(k)=0\iff D(k)=0 .           \tag{3}
$$
这是单动量的结论，不是先在所有 $k$ 假定投影为零。相应的另一个投影见[仿射转动](rotation.md)，与两磁点的配对见[线段读数](line.md)。

## 恒等式与整面意义

按[05 标架稿和余项稿][defect]，有
$$
          V(k,t)=\int e^{-ik\cdot y}v_0(\Theta(y,t))\,d^2y
                       =J_k\Lambda_k^{1/2}U_{t,k},\quad
          T(k,a)=\int_a^\infty b_r(t-a)V(k,t)\,dt ,
             \qquad b_r(t)=\frac{\sinh(rt)}r .
$$
$r=0$ 用 $b_0(t)=t$。前一个等号是[能量转移 (3)](gradient.md)的应用，后一个等号可在迹列上将质量变量写作 $m$，$\lambda=\sqrt{r^2+m^2}$，使用 $\int_0^\infty b_r(t)e^{-\lambda t}dt=m^{-2}$。范数可积性由[05 余项 (4)][defect]。所以两种能量识别确实相同，特别 $T(k,a)\in\operatorname{Ran}J_k$。$k=0$ 的式子在 $a>0$ 亦按能量向量取值，不必先取 $q_a(0)$ 在 $\mathcal K_0$ 的普通范数。

对固定 $a>0$，由[能量转移 (1)–(4)](gradient.md)及 $Q_h$ 的正高度积分，
$$
       S_a(k)=-2\lim_{h\downarrow0}
                     e^{-a\Lambda_k}\Lambda_k^{1/2}J_k^* Q_h .
$$
因该稿 (2)，此限可在 $t$ 积分中得到。另一方面，
$$
       e^{-a\Lambda_k}\Lambda_k^{-1/2} J_k^* T(k,h)=q_{a+h}(k).
$$
用 $\Lambda_k\ge r>0$，相减取限即证 (1)。整面版本可直接令 $a\downarrow0$ 于 $H_a(f)+2q_a(f)$，其纤维按 $\widehat f(-k)e^{-a\Lambda_k} B(k)$ 计算。这里 $\widehat f(k)=\int e^{-ik\cdot x}f(x)d^2x$。由 (1) 和[动量稿 (7)](momentum.md)同一谱反演，得普通及能量范数强 Cauchy，给出有界映射和所述结论。特别真实平面物理梯度 $\nabla$ 按[05 余项稿梯度等距识别][defect]，搬回单点能量空间后有
$$
       \nabla B(f)(y)=
            2\int e^{-ik\cdot y}\,\widehat f(-k)\,D^\parallel(k)
                                                \,\frac{d^2k}{(2\pi)^2}.
                                                                    \tag{4}
$$
等式在 $L^2(d^2y;\mathcal H_0)$。对于正时间预测的梯度由 (3) 的定义直接给出，取时间及空间谱截断再按能量范数传递即可。

## 取向偶部的额外小量

以下可固定 $0<\gamma<1/2$，$\delta$ 充分小。对 $0<ar\le1$，记
$$
        R_a(k)=T(k,a)-Q_a-D(k),\qquad
        R_a^{\rm ev}(k)=\tfrac12(R_a(k)+R_a(-k)).
$$
有
$$
 \begin{aligned}
       \|D(k)\|&\le C\sqrt r\,\mathfrak a(1/r),\\
       \|R_a(k)\|&\le C\sqrt r\,\mathfrak a(1/r)(ar)^{1/2-\delta},\\
       \|R_a^{\rm ev}(k)\|&\le C\sqrt r\,\mathfrak a(1/r)
                                                     (ar)^{1/2+\gamma-\delta}.
 \end{aligned}                                                      \tag{5}
$$
首两式是在[05 有限余项 (1)][defect]中保留振幅，允许微小指数损失。末式去掉一次动量导数，供 (2) 使用。

按 $1/r$ 的长度单位，只需 $r=1$。由[05 标架的正则性][frame]，$p\mapsto V(p,t)$ 在 $|p|t\le1$ 为 $C^{1,\gamma}$，以 $pt$ 作自变量，范数至多 $C t^{-5/2}\mathfrak a(t)$。说明这里的振幅。距零水平半径 $R\ge t$ 的光滑环上，任一上盖一的权对应向量的范数至多
$$
        C\mathfrak a(t)t^{\kappa-1} R^{-3/2-\kappa}.
$$
这是[能量转移稿 (8)](gradient.md)的平方标定极限，未作高度积分，单层只用权的幅度。标架稿对一阶导数差的逐环估计因此可保留 $\mathfrak a(t)$。半径 $t$ 内由该稿 (5) 的点壳上盖直接处理。于 $0<t\le1$ 有
$$
 \begin{aligned}
        \|V(k,t)-V(0,t)\|
                    &\le C\mathfrak a(1)t^{-3/2-\delta},\\
        \|V^{\rm ev}(k,t)-V(0,t)\|
                    &\le C\mathfrak a(1)t^{-3/2+\gamma-\delta}.
 \end{aligned}                                                      \tag{6}
$$

大端用迹的质量上盖，保持相同的振幅。具体 $\|V(0,t)\|^2=\int m^4 e^{-2tm}d\rho_0(m)/2=4\pi t b_X(2t)$。于 $[M/2,M]$ 取 $t=1/M$，再按二幂往下求和，得到
$$
        \rho_0([0,M])\le C M\mathfrak a(1/M)^2
            \le C M\mathfrak a(1)^2 \max(M^{2\delta},M^{-2\delta}).
$$
无零质量原子。用 $\sqrt{1+m^2}-1\gtrsim\min(m^2,m)$，在 $t\ge1$ 得
$$
        e^t\|V(k,t)\|\le C\mathfrak a(1)t^{-5/4+\delta/2},\qquad
        \|V(0,t)\|\le C\mathfrak a(1)t^{-5/2+\delta}.
                                                                    \tag{7}
$$

由 (6)、(7)，向量
$$
           D(k)=\int_0^\infty [\sinh(t)V(k,t)-t V(0,t)]\,dt
$$
的范数至多 $C\mathfrak a(1)$。计算 $R_a$ 时 $0<t<a$ 的整项被删掉，普通差与偶部的费用分别由 (6) 乘 $t$ 再积分，加上 $\sinh(t)-t=O(t^3)$ 的费用。$a\le t\le1$ 上用
$$
              |\sinh(t-a)-\sinh t+a|\le C a t^2 .
$$
故只须将 (6) 的上盖乘 $a$ 积分，再付 $C a \int_a^1 t^2 t^{-5/2-\delta}\mathfrak a(1)dt$。$t\ge1$ 上用 $C a e^t$ 与 (7) 给 $O(a\mathfrak a(1))$。三项合并正是 (5)。

## 两个不同的极限方向

$r=1$ 时，
$$
  0\le \|Q_a\|^2-\|T(k,a)\|^2
       =\frac12\int(e^{-2am}-e^{-2a\sqrt{m^2+1}})d\rho_0(m)
       \le C \mathfrak a(1)^2 a^{1-2\delta}.
$$
小于一的质量直接用 $Ca$，余者按 $Ca m^{-1}e^{-2am}$ 和上一节的质量上盖作二幂和。另有 $\|Q_a\|\le C\mathfrak a(1)a^{-1/2-\delta}$。由于 $Q_a$ 关于水平旋转不变，$(Q_a,R_a(k))=(Q_a,R_a^{\rm ev}(k))$。反射或转半圈把 $k$ 变成 $-k$，后者也由复共轭得到，故涉及的 $(Q_a,T(k,a))$、$(Q_a,D(k))$ 和 $(T(k,a),D(k))$ 均实。由此
$$
  2(Q_a,D(k))+\|D(k)\|^2
       =\|T(k,a)\|^2-\|Q_a\|^2
                  -2(Q_a,R_a^{\rm ev}(k))
                  -2\Re(D(k),R_a(k))-\|R_a(k)\|^2 .
$$
各项由 (5) 都趋零。加入 $D(k)+R_a(k)$ 得到 (2) 的另一方向。换回原单位，更有
$$
   \big|2(T(k,a),D(k))-\|D(k)\|^2\big|
      \le C r\mathfrak a(1/r)^2 (ar)^\sigma ,
               \qquad 0<ar\le1,\quad 0<\sigma<\gamma-2\delta .
                                                                    \tag{8}
$$
若 $ar\ge1$，左边至多 $C r\mathfrak a(1/r)^2$，由 $\|T(k,a)\|\le\|Q_a\|$ 即得。只用未经取向平均的 $O(\sqrt a)$ 误差与 $\|Q_a\|\lesssim a^{-1/2}$ 相乘，不能推出此极限。

## 两份投影的代价

$T(k,a)$ 属于 $\operatorname{Ran}J_k$，故 (2) 立即给 (3)。定量地，记 $b=\mathfrak a(1/r)$，$x=\|D(k)\|/(\sqrt r b)$。若 $b=0$ 全部为零，以下取 $b>0$。$x$ 一致有界，若 $x>0$ 在 (8) 取 $ar=c x^{2/\sigma}$，$c>0$ 固定充分小，便有
$$
         \frac{\|D^\parallel(k)\|}{\sqrt r\, b}
                    \ge c' x^{\,2+(1+2\delta)/\sigma},
       \qquad
         \frac{\|B(k)\|_k}{b}
                    \ge c' x^{\,2+(2+2\delta)/\sigma}.              \tag{9}
$$
首式用 $\|T(k,a)\|\le C\sqrt r b(ar)^{-1/2-\delta}$。次式由 $J_k^*D=\Lambda_k^{1/2}B/2$，并在 $T(k,a)=J_ke^{-a\Lambda_k/2}J_k^*T(k,a/2)$ 多用一次谱半次幂。这里并未对不同切线的 $D(k)$ 作可比下盖。

再用 (1)、(2) 展开平方得
$$
 \boxed{\quad
  \lim_{a\downarrow0}
   \left[\|\Lambda_k^{1/2}H_a(k)\|_k^2
                   -4\|\Lambda_k^{1/2}q_a(k)\|_k^2\right]
            =-4\|D^\perp(k)\|^2 .
 \quad}                                                            \tag{10}
$$
事实上左侧方括号等于 $\|\Lambda_k^{1/2}e^{-a\Lambda_k}B(k)\|_k^2-8(T(k,2a),D(k))$。其绝对值对 $a$ 一致地至多 $C r\mathfrak a(1/r)^2$，由 (8) 及其大端界。这给出了一个可以在给定测度上支配收敛的**差值**，没有说两个被减项可各自先取极限。

**版本与范围**　上游对象为 05 标架 6751e1b2a50f、有限余项 e6f83860dacc、单点能量转移 fd9b5342e7e9。这里既没有把 $J_k$ 视为满射，也不需对其正交补作先验正性假设。

[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[defect]: ../../20261211-ising-c4-05/evolution/defect.md
