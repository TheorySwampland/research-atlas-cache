# 复预解式中二点变化项在回归下的符号

ising-02（t17d），Lacia。沿用[闭右半面稿 (1)–(4)](sector.md)中的三维最近邻临界 Ising 模型、实际归一磁切线、不变回归测度 $m_*$ 和上游候选前提。还用[复距离稿 (5)](ward.md)、[回归平衡 (6)–(7)](../balance/return.md)、[同一份小幂测度 (1)](../infinite/weight.md)。四篇所读 Git blob 为 75acc599、8efaf813、25bde457、fda5b229。

## 结论

记 $s=\log r$，$\partial=\partial_s$，$n_X(r)=\int(m^2+r)^{-3}d\rho_X(m)$，$d=3+\partial\log n_X$，$\dot d=\partial d$。取
$$
  q(r,\theta)=\frac1{n_X(r)}
        \int\frac{m^2+r\cos\theta}{|m^2+r e^{i\theta}|^4}d\rho_X(m),
 \qquad c(t)=\cos(2t)-\tfrac12(\sin(2t)+\sin t).
$$
令 $\theta_*$ 为 $c$ 在 $(0,\pi/4)$ 内的唯一零点。它严格大于 $\pi/8$。对 $0<\theta\le\theta_*$，在 $r=1$ 上有
$$
 \boxed{\quad
   -\int\dot d\,q(1,\theta)\,dm_*
        \ \ge\ \frac{\|\dot d\|_{L^2(m_*)}^2}{2\sin\theta}
                     \int_0^\theta t^2 c(t)\,dt .
         \quad}                                                    \tag{1}
$$
若左边为零，则 $m_*$ 几乎每条轨道的二点均是纯幂。反之这些轨道的 $\dot d$ 恒零。这里不由二点的纯幂推出磁场全律的尺度律。

故闭右半面稿 (4) 的整个右端非负，在二点沿尺度有变化时严格为正。在零角有更精确的展开
$$
             -\int\dot d\,q(1,\theta)\,dm_*
                   =\frac{\theta^2}6 \int \dot d^{\,2}dm_*
                        +O(\theta^4).                              \tag{2}
$$
这个符号还没有控制该式左边变系数与磁压力的相关项。

## 沿轨道移动半个虚角

置
$$
         P_X(s)=e^s n_X(e^s),\qquad b_X=P_X'/P_X .
$$
实轴上 $b=d-2$。对 $0\le a<\pi/3$，$P_X(s+ia)$ 的每个质量分量的相角都在 $[-2a,a]$，此区间长度小于 $\pi$。故在任一更窄闭带，$|P_X(s+ia)|\asymp P_X(s)$，对负角由共轭也成立。于是可以连续选取
$$
       \psi(s,a)=\arg P_X(s+ia),\qquad
               -2a\le\psi\le a,\qquad \psi(s,0)=0.
$$
有 $\psi_a=\Re b_X(s+ia)$，$\psi_s=\Im b_X(s+ia)$。各角均有
$$
        q(e^s,\theta)=\frac{1}{\sin\theta}
              \Re\int_0^\theta \frac{P_X(s+it)}{P_X(s)}\,dt ,
                                                                  \tag{3}
$$
由 $(m^2+e^{s+it})^{-2}$ 的 $t$ 微分即得。

以下取 $s=0$ 读积分。若把 $s$ 换成其他实数，$b,\psi$ 及 $P$ 的比只改为 $\sigma_{-s/2}X$ 上的同一读数。上述各量和所有固定阶导数均连续有界，连续性由磁二点的正规族收敛及复距离稿 (5) 前的积分式得到。$b_X'(s+ia)$、$b_X(s+ia)-b_X(s)$ 与它们的任意固定阶径向导数还有 $L^1(m_*)\cap L^2(m_*)$ 共同上盖。这可在 $s$ 的紧段用复距离稿 (5) 对二阶导数 $2n_X$ 的推论，先得 $|b_X(s+ia)+2-c_0(X)|\le C_\epsilon\Omega_X^{1-\epsilon}$，再用闭右半面稿 (4) 前的可积包络。在 $a$ 上的正次导数同样成立。复移时只取上述窄带内的紧集。

固定 $0<t<\pi/4$。轨道不变性和全纯唯一性表明
$$
                \int b'_X(s)\frac{P_X(s+it)}{P_X(s)}\,dm_*
$$
在 $s$ 从零移到 $-it/2$ 时不变，因在这段所在的开带全纯，且在实轴恒定。令 $a=t/2$。平移后取实部，得
$$
 \begin{aligned}
     I(t)&=\Re\int \overline{b'_X(ia)} e^{2i\psi}\,dm_*\\
         &=2\int\left(\sin(2\psi)\,\psi_a\psi_s
                       -\cos(2\psi)\,\psi_s^2\right)dm_* .
 \end{aligned}                                                     \tag{4}
$$
末行对轨道微分作了分部。原函数 $\overline{b_X(s+ia)}e^{2i\psi}$ 连续有界，导数可积，由回归平衡 (7) 可用，即使原函数不在一次空间。相同理由还允许把 $\psi_a$ 换成 $\psi_a-\psi/a$，因 $(\psi/a)\sin(2\psi)\psi_s$ 是同类全导数。

## 调和函数在上边的导数

在 $L^2(m_*)$ 上用 $s$ 的伸缩平移群，生成元写作 $i\xi$，$\xi$ 为自伴算子。强连续先对紧支连续函数由流的连续性，再用稠密性。置 $u(a)=\psi_s(\cdot,a)$，它和全部固定次导数都在该空间中，满足
$$
         u''(a)=\xi^2 u(a),\qquad u(0)=0,\qquad u'(0)=\dot d.
$$
在任意有限谱投影上解方程，再放宽谱投影，可得
$$
          \|u(a)\|_2\ge a\|\dot d\|_2,\qquad
        u(\tau)=\frac{\sinh(\tau|\xi|)}{\sinh(a|\xi|)}u(a)
                           \qquad(0\le\tau\le a).
$$
零频按连续极限。由相角调和性和 $\psi(s,0)=0$，
$$
 \begin{aligned}
     \psi_a-\psi/a
          &=-\frac1a\partial_s\int_0^a \tau u(\tau)\,d\tau\\
          &=-i\operatorname{sgn}(\xi)
                \left(\coth(a|\xi|)-\frac1{a|\xi|}\right)u(a).
 \end{aligned}                                                     \tag{5}
$$
这里也可先作有限频率截断，因为第一行的径向导数已有二次范数上盖。特别地，这个实函数的范数至多 $\|u(a)\|_2$，且与 $u(a)$ 正交，后者由乘子纯虚。未把 $\psi$ 或 $\psi_a$ 分别视为二次可积。

在 (4) 中换成 (5) 后，可再从 $\sin(2\psi)$ 减去常数 $(\sin t-\sin 2t)/2$。由 $-2t\le 2\psi\le t$，新系数模至多 $(\sin t+\sin 2t)/2$，且 $\cos(2\psi)\ge\cos(2t)$。故
$$
                 I(t)\le -2c(t)\|u(t/2)\|_2^2 .
$$
结合 (3) 得 (1)。当 $\|\dot d\|_2=0$，由不变性及轨道连续性，几乎每条轨道的 $\dot d$ 在所有实 $s$ 上均为零。因此 $n_X(r)$ 是 $r^{d-3}$ 的正倍数。由预解式的 Laplace 唯一性及滑动严格上下幂，磁二点即为相应纯幂。具体地，可先对 $(m^2+r)^{-3}$ 作 Laplace 表示，得到 $\int e^{-u m^2}d\rho_X$ 为 $u^{-d}$ 的正倍数，再反演一次。最后，$u(t/2)=(t/2)\dot d+O_{L^2}(t^3)$，$\psi_a-\psi/a=O_{L^2}(t^2)$，在 (4) 中代入给 $I(t)=-t^2\|\dot d\|_2^2/2+O(t^4)$，由 (3) 即得 (2)。
