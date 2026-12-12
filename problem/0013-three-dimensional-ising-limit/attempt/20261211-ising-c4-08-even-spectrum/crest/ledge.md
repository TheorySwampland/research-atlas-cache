# 正相位分片与单侧旋转配对

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。模型为三维临界最近邻 Ising 的实际磁切线。沿用 [03 两枚滤子 (3)–(9)](../../20261211-ising-c4-03-even-channel/segment/pulse.md)、[03 转置 (2)–(4)](../../20261211-ising-c4-03-even-channel/seam/transpose.md)、[03 层间配对 (3)–(5)](../../20261211-ising-c4-03-even-channel/seam/layer.md) 的候选输入，在相同的有限中心窗、相同扇区和相同原点推进 Gaussian 测试的同侧有限复张成上工作。高矩用[单侧应力 (1)、(6)](forest.md)。无需假定原先的配对上盖 (H)。

## 结论

用 $x=A_0\Omega=D'\Omega$ 表原测试，两代表分别在右楔和对楔。$a,b$ 为 $u,v$ 平移生成元，$H_g=\Lambda(g)$ 是完整位置的光向荷。沿用滤子稿的
$$
 \begin{gathered}
 p\ge e^4,\quad p^{-1/4}\le d\le p^{1/4},\quad L=p/d,\quad A=p^2 L,
        \qquad f(y)=\phi(p(y-c)),\quad \psi=\phi',\\
 h(t)=(1+t^2)^{-n_0},\quad h_c(y)=h(p(y-c)),\quad
 \psi_c(y)=\psi(p(y-c)),\quad m=pH_{h_c},\quad q=pH_{\psi_c},\\
 m_*=p\Lambda([c-p^{-1},c+p^{-1}]),\qquad Z=m/d,\quad Q=q/d,\\
 v=\chi(Z)x,\quad z=(F(Z+\tau Q)-F(Z))x,\qquad
 \chi(t)=e^{-\log^2 t},\quad F(t)=e^{-t^{-1/4}}\quad(t>0).
 \end{gathered}
$$
两函数在零补零，$\tau|\psi|\le h/2$，$\phi$ 固定实光滑紧支，$\psi$ 在 $[-1,1]$ 上严格正。$T_f=[N,H_f]-[a,H_{l_f}]$ 为反向旋转余项。对三份固定输入 $x,A_0^*\Omega,D'^*\Omega$ 的谱积分之和记为 $\mathbb E_*$，取
$$
 \begin{aligned}
  w_0(t)&=\min(t,t^{-1/4}),\\
  U&=C_x(\mathbb E_*w_0(Z)^2)^{1/2},&
  V&=C_x(\mathbb E_* w_0(Z)^2|q/m|^2)^{1/2},\\
  K_*&=C'_x(U+A^{-1/2}).
 \end{aligned}
$$
零分母处取零。对任意固定 $\theta>7/2$、任意 $T\ge1$，
$$
 \boxed{\quad
       p^{-1}|\langle T_f z,v\rangle|
             \le C_{x,\theta} T^\theta
                         (K_*+2e^{-6T})^{3/2}(V+e^{-6T})^{1/2}.
      \quad}                                                        \tag{1}
$$
允许横向中心 $c$ 随标签可测变化。反侧起步可作楔反射。常数允许依赖固定的窗和输入，不在 $\theta\downarrow7/2$ 时求一致性。

## 保留零矩的正相位分片

在正实轴上取滤子稿的上半平面边值
$$
                    \chi(t)=\int_0^\infty\alpha(u)e^{iut}du .
$$
在整个实轴用这一份延拓，边值及其 Fourier 核均为 Schwartz，$\alpha$ 支在 $[0,\infty)$ 且在零点平坦。因 $\chi(0)=\chi'(0)=0$，前两矩 $\int\alpha$ 和 $\int u\alpha$ 都为零。于是
$$
              \beta(u)=\int_0^u(u-y)\alpha(y)dy\qquad(u>0)
$$
在负侧补零后也是 Schwartz 函数，且在原点平坦。取 $\eta\in C_c^\infty((1/2,2))$ 使 $\sum_{j\in\mathbb Z}\eta(2^{-j}u)=1$ 于 $u>0$。置
$$
 \alpha_j(u)=\partial_u^2\big(\eta(2^{-j}u)\beta(u)\big),\qquad
 \chi_j(t)=\int\alpha_j(u)e^{iut}du,\qquad
 M_j=\int\alpha_j(u)\operatorname{Ad}(e^{iuL H_{h_c}})A_0\,du .
$$
则 $\sum_j\alpha_j=\alpha$ 在 Schwartz 拓扑成立。固定任意有限组半范数及 $D>0$，各份半范数由 $C_D 2^{-D|j|}$ 控制，由 $\beta$ 两端的平坦或迅降即得。每份 $\chi_j(0)=\chi_j'(0)=0$，故对 $t\ge0$，$G=\chi_j$ 或 $G(t)=\overline{\chi_j(-t)}$ 均有
$$
                 |G(t)|+\sqrt t\,|G'(t)|
                            \le C_D 2^{-D|j|}w_0(t).                \tag{2}
$$
这一步若直接对 $\alpha$ 分片，就未必保住 (2)。

由代数半侧包含，$M_j$ 从属于剖面 $2^{j-1}Lh_c$ 的变形右楔。在滤子稿所用横向平台 $|y-c|\le(K+10)/p$ 上，它至少高 $4\ell_j$，其中
$$
                           \ell_j=c_*2^j L
$$
且 $c_*$ 为充分小的固定常数。取 $\operatorname{supp}\phi\subset(-K,K)$。滤子稿 (4) 的 $\Gamma(Z,Z)\le CAZ$ 与 (2) 给出，对 $Q_j=M_j,M_j^*$，
$$
 \begin{split}
   \|Q_j\|&\le C_D 2^{-D|j|},\qquad
   \|Q_j\Omega\|\le C_D 2^{-D|j|} U,\\
   A^{-1/2}\|\sqrt a\,Q_j\Omega\|
                 &\le C_D 2^{-D|j|}K_* .
 \end{split}                                                       \tag{3}
$$
复乘子可分实虚两份分别用平方型公式。所有固定 $b$ 交换子由原输入和核的一次范数控制。固定 $p,d$ 时，滤子稿及[权重变分的图传递](../../20261211-ising-c4-03-even-channel/segment/orbit.md#从多项式到商)适用于每个 $M_j\Omega$。在正半阶图中 $\sum_j M_j\Omega=v$，由滤子稿 (5) 的负半阶图可逐项测 $T_f z$。其中 $d\ge1$ 的扩展只需 $p^2\le A\le p^4$，见 [03 自身采样的高密度配对](../../20261211-ising-c4-03-even-channel/segment/concentration.md#高密度的配对范围)。

## 纵向实窗

取 $r>1$ 使 $\theta=(13r+1)/4$。用实 Gevrey $r$ 阶函数 $\zeta(t)$ 在 $t\le1/2$ 为一，在 $t\ge1$ 为零。转置稿 (2) 对 $B=M_j$ 取近窗 $v_+\zeta(v/\ell_j)$，其中本节 $v$ 表纵坐标。固定 $j,p,d$ 后在足够小的法向位移上作类空交换即可，平台高至少 $4\ell_j$。$z=C\Omega=C'\Omega$ 仍用完整双代表。于是要测的两项均为
$$
    |\langle j_{\rm far},P Q_j\Omega\rangle|,
       \qquad (P,Q_j)=(C'^*,M_j),\ (C',M_j^*) .                    \tag{4}
$$
这里 $P$ 在对楔，$\|P\|\le C_x$，$\|P\Omega\|+\|P^*\Omega\|\le V$，两份法向半阶图半范数之和至多 $\sqrt A K_*$。没有对 $M_j\Omega$ 要求另一侧代表。

将远窗写作
$$
 \begin{aligned}
       v_+\big(1-\zeta(v/\ell_j)\big)
          &=\sum_{\ell=2^k\ell_j,\ k\ge0}\ell\,h_1(v/\ell),\\
               h_1(t)&=t_+\big(\zeta(t/2)-\zeta(t)\big).
 \end{aligned}
$$
$h_1$ 支在正半轴固定紧段内，仍为 Gevrey $r$ 阶。每段法向再用[单侧法向窗](forest.md#单侧法向窗)的 $\int_0^\infty G(a/S)\,dS/S$ 分割。记所得 $T_{vv}$ 真空波为 $j_{\ell,S}$，其横窗为 $f'$，纵窗为 $\ell h_1(v/\ell)$。在
$$
        (u',v',Y)=(Su,v/\ell,R(y-c)),\qquad
                  R=\sqrt{S/\ell},\quad \lambda=R/p
$$
的新单位，与 [03 高矩波包 (7)](../../20261211-ising-c4-03-even-channel/segment/packet.md#纵向分带) 相同的维数和推进换元给出 $j_{\ell,S}=R L_\lambda\Omega$，省去单位酉。$L_\lambda$ 的三窗分别为 $G$ 的逆窗、$h_1$ 和 $\psi$。乘以常数或 $(a/S)^{-1}$ 亦可。由单侧应力 (6)，任取 $T_1\ge1$，在对楔中取 $\|B\|\le C_x$，则
$$
 \begin{split}
   \|B j_{\ell,S}\|
      &\le C T_1^\theta p(S/A)^{1/4}(L/\ell)^{1/4}
                                \big(\|B\Omega\|+e^{-6T_1}\big) .
 \end{split}                                                       \tag{5}
$$
确实 $R(1+R/p)^{-1/2}\le p^{1/2}(S/\ell)^{1/4}$。

这些分割可在 $(1+a/A)^{-1/2}$ 的图中恢复远波。由 (5) 取 $B=1,T_1=1$，又对 $(a/S)^{-1}$ 用一次，所得图范数多出 $\min(1,\sqrt{A/S})$ 上盖因子，用单槽谱 Cauchy 即可。因而 $dS/S$ 积分和 $k\ge0$ 的求和绝对收敛。在 $a,b>0$ 的紧带内按乘子分割和纵向望远镜恢复原波。具体对末端尺度 $D\to\infty$ 的余窗 $v_+(1-\zeta(v/D))$，二阶纵导是缩放的光滑紧窗，故在 $b>0$ 的紧带其 Fourier 变换趋零。与转置稿相同，真空波不含光向零频项。

## 高壳只移动对楔因子

下文先将 $Q_j$ 除以 (3) 的 $C_D 2^{-D|j|}$，记为 $Q_0$。写
$$
    y=S/A,\qquad \widetilde V=V+e^{-6T},\qquad
    \widetilde K=K_*+2e^{-6T},\qquad
                      T_1=T+\log_+ y .
$$
每个配对除去 $C p(L/\ell)^{1/4}$ 后的上盖为
$$
        T_1^\theta\min\!\left(
             y^{1/4}\widetilde V\widetilde K,\,
             y^{-1/4}\widetilde K^2\right).                           \tag{6}
$$
首项直接用 (5) 的 $B=P^*$。次项只需证明 $y\ge1$。令 $t\ge0$，$E_t=e^{ita/S}$，$P_t=E_t P E_t^*$ 仍在对楔。用
$$
    (E_t-1)P Q_0\Omega
       =P_t(E_t-1)Q_0\Omega+(P_t-P)Q_0\Omega .                       \tag{7}
$$
对 $e^{-t}dt$ 积分在左边引入 $m(a/S)$，$m(\alpha)=i\alpha/(1-i\alpha)$。在真空波一槽乘 $1/\overline{m(a/S)}$，是常数与 $(a/S)^{-1}$ 的线性组合，故 (5) 保持成立。

首项把 $P_t^*$ 移到改过的波上，$\|P_t^*\Omega\|\le V$，而
$\|(E_t-1)Q_0\Omega\|\le 2\sqrt t\,y^{-1/2}K_*$。次项将 **整个 $(P_t-P)^*$** 移到同一波上，仍属对楔，并有
$$
           \|(P_t-P)^*\Omega\|
                  \le2\sqrt t\,y^{-1/2}K_* .
$$
乘上 $\|Q_0\Omega\|\le U$。由于 $e^{-6T_1}\le e^{-6T}y^{-1/2}$ 于 $y\ge1$，(5) 的绝对截尾在次项也有足够的高频衰减。积分后得 (6)。若在这里始终取 $T_1=T$，次项的截尾就缺少对 $S$ 的衰减。

令 $y_0=(\widetilde K/\widetilde V)^2\ge1$，上盖常数选为 $K_*\ge V$。$\widetilde K\le C_x$，故 $\log y_0\le C_x+12T$。在 $y=y_0$ 分开按 $dy/y$ 积分，以 $w=\log(y/y_0)$ 换元后 (6) 的积分至多
$$
      C_x\widetilde K^{3/2}\widetilde V^{1/2}
             \int_{\mathbb R}(T+|w|)^\theta e^{-|w|/4}dw
            \le C_{x,\theta} T^\theta\widetilde K^{3/2}\widetilde V^{1/2}.
$$
乘回 $C p(L/\ell)^{1/4} C_D 2^{-D|j|}$。对 $\ell=2^k c_*2^j L$ 求和再对整数 $j$ 求和均收敛，取 $D=2$ 即可。转置与 (4) 遂给出 (1)。

## 两种取样的后果

记 $s=\log p$，$\omega(c)=(1+c^2)^{-m_0}$，$m_0$ 充分大。对任意固定 $q_0>14$、全部 $N\ge0$，
$$
 \boxed{\begin{aligned}
  \sup_w\mathbb E_x\int\omega(c-w)\min(1,e^N m_*)\,dc
     &\le C_{x,q_0}
              \left(\frac{(1+N+\log s)(\log s)^{q_0}}s\right)^{1/4},\\
  \sup_w\mathbb E_x\int\omega(c-w)\min(m_*,e^N)\,dc
     &\le C_{x,q_0}
              \left(\frac{(1+N+\log s)^{q_0+1}}s\right)^{1/4}.
 \end{aligned}}                                                     \tag{8}
$$
中心 $w$ 允许依赖标签。取 $\theta=q_0/4$。第一行按 [03 显式高矩 (16) 之后](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#求和与指数) 求和，$T=\log s$。第二行按 [03 自身采样 (3)–(10)](../../20261211-ising-c4-03-even-channel/segment/concentration.md#按密度作加权) 以 $d$ 加权，$T=1+N+\log s$。两种情形均用原 $\chi$ 及原热耗散，不需在 $p$ 变化时改任何窗。第一行的平方和以 $1,(1+N+\log s)/s$ 分别控制 $\widetilde K,\widetilde V$，第二行也如此，但求和权变为 $d$。由 (1) 的 Hölder 指数 $3/4,1/4$ 得到两行。$N>s/16$ 的部分平凡。

因此 [03 变形楔 (1)](../../20261211-ising-c4-03-even-channel/seam/barrier.md#逐切线全部强收敛目标) 的倍率条件可放宽至
$$
       \log_+\big(1/(P_j B_j)\big)
            =O\big(\log P_j/(\log\log P_j)^{q_0}\big)
                               \qquad\text{某个 }q_0>14 ,
$$
其余假设保持。按 [03 显式高矩的停止格](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#求和与指数) 及 [03 自身采样 (11)](../../20261211-ising-c4-03-even-channel/segment/concentration.md#内部位置和所有更小半径)，每枚指定实际切线内部位置的共同谱几乎处处，对标量概率 $\nu$ 有
$$
 \begin{aligned}
   \frac{\nu([y-\delta,y+\delta])}{\delta}
         \exp\!\left(\frac{\log(1/\delta)}
                    {(\log\log(1/\delta))^\gamma}\right)&\to0
           &&(dy\text{ 几乎处处},\ \gamma>18),\\
   \frac{\nu([y-\delta,y+\delta])}
          {\delta\exp((\log(1/\delta))^\beta)}&\to+\infty
           &&(\nu\text{ 几乎处处},\ 0<\beta<1/15).
 \end{aligned}
$$
首行在 (8) 先取 $14<q_0<\gamma-4$，第二行取 $14<q_0<1/\beta-1$，再分别保留一点指数余量以比较相邻二进对数尺度。此处尚未得到维数的固定间隙，也未由此给出伸缩协变的切线。
