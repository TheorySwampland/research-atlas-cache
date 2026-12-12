# 有限组相隔胞的三次项

沿用[小组线性化 (1)–(6)](packet.md)与 [t13s 两团相对损失 (2)][merge]。本页在固定的原格大尺度 $r\to\infty$，写 $q=g(r)^2$。令一组有限多枚非负源 $h_a$ 分别位于 $B_{M r}$ 内的互不接触的胞，彼此距离至少 $c r$，$M,c$ 先固定。允许任意硬钉。单胞实际磁荷为 $m_a=Q(h_a)$，$\mu_a$ 为其[分配](packet.md)，并设 $\sum m_a\le C_0 m$，$\theta=g(r)m\to0$。胞数有只依赖于 $c,M$ 的上盖。以下余项对给定参数一致。

## 两组的跨项

各胞分成两组 $A,B$。以 $D(A,B)$ 表两组分别施场的磁荷之和减去全部一起施场的磁荷。设不同组的任意两胞距离至少 $\eta r$，同一组内仍只用 $c r$。若各胞直径至多 $\delta r$、$\delta/\eta$ 充分小，则
$$
 \begin{aligned}
    D(A,B)&=
       \tfrac12\!\iiint \rho(x,y,z)
          \,d\mu_A(x)d\mu_B(y)d(\mu_A+\mu_B)(z)\\
       &\quad+O((\delta/\eta)^\gamma)
                  \!\sum_{a\in A,b\in B}
                  m_a m_b(m_a+m_b)G(i_a,i_b)+o_{c,M,C_0}(\theta^2m).
                                                                    \tag{1}
 \end{aligned}
$$
这里 $\mu_A=\sum_{a\in A}\mu_a$ 是单胞分配之和，**不在组内重新分配**。$i_a$ 为胞内任选一站。第一项来自三标不全部在同一组的有序和除以六。其重复胞项按[碰撞估计](stretch.md)与误差所乘的二重和可比，因此第一种误差也可写为第一项乘 $O((\delta/\eta)^\gamma)$，常数独立于胞数与各截断参数。

## 展开

取各自半宽 $c r/4$ 的邻域界面，将 $W_{h_a}-1$ 投影为 $Z_a$，各项均值零，$\ell(Z_a)=m_a$。由[小组稿 (3)、(5)](packet.md)，
$$
        \|Z_a\|_\infty=O_{c,M,C_0}(\theta),\qquad
        Z_a=\pi_a\sigma(\mu_a)+o_{c,M,C_0}(\theta).
$$
后者首项是奇函数。因此 $E Z_a Z_b Z_d=o(\theta^3)$，$\ell(Z_a Z_b)=o(\theta^2/g(r))$，各字母均互异，以下略去固定参数。对任一胞组 $S$，由分隔性，
$$
    Q_S=\frac{\ell(\prod_{a\in S}(1+Z_a))}
                       {E\prod_{a\in S}(1+Z_a)} .
$$
设 $D_{ab}=m_a+m_b-Q_{\{a,b\}}$。因 $E Z_a Z_b=O(\theta^2)$，有
$$
       D_{ab}=(m_a+m_b) E Z_a Z_b-\ell(Z_a Z_b)
                           +O(\theta^4/g(r)).
$$
将一般 $S$ 的分式保留到三次，再扣去各二胞项，得到
$$
 \sum_{a\in S}m_a-Q_S
    =\sum_{a<b\in S} D_{ab}+
     \sum_{a<b<d\in S}
         \left[\sum_{\rm cyc}m_a E Z_b Z_d
                              -\ell(Z_a Z_b Z_d)\right]
                      +O(\theta^4/g(r)).
$$
各三胞项中的 $Z_a$ 改成上式奇投影，误差 $o(\theta^3/g(r))$。然后去掉投影，方括号正是 $\iiint\rho\,d\mu_a d\mu_b d\mu_d$ 加该误差。最后用全体的损失减掉两组各自的损失。剩下的二胞项全是跨组，按[两团相对合并][merge]，每一项为
$$
        m_a m_b(m_a+m_b)G(i_a,i_b)
                     (1+O((\delta/\eta)^\gamma)).
$$
对跨两胞且有一枚胞重复的三标，$\rho$ 也是 $2G(i_a,i_b)(1+O((\delta/\eta)^\gamma))$，重复站时取精确式。合并得到 (1)。

[merge]: ../../20261211-tangent-uniqueness/defect/merge.md
