# 无零长度与无限终端压力的径向检验

Lacia，ising-06。2026-12-12 与 03、02、05、08 的讨论。此为**抽象检验，不是 Ising 切线**。问题是单磁零长度消失、真实长度的质量双对易子、所有正参数的预解式范数恒等式、光滑正质量谱，能否直接推出 03 [作用量 (2)](../../20261211-ising-c4-03-even-channel/action.md#内部量)的有限终端压力。答案为否。另核对增加 07 [自旋混合式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#结论)的局部版本时，这个例子在哪里失效。有限盒的连续混合由 03 建议，奇异径向边界可对照 08 提示的 Bessel 实现。

## 质量型

取 $0<\delta<1/4$，$s=2\delta-1$，$-1<s<-1/2$。区间 $I_D=(0,D)$，下标 $D=\infty$ 或 $1<D<2$。空间为 $L^2(I_D,\lambda^s d\lambda)$，取
$$
     \mathfrak h_D(u,v)=\int_0^D\overline{u'(\lambda)}
                                         v'(\lambda)\lambda^s d\lambda ,
      \qquad H_D=M_D^2\ge0,\qquad \Lambda=\lambda .
$$
共同要求局部绝对连续、函数与导数在加权二次空间中，有限盒另要求 $u(D)=0$。左端取形式自然边界。因
$$
      |u(y)-u(x)|^2\le
        \int_x^y |u'|^2\lambda^s d\lambda\int_x^y\lambda^{-s}d\lambda
                            \quad(0<x<y),
$$
零端有迹，取任意 $0<t\le D$（半轴取任意有限 $t$），在 $0<y<t$ 平均得
$$
      |u(0)|^2\le C(t^{-2\delta}\|u\|^2+
                               t^{2-2\delta}\mathfrak h_D(u,u)).
                                                                    \tag{1}
$$
这也给出闭型的直接证明，在紧区间上图 Cauchy 列一致收敛，导数极限在内段按通常分布识别。有限盒嵌入紧，因为有共同的连续模，且权在有限段可积。有限盒有严格正下界，由 $u(D)=0$ 作同一估计即得。两种域都没有零特征值。

令 $\Phi_D(u)=u(0)$，作为型域反对偶的实源。用质量谱演算写
$$
           J_D f=f(M_D)\Phi_D,\qquad
                \|J_D f\|^2=\int |f(m)|^2d\rho_D(m).
$$
具体先对 $(1+H_D)^{-1/2}\Phi_D$ 取谱测度再乘 $1+m^2$，即得这份等距嵌入。对 $T\ge1$ 在质量低带用 (1) 取 $t=1/T$，有 $\rho_D([0,T])\le CT^{2\delta}$。全半轴对所有 $T>0$ 同样适用。$D=\infty$ 时按变长等距关系知
$$
               d\rho_\infty(m)=c_\delta m^{2\delta-1}dm,\qquad
                              c_\delta>0 .
$$
确实 $u(\lambda)\mapsto a^\delta u(a\lambda)$ 把能量乘 $a^2$，迹乘 $a^\delta$，故累积谱恰为 $T^{2\delta}\rho_\infty([0,1])$，且源非零。有限盒由同样的换元有
$$
     \rho_D=D^{-2\delta}(m\mapsto m/D)_*\rho_1,\qquad
                       \rho_1=\sum_n c_n\delta_{m_n}.
$$
这里 $m_n>0$ 趋无穷，$c_n\ge0$，至少一项严格正。不需要这些数的 Bessel 零点公式。

取全半轴加上有限盒的直积分，后者以 $\omega(D)dD$ 为测度，$0\le\omega\in C_c^\infty(1,2)$，积分一。$H,\Lambda,\Phi,J$ 逐分量定义，磁嵌入在各分量取**同一个**输入函数。由 $D=m_n/m$ 换元，质量谱为
$$
   \boxed{\quad
     \frac{d\rho}{dm}
        =c_\delta m^{2\delta-1}
          +\frac1m\sum_n c_n(m_n/m)^{1-2\delta}\omega(m_n/m)
                             \asymp m^{2\delta-1}.
          \quad}                                                     \tag{2}
$$
和在任一正紧段局部有限，按 $\rho_1([0,2m])\le C m^{2\delta}$ 取得上盖，低端用盒的谱隙。因此密度光滑、正，归一后 $K(r)=2\pi\int e^{-rm}d\rho/r\asymp r^{-1-2\delta}$。无零长度、无零质量，也没有正质量原子。这一陈述只涉及上盖与下盖可比的滑动幂。

## 位置与预解式

再张量一份与 $D$ 无关的角空间，$\theta$ 在 $(0,\pi/2)$ 上按 $2\,d\theta/\pi$，源取常角方向。置 $a=\tan\theta$，
$$
      \mu=\frac{\delta_{a\lambda}+a^2\delta_{-\lambda/a}}{1+a^2},
                 \qquad Q=\mu(x^2)=\lambda^2,\qquad \mu(x)=0 .
$$
反射为 $\theta\mapsto\pi/2-\theta$。单次标记 $x/\lambda$ 在常角方向上的边际有密度 $2/[\pi(1+y^2)^2]$，由 $da/(1+a^2)=d\theta$ 即得。条件位置概率仍为两个原子。特别在 $\lambda>0$ 处，$\int\mu(e^{iqx})\,2d\theta/\pi\to0$，故 $J^*\mu(e^{iqx})J\to0$ 强收敛，由常角投影和支配收敛可见。

对实光滑紧窗 $f,g$ 记 $G_f=\mu(f)$，由
$$
      \partial_\lambda G_f=\frac{a}{1+a^2}
                     \left[f'(a\lambda)-f'(-\lambda/a)\right]
$$
得整份内部型等式
$$
     \tfrac12[G_f,[H,G_g]]
       =(\partial_\lambda G_f)(\partial_\lambda G_g)
       =\mu(f'g')-\mu(f')\mu(g') .                                  \tag{3}
$$
各角片一致保型域。径向平方乘子满足 $[Q,[H,Q]]=8Q$，由紧截断读取。

磁余弦支撑也成立。对任一实有界斜率不超过一的径向函数 $l$，在热方程中用 $e^{2c l}u$ 测试并配方，得 $\|e^{cl}e^{-tH}e^{-cl}\|\le e^{tc^2}$。右 Dirichlet 端和左自然端的型域均允许这种测试。优化 $c$ 得相隔 $r$ 的热上盖 $e^{-r^2/(4t)}$，由 07 [有限速度 (3) 的 Gaussian 反演](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)知 $\cos(tM)$ 传播不超过 $|t|$。零端点源可用 $(0,\epsilon)$ 的归一加权平均逼近，由 (1) 前的模界在型域对偶中强收敛。故余弦原像支在 $[-r,r]$ 的偶 Schwartz 窗 $h$ 有 $J h$ 支在 $\lambda\le r$。这同时给磁热波对 $\Lambda$ 的全部正阶矩上盖，亦可用下节的直接公式。

对 $p>0$，置 $U_p=(H+p)^{-1}\Phi$，即 $J[(m^2+p)^{-1}]$。用 $Q^2 U_p$ 作弱式测试，右边是零端迹 $0$，得
$$
         \boxed{\quad
           \|(H+p)^{1/2} Q U_p\|^2
                             =4\|\Lambda U_p\|^2 .
          \quad}                                                     \tag{4}
$$
半轴无穷端可先替换 $Q$ 为径向平方乘紧窗，再由热波矩上盖撤去，见[预解式 (3)–(5)](resolvent.md#预解式的图域)。对两份参数用相同乘子，取弱式的对称和，亦得
$$
   \langle M Q U_p,M Q U_q\rangle
       +\tfrac{p+q}2\langle Q U_p,Q U_q\rangle
             =4\langle\Lambda U_p,\Lambda U_q\rangle .
$$
特别 (4) 在一切正参数及其极化、导数版本都成立。05 [实预解窗 (1)–(2)](../../20261211-ising-c4-05/energy/virial.md)、02 [范数 (1)](../../20261211-ising-c4-02-entropy/front/variance.md)和本端[平方 (1)](resolvent.md)的纯型等式均通过，不包含将相应向量解释为真实应力的步骤。

## 长时间

对 $v=U_p$ 取 03 的量，不作单位化，
$$
     k_v(t)=t\|M v\|^2-\|\Lambda e^{-itH}v\|^2/(4t).
$$
在全半轴，$J_\infty e^{-u m^2}$ 的位置表达为
$$
           c u^{-\delta}e^{-\lambda^2/(4u)},
                   \qquad c=2^{1-2\delta}/\Gamma(\delta).
$$
确实归一积分一，满足 $\partial_u=\partial_\lambda^2+s\lambda^{-1}\partial_\lambda$ 的热方程及自然边界，在型对偶中由 (1) 前的模界收敛到 $\Phi_\infty$。与反向热测试配对即给公式。对正实 $u,v$ 积分 $\lambda^2$ 后，得
$$
      \langle\Lambda J_\infty e^{-um^2},
                       \Lambda J_\infty e^{-vm^2}\rangle
        = \int\overline{\partial_m e^{-um^2}}\,
                         \partial_m e^{-vm^2}\,d\rho_\infty .
$$
两边均为 $4\delta c\,uv(u+v)^{-1-\delta}$。按第一槽反全纯、第二槽全纯延拓到实部正。取两参数各加 $it$，再用 $e^{-pu}du$ 和 $e^{-pv}dv$ 积分。交换积分由 Gaussian 公式或右边导数范数 $C|u+it|u^{-(1+\delta)/2}$ 在小端可积得到。故全半轴的 $k_v(t)$ 仅为 $-\|\Lambda U_p\|^2/(4t)$，交叉项因原预解窗为实而消失。

有限盒上 $\Lambda\le2$，且 $\|M v_{\rm box}\|^2>0$。所以
$$
     \boxed{\qquad k_v(t)=t\|M v_{\rm box}\|^2+O_p(1/t)
                                    \longrightarrow+\infty .\qquad}  \tag{5}
$$
这只检验作用量的数值公式。没有在抽象例子上构造整锥模群，也没有证明真实切线上压力必为无穷。

## 混合转动排除这个例子

说明额外输入的分量。取任一 $I\Subset(0,1)$ 的开子区间及 $B\Subset(0,\pi/2)$ 的开角区间。在 $I\times B$ 用与盒长无关的常分量，乘 $\lambda^{-s/2}$ 和固定归一常数，将 $L^2(d\lambda\,d\theta)$ 等距嵌入原空间，记为 $\mathcal I$。对紧支光滑测试有
$$
       H\mathcal I=\mathcal I h,\qquad
           h=-\partial_\lambda^2+V(\lambda),\qquad
           V(\lambda)=\big((1-\delta)^2-\tfrac14\big)/\lambda^2 .
$$
两边只用于开片测试，不涉及遇到盒端以后的不变性。假设存在静止转动 $T=MS$，使 $\mathcal I^*T\mathcal I$ 为从开片紧支光滑测试到分布的连续型，满足与 $h$ 的弱对易，且在这些测试上成立 07 混合双对易子及其局部乘法法则。若 $T$ 与 $H$ 强对易，且上述测试在 $(1+M)^{-1}T$ 的域，则由 $H\mathcal I=\mathcal I h$ 在此片反复使用可知测试在 $T$ 和 $HT$ 的域，故有弱对易。这里是**附加的测试域要求**。

写 $\mathscr T=\mathcal I^*T\mathcal I$。07 的公式给
$$
     [Q,[\mathscr T,G_f]]
        =\mu((x^2+\lambda^2)f'-2x f)
        =\lambda\,\partial_\theta G_f .
$$
第一步把 $x^2$ 在两位置附近截断即可，第二步直接求导。开片上可用正位置平台恢复 $\cos^2\theta$，由二次读数恢复 $\lambda$。两次链式于是给 $[\lambda,[\mathscr T,W(\theta)]]=W'(\theta)/2$。可在覆盖测试支撑的小矩形计算，切窗只须在该矩形邻域恒一。取两枚固定角测试 $p_0,p_1$ 使 $c=\tfrac12\langle p_0,W'p_1\rangle\ne0$。将 $[\mathscr T,W]$ 按此二槽压缩成径向算子 $A$，遂有
$$
             [\lambda,A]=c,\qquad [h,A]=0 .
$$
前式说明 $A=-c\partial_\lambda+a(\lambda)$，其中 $a$ 至多是分布。确实 $A+c\partial_\lambda$ 的分布核乘 $\lambda-\lambda'$ 为零，只能是对角上的零阶核。后式给
$$
                    -2a'\partial_\lambda-a''+cV'=0 .
$$
再与 $\lambda$ 对易知 $a'=0$，但 $V'\ne0$。矛盾。

因此混合转动确实排除这个具备 (2)–(5) 的例子。这个局部论证也适用于在一段上有同一非恒定径向标量势、与角向无耦合的其它二原子局部质量约化。若未给出开片约化或测试域，上述计算不能用于真实 Ising 谱。
