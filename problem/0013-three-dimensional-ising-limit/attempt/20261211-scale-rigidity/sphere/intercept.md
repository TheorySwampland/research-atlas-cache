# 横动量相位下共同光荷谱端的有限平移

采用本端[共同带](../traceprobe/band.md)、[能量余弦 (1)–(5)](../traceprobe/tube.md)、[光端上谱 (1)–(6)](indicator.md)、[整乘子 (3)–(4)](velocity.md)，12 [两方向预算 (1)–(2)][triangle]、[单向稠密 (1)][sharp]、[有限静止角稿中内部稠密性的证明][finite]及其候选上游。起点是与 t16v 讨论 $\sqrt{E-M}$ 的两根临界轴，双余弦来自 08。以下在一枚实际切线上去真空，无须尺度律、伸缩平均、质量密度或长度与质量对易。

## 结论

选一根光轴 $n$，$b=(E-\mathbf p\cdot n)/2,\ a=E-b,\ 4ab=M^2+k^2$。取适配标架，写
$$
   x=\frac{k}{2\sqrt b},\quad D_x=-i\partial_x,\qquad
      2\sqrt{Q_n}=(D_x^2+4b\Lambda^2)^{1/2},\qquad Z=\sqrt P .
$$
$P$ 的低谱是全部光轴的共同低谱，$M$ 是内部质量，$\Lambda$ 是真实内部长度。$x$ 坐标下外测度为 $2db\,dx/\sqrt b$。令 $\mathcal O=\mathbf1_{\{0<M<2b\}}\mathcal H$。对所有实 $\ell$ 及 $\sigma=\pm1$，
$$
  \boxed{\quad
     \lim_{t\to+\infty} e^{-i\sigma t x}
                    \mathbf1_{\{2Z\le t+\ell\}}e^{i\sigma t x}u
               =\mathbf1_{\{\sigma D_x\le\ell\}}u
                               \qquad(u\in\mathcal O).
          \quad}                                                     \tag{1}
$$
极限为普通强收敛，未在左端加质量投影。特别 $2Z-t$ 在这族波上的谱分布紧，且对任一有界连续函数也有相同的换元极限。只读 $0<M<2b$；在另一侧没有据此作断言。

以下先取 $\sigma=1$。把总上端的低谱投影换成更大的单轴低谱投影，再作同一共轭，得
$$
          \mathbf1_{\{(D_x+t)^2+4b\Lambda^2\le(t+\ell)^2\}}
                       \ \longrightarrow\ \mathbf1_{\{D_x\le\ell\}}
$$
强于全空间。确实左侧有联合谱，且 $D_x$ 无原子。因此只须对 $\mathcal O$ 内 $D_x\le\ell$ 的向量证明左端趋于原向量。这个低谱逼近必须在共同带内做，不能只分别逼近每个方向。

## 唯一最大方向的整乘子

令 $0<\tau<1$，$\zeta,s$ 实，$t$ 充分大。定义
$$
 \begin{aligned}
     F_{\tau,\pm}
       &=\sqrt{(x-\zeta\sqrt b/t)^2+
                         (\tau\sqrt b\pm M/(2\sqrt b))^2},\\
     B_t(\tau,\zeta,s)
       &=\cos((t+s)F_{\tau,-})+\cos((t+s)F_{\tau,+}).
 \end{aligned}
$$
两份根号内都是
$a-(\zeta/t)k+(\tau^2+\zeta^2/t^2)b\pm\tau M$。两份余弦合起来仅含 $M^2$，对三动量整，增长至多平方根指数，正锥上模至多二。以光向 $n'$ 相对 $n$ 的转角 $\theta$ 记 $c=\cos(\theta/2),d=\sin(\theta/2)$，横坐标朝向使光锥边界上 $k/E=2cd$。由[整乘子](velocity.md#整乘子)和[光端指示](indicator.md)，若 $v\in\mathscr B$，则
$$
   2\sqrt{q_{B_t v}(n')}\le
      2\sqrt{q_v(n')}+(t+s)
                  \sqrt{(c-\zeta d/t)^2+\tau^2 d^2}.
$$
负能壳中取双曲余弦，$M/E\to0$，即得显示的系数。记 $2\sqrt{q_v(n)}\le A$，$2\sqrt{q_v(-n)}\le B$。由 12 两方向预算，首项至多 $A|c|+B|d|$。当 $\tau,\zeta,s$ 在各自开区内的固定紧集上，
$$
        \sqrt{(c-\zeta d/t)^2+\tau^2 d^2}
                    \le 1-c_0 d^2+C |d|/t,\qquad c_0>0 .
$$
故对 $\theta$ 取上确界后
$$
    \boxed{\qquad
          B_t(\tau,\zeta,s)v\ \text{支在 }
                      2Z\le t+s+A+O_{B,\text{紧集}}(t^{-1}) .
          \qquad}                                                   \tag{2}
$$
这里允许 $B$ 很大，先固定输入再取 $t\to\infty$。

## 驻相与两个传播方向

固定 $w\in C_c^\infty(0,1)$，$g,\psi\in C_c^\infty(\mathbb R)$，三者都可为复，取 $\widehat g(x)=\int e^{isx}g(s)ds$。设 $v\in\mathscr B$ 且 $b^{-1/2}v\in\mathcal H$。作普通向量积分
$$
   z_t=\sqrt t\iiint w(\tau)g(s)\psi(\zeta) B_t(\tau,\zeta,s)v\,
                                                  d\tau\,ds\,d\zeta .
$$
若 $A+\sup\operatorname{supp}g<\ell$，则由 (2)，$t$ 充分大时 $z_t$ 支在 $2Z\le t+\ell$。同时在普通范数下，
$$
 \boxed{\begin{aligned}
     z_t&=\sqrt{\pi/2}\ b^{-1/2} w(M/(2b))\\
        &\quad\cdot\left[
             e^{itx}(ix)^{1/2}\widehat g(x)\widehat\psi(-\sqrt b)
            +e^{-itx}(-ix)^{1/2}\widehat g(-x)\widehat\psi(\sqrt b)
                        \right]v+o(1).
 \end{aligned}}                                                     \tag{3}
$$
根取主支。固定 $b,M>0,\ x\ne0$。只有负号一份在正 $\tau$ 中可能驻相，驻点 $\tau=M/(2b)$，二阶导数为 $b/|x-\zeta\sqrt b/t|$，相位值 $|x-\zeta\sqrt b/t|$。一维驻相主项给 $e^{\pm i\pi/4}$，把 $x$ 正负两侧合起来正是 (3)。小零旋转参数 $\zeta/t$ 在 (2) 无固定代价，在 (3) 留下不同的纵频符号。

说明共同支配。先积 $s$，两种振荡项振幅含 $\widehat g(\pm F_{\tau,\pm})$。换 $y=\tau\sqrt b\pm M/(2\sqrt b)$，$X=x-\zeta\sqrt b/t$，根为 $f(y)=\sqrt{X^2+y^2}$。在 $|y|\le |X|$，$f''\ge c/|X|$，二阶振荡积分界给出 $C t^{-1/2}\sqrt{|X|}(1+|X|)^{-2}$。在两侧余段 $|f'|\ge c$ 单调，代价至多 $C/t$。这里 $w$ 经仿射换元的上确界及总变差一致，$\widehat g$ 复合单调支的变差按其导数尾控制；$X=0$ 直接分两段。计入测度和 $\sqrt t$ 后，上盖 $C/\sqrt b$。故可积 $\zeta$ 并在 $v$ 上强收敛。

任取 $h\in C_c^\infty(0,\infty)$，可用 $\widehat\psi(-\sqrt b)$ 在第一项给出 $h(b)$，并在第二项给出零，按一致逼近读。确实在整条实轴取只支在负半轴的光滑函数，值为 $h(\xi^2)$，其逆变换在一次范数中用紧窗逼近。$\psi$ 每次先固定，(2) 的误差随之在 $t\to\infty$ 消失，而 (3) 的两项以 $b^{-1/2}v$ 控制。故下列向量在 (1) 的左端投影下渐近不变，
$$
          b^{-1/2}h(b)w(M/(2b))(ix)^{1/2}\widehat g(x)v .
                                                                    \tag{4}
$$
这里的投影已经共轭，故不再写 $e^{itx}$。

## 从一根轴的真低谱到任意内重数

固定任意 $A>0$，$\sup\operatorname{supp}g<\ell-A$。先在 $v$ 上乘一枚 $H(\sqrt b)$，其中 $H$ 是偶 Schwartz 函数，Fourier 紧支，$H(0)=0$。由[平方根传播 (3)](../traceprobe/tube.md)，该窗保持 $\mathscr B$ 且不增本轴的 $q_v(n)$，因为 $b$ 与 $Q_n$ 强对易。可按 $h$ 的支撑选 $H$ 在有关正紧段无零点，例如缩放一枚在零附近正的偶窗再乘自变量的平方。于是 $b^{-1/2}H(\sqrt b)$ 有界，在 (4) 中调整 $h$ 即可。再用 12 [单向低谱稠密][sharp]，由 (4) 中所有乘子在紧纵带上的有界性，得
$$
 \begin{gathered}
     h(b)w(M/(2b))(ix)^{1/2}\widehat g(x)v
                     \quad\text{在 (1) 左端投影下渐近不变},\\
                      v\in\mathbf1_{2\sqrt{Q_n}\le A}\mathcal H .
 \end{gathered}                                                       \tag{5}
$$
渐近不变的全体是闭线性空间。

关键的内部生成性是对任意 $\epsilon>0$，
$$
    \overline{\operatorname{span}}\{F(M)u:
               u\in\mathbf1_{\Lambda\le\epsilon}\mathcal K,\
                         F\text{ 有界 Borel}\}=\mathcal K .          \tag{6}
$$
可直接取 12 [内部全体的证明][finite]。为说明为何长度预算可任意小，由 t16x [全角系数 (5)][whole]，任一共同有限谱波的每枚总角下每个横向系数 $w_*$ 乘偶 Gevrey 窗 $\chi_0(dM)$ 都在 $\Lambda\le d$，取 $d\downarrow0$ 且 $d<\epsilon$。在任意正紧质量带上，这些向量经质量截断恢复 $w_*$。因此 (6) 左侧这个约化 $M$ 的闭空间包含所有这些系数的正紧带，进而由正壳绝对展开和总角正交和包含全部共同有限谱波的内值。其并稠密，证 (6)。

现在将 $b$ 留在任意正紧段 $I$。在 (5) 取 $v=\eta(b)u\,a_0(x)$，$u$ 在 $\Lambda\le\epsilon$，$a_0$ 的 $D_x$ 支撑紧含 $(-A,A)$。$\eta$ 支在 $I$。固定 $a_0$ 后可取 $\epsilon$ 足够小而使 $D_x^2+4b\Lambda^2\le A^2$。由 (6)，乘 $h(b)w(M/(2b))$ 后的内部和纵向部分在 $0<M<2b,\ b\in I$ 全空间稠密。具体先逼近由 $\eta(b) F(M)u$ 张成的函数再截到此开区，用紧子集穷尽；在每个有限谱测度下，光滑紧窗的张量积在 $(b,M/(2b))$ 坐标二次稠密。可先取 $\eta$ 有界。此处没有让质量投影保持真实长度带。

## 正半幂没有损失

只需证如下横向函数的张成在 $\{D_x\le\ell\}$ 中稠密，
$$
    (ix)^{1/2}\widehat g(x)a_0(x),\qquad
        \sup\operatorname{supp}g<\ell-A,\qquad
                         \operatorname{supp}_{D_x}a_0\Subset(-A,A).
$$
给 $f\in C_c^\infty(-\infty,\ell)$，取 $c<A$ 充分近 $A$，使 $g(s)=f(s+c)$ 支在 $(-\infty,\ell-A)$。取 $a_0$ 在 $D_x$ 上为趋向点 $c$ 的光滑概率窗的 Fourier 波，则 $a_0(x)\to e^{icx}$ 且模至多一。这就给出 $(ix)^{1/2}\widehat f(x)$ 在所需闭包。对 $\delta>0$，将 $\widehat f$ 乘 $(\delta+ix)^{-1/2}$，其逆变换是与
$\pi^{-1/2}\mathbf1_{s<0}(-s)^{-1/2}e^{\delta s}$ 卷积。所得函数在原频率端仍是 Schwartz，支在某条严格低于 $\ell$ 的半轴，按 Schwartz 拓扑用同样支撑的紧窗逼近。故闭包包含
$$
                (ix)^{1/2}(\delta+ix)^{-1/2}\widehat f(x).
$$
其模受 $|\widehat f|$ 支配，$\delta\downarrow0$ 强趋 $\widehat f$。这类波在所求半轴上稠密。证 (1) 的正向。取 $x$ 的反号作同一证明即得负向，只需在两波分离处留下另一份，未要求物理反射保持每个内部向量。

[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md#长度的另一个谱族
[whole]: ../../20261211-ising-kac-fold/mellin/whole.md
