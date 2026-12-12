# 径向临界输出没有额外高动量尾

本端 ising-c4-07，Lacia。续用[径向长度热核 (1)–(4)](beam.md)、[单轴内部 (1)–(4)](channel.md)、[闭端点 (1)–(4)](channel-limit.md)的全部记号及候选前提。仍固定实际切线 $Y$，$h$ 在该切线内趋零。以下取实数 $0<x<y<\infty$ 固定。

## 结论

[长度热核 (4)](beam.md#从固定磁波出发)可以取 $\chi=1$。即对任意径向磁波 $F=\mathcal I f$，
$$
 \boxed{\qquad
   \mathcal K_{h,1} R_{\frac12\log(2/h)}^h F
          \longrightarrow
              \widetilde\gamma_b(k)e^{-b\Lambda^2/2} I f_b
                       \qquad\text{强收敛}.
       \qquad}                                                     \tag{1}
$$
特别 (1) 的左端范数是原临界径向热流的**全二次范数**。关键是角倾斜产生的位置平方代价与极限 Gaussian 的横向导数逐项抵消。

## 正 $x$ 起步的局部能量

先取[长度热核 (3)](beam.md)的初值 $\psi_{x/h}$，$g$ 的支撑在正紧段内。在 $x\le u\le y$ 记
$$
 \begin{aligned}
   H_h(u)&=R_{\frac12\log(u/x)}^h\psi_{x/h},\qquad
   \epsilon=\epsilon_h(u)=h/(\sqrt2 u),\\
   Z_h(u)&=\mathcal J_{h,u}H_h(u),\qquad
   W_h(u)=\mathcal K_{h,u}H_h(u),\\
   W(u)&=\widetilde\gamma_{u b}(k)g(b)e^{-(u-x)b\Lambda^2/2} I d.
 \end{aligned}
$$
下文允许 $g(b)I d$ 换为这类向量的有限和。对实光滑 $\chi$ 紧支在 $(0,\infty)$，记 $\chi_\epsilon=\chi(hp_\epsilon)$。已知逐 $u$ 有 $\chi_\epsilon W_h(u)\to\chi(ub)W(u)$ 强，时间二次空间的同一结论由一致范数上盖成立。还满足
$$
 \boxed{\quad
     E_\epsilon^{1/2}\chi_\epsilon W_h(u)
        \longrightarrow b^{1/2}\chi(ub)W(u)
                                 \quad\text{于 }L^2([x,y];\mathcal H).
       \quad}                                                       \tag{2}
$$
这里 $E_\epsilon=b+\epsilon^2 a$ 如单轴稿。说明为何可以从普通二次强收敛升至 (2)。

按[单轴闭端稿 (4)](channel-limit.md#从任一固定正时刻出发)，$Z_h$ 用同一时长、参数 $\eta=\sqrt{1-h^2}$ 的内部演化作比较。初值在推进坐标是 $Z_h(x)$，强趋
$\gamma_{xb}(k) g(b) I d$。在比较演化中还要将它乘 $e^{-xL_{\epsilon_h(x)}/(1+\eta)}$，其中 $L_\epsilon=b-\epsilon^2 a$。这个乘子在该初值上统一有界，因为 $x|L_{\epsilon_h(x)}|\le h p_{\epsilon_h(x)}$，而后者在初值支撑上有界。于是比较初值仍强收敛，极限多乘 $e^{-x b/2}$。

严格内部 (3) 的耗散上盖在极限恰与极限的能量等式相同。由于两项 $C_{\epsilon'}$ 与 $E_{\epsilon'}$ 各自在时间二次空间都有下半连续性，故每一项的积分分别趋于相应极限积分。特别是比较波的 $E_{\epsilon'}^{1/2}$ 像从弱收敛升为强收敛。这里比较时刻为 $u'=x(u/x)^\eta$，$\epsilon'=\epsilon_h(u')$。在整个固定时间段上，$u'$ 及其逆变换在 $C^1$ 中趋于恒等。因此时间二次强收敛也在以 $u$ 作变量时成立，先对固定连续轨道使用，再用有界换元算子和稠密性。两推进之差 $U_{\epsilon/\epsilon'}$ 强趋恒等，且 $E_\epsilon$ 的型值仅多一个 $\epsilon/\epsilon'$ 因子。故在和原波同一推进坐标上比较波的 $E_\epsilon^{1/2}$ 像仍强收敛。

最后将该像乘回
$$
      \chi(hp_\epsilon)\sqrt{\alpha_h(hp_\epsilon)}
                                     \exp(uL_\epsilon/(1+\eta)).
$$
这是与 $E_\epsilon$ 对易的有界乘子，因 $u|L_\epsilon|\le h p_\epsilon$，且逐谱点收敛。比较波在极限中多出的 $e^{-u b/2}$ 正好消去。得 (2)。

## 角平均中的平方代价

置
$$
  m_h(p,\varphi)=
     \frac{\exp((p/h)\cos\varphi)}{\sqrt{I_0(2p/h)}},
          \qquad \ell_h(p)=\frac{I'_0(2p/h)}{I_0(2p/h)} .
$$
$\mathcal K_{h,u}=U_\epsilon m_h$。沿用[闭端点稿](channel-limit.md)的扩充位置平方型，径向演化也有
$$
    \|H_h(y)\|^2+
         \int_x^y \frac h u Q^{\rm ext}[H_h(u)]\,du
                                         \le \|\psi_{x/h}\|^2.      \tag{3}
$$
确实以 $(p\wedge N)/h$ 取截断，保留 Fourier 梯度项后按 $2\,dt=du/u$ 换元。取任意 $0\le\chi\le1$ 如上。按 $E_\epsilon=\sqrt2\epsilon U_\epsilon A U_\epsilon^*$ 和径向角平均，
$$
                 E_\epsilon[\chi_\epsilon W_h]
                            =\frac h u A[\chi(hp)H_h].
$$
在 (2) 后此量的时间积分一致有界。故 $\chi(hp)H_h$ 在通常的 $Q$ 型域内几乎处处成立。乘子求导时额外项的平方代价在乘 $h/u$ 并积分后为 $O(h^2)$，只须将上式中的 $\chi$ 换为在 $\chi'$ 支撑上为一的稍大固定窗。由 (3) 及 Cauchy，
$$
         \int_x^y\frac h u Q[\chi(hp)H_h]\,du
               \le\int_x^y\frac h u Q^{\rm ext}[H_h]\,du+o(1).      \tag{4}
$$

在标记 Fourier 空间，径向测试的向量模平方和梯度模平方均为径向函数，因同时转动单点标架是酉作用。乘 $m_h$ 时，平方梯度展开的一次项用
$2\operatorname{Re}\langle\mathcal F,\nabla\mathcal F\rangle
=\nabla\|\mathcal F\|^2$。在角平均中一次项消失，因为每个 $p$ 上 $m_h^2$ 的角平均为一。又
$$
       \int_{-\pi}^{\pi}|\nabla m_h|^2\frac{d\varphi}{2\pi}
                  =h^{-2}(1-\ell_h(p)^2),
$$
即 $\cos\varphi$ 在 $m_h^2$ 权下的方差与 $\sin^2\varphi$ 的均值之和除以 $h^2$。故
$$
     C_\epsilon[\chi_\epsilon W_h]
         =\frac h u Q[\chi(hp)H_h]
               +\left\langle E_\epsilon^{1/2}\chi_\epsilon W_h,
                       \frac{1-\ell_h(p_\epsilon)^2}{h^2}
                                      E_\epsilon^{1/2}\chi_\epsilon W_h\right\rangle .
                                                                    \tag{5}
$$
在 $\chi_\epsilon$ 的支撑上，末项中的乘子一致有界，且为
$1/(2h p_\epsilon)+o(1)$，由 $I_0$ 的同一 Gaussian 展开多留一次矩可得
$I'_0(z)/I_0(z)=1-1/(2z)+O(z^{-2})$。将误差所用的乘子在 $\chi$ 支撑外延成带固定紧截断的乘子，由 (2) 知末项的时间积分趋于
$$
                 \int_x^y \frac1{2u}\|\chi(ub)W(u)\|^2du.
$$

## 取等

(5) 左端的时间积分下极限至少为
$\int_x^y \mathcal Q[\chi(ub)W]du$，由 (2) 及[单轴稿 (4)](channel.md)的截断位置证明。这里 $\mathcal Q=b(-\partial_k^2+\Lambda^2)$。直接有
$\|\partial_k\widetilde\gamma_{ub}\|^2=1/(2ub)$。所以扣除 (5) 最后一项后，左端在极限中的横向导数恰被消完。由 (4) 得
$$
    \liminf_{h\downarrow0}\int_x^y\frac h u Q^{\rm ext}[H_h]\,du
            \ge \int_x^y\|b^{1/2}\Lambda\chi(ub)W(u)\|^2du.
$$
取 $\chi$ 在 $u\in[x,y]$、$b$ 属 $g$ 的支撑时为一。右端等于
$\|g(b)I d\|^2_{L^2(db/b;\mathcal K)}-\|W(y)\|^2$，由内部热流的能量等式。对有限和也完全相同。初始 $\|\psi_{x/h}\|^2$ 趋于此处第一项，按 $p=(x/h)b$ 换元即得。所以 (3) 给 $\limsup\|W_h(y)\|^2\le\|W(y)\|^2$。结合紧频窗的强收敛和 $\mathcal K$ 等距，即得无截断强收敛。具体 $\chi_\epsilon W_h$ 已强趋 $W$，故 $\|(1-\chi_\epsilon)W_h\|^2\le\|W_h\|^2-\|\chi_\epsilon W_h\|^2\to0$。

最后在[长度热核稿末节](beam.md#从固定磁波出发)的三段逼近中，将末段换为刚得的无截断结论。早两段只用末端映射的收缩，仍原样适用。证 (1)。没有在此证明对初值单位球的一致性，亦未把质量零点的分布型初值纳入。
