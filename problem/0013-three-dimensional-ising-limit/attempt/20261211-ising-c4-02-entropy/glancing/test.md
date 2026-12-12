# 一枚磁波的边缘范数判据

Lacia，ising-max-02。固定三维单位键最近邻、精确临界、零场、无限体积自由态的实际磁切线紧族及一份[逆权 (1)][inverse]，$d=1/2+\delta$。采用[有限偏移上盖](edge.md)、[到达波 (1)–(4)](magnet.md)、[质量带宽 (1)–(4)](order.md)、[消静止角 (1)–(4)](spin.md)和[零静止角判据](../origin/threshold.md)的各自候选前提。

## 读数

固定 $m_R=0,\ g(r)=(r-i)^{-6}$。取到达波稿中任意固定的 $\chi$，要求 $\chi(0)=1$。置
$$
 \begin{gathered}
      f(r)=\sqrt{2r}\,g(r)\chi(M/r)\Phi_X,\qquad
      w_R=\mathcal G_R f,\qquad
      D_g=2\int_{\mathbb R}|r|^{1+2\delta}|g(r)|^2dr,\\
      \mathcal R=\liminf_{R\to\infty}
                        \frac{\|p_R w_R\|^2}{D_g}.
 \end{gathered}
$$
$p_R$ 是 $P\le R$ 内先对逆权积分的全部零质量系数代表的闭张成投影。$B=\sup_j B_j$ 为同一逆权下内部磁系数的平方费用。$\mathcal R$ 不依赖所取 $\chi$，且
$$
     \boxed{\quad \mathcal R\ge 1/B,\qquad
       \big(\mathcal R=1/B>0\big)
       \ \Longleftrightarrow\
       \tau\text{ 几乎处处磁场全律按 }d\text{ 伸缩协变} .
           \quad}                                                    \tag{1}
$$
约定 $1/\infty=0$。在等价条件成立时，$\mathcal R$ 为普通极限，且
$$
             B=B_*=\frac{2^{2-2\delta}\pi\Gamma(2\delta)}
                                      {\delta\Gamma(\delta)^2}.
                                                                    \tag{2}
$$
只检测这一份逆权，未把它的支撑认成所有实际切线，也未证取等或正性。

## 上盖余项反映带宽

先取 $B<\infty$，记
$$
       b_g(r)=\sqrt{2r}\,g(r) q(1/r),\qquad
                         q(t)=z_{|t|}/(B|t|^{2\delta}).
$$
$\sqrt{2r}$ 在负轴取 $-i\sqrt{2|r|}$。由单磁长度支撑及相容磁系数的定义，
$f(r)\in L_{1/|r|}$ 且 $f(r)-b_g(r)\in N_{1/|r|}$，因为每条切线的 $\chi(M/r)\Phi_X$ 的首项系数为一，$\tau$ 为概率。$b_g$ 是 $f$ 在该行的正交余项，$\|b_g\|^2=D_g/B$。

由到达波稿 $w_R$ 在 $P_R$ 内的误差趋零，$f\in\mathcal B_{0,0}$，后者也可将 $P_R w_R$ 代入两岸上盖稿 (2) 得到，因 $\mathcal G_R^*\mathcal G_R\to1$ 弱。对 $Z_R=P_R-p_R$ 使用该稿 (4)，$\mathcal B^0=\mathcal B^0_{0,0}$，得
$$
  \boxed{\begin{aligned}
    D_g\mathcal R
      &\ge \|f\|^2-\|\operatorname{proj}_{\mathcal B^0} f\|^2\\
      &=D_g/B+\operatorname{dist}(f-b_g,\mathcal B^0)^2\\
      &\ge D_g/B+\|H_+(e^{iM/r} b_g)\|^2 .
   \end{aligned}}                                                    \tag{3}
$$
最后一行用 $e^{iM/r}f$ 及 $e^{iM/r}\mathcal B^0$ 都没有正频率。于是若 $\mathcal R=1/B$，就有
$e^{iM/r} b_g\in H_-$。

在 $t=-1/r$ 的下半面换元后，
$$
         a(t)e^{-itM} q(t)\in H_-,\qquad
         a(t)=t^{-1}\sqrt{-2/t}\,(-1/t-i)^{-6}.
$$
$1/a$ 在下半面全纯。在零附近模为 $O(|t|^{-9/2})$，无穷远至多 $O(|t|^{3/2})$。先乘下半面有界乘子
$$
           \frac{1}{a(t)}
              \left(\frac{t}{t-i\epsilon}\right)^5
              \left(\frac1{1+i\epsilon t}\right)^2 ,
$$
随后送 $\epsilon\downarrow0$。因 $\|q(t)\|=B^{-1/2}|t|^{-\delta}$，两份正则因子在实轴模至多一，故按温和分布取极限，没有零点支撑项。于是 $e^{-itM}q(t)$ 的 Fourier 支在非正半轴。对 $M\le L$ 乘回 $e^{itM}$，得到频率上端 $L$。可先把质量作阶梯逼近，各片上按常数移频，再由固定质量带内的普通范数支配收敛取分布极限。$q(t)$ 偶，故有相反的下端。这正是[质量带宽 (1)](order.md)，由[消静止角 (1)](spin.md)得 (1) 正向。$B=\infty$ 时第一条不等式仍显然，(3) 未在此情形定义 $q$。

## 伸缩固定时可达

设 $\tau$ 几乎处处整场按 $d$ 伸缩。由零静止角稿 (5)、(8) 及 (9) 后的 Gaussian 公式，磁质量测度是 $m^{2\delta-1}dm/(2\pi\Gamma(2\delta))$，参考 Hankel 同时交织质量和长度。固定每个有限自旋交上的磁系数由 Gaussian 低质量测试读取，计算同该稿 (9) 后，因 06 短长度 (1) 在每个固定层上成立。于是它在所有这些交上都由同一枚
$$
                 B_* s^{2\delta} J_X[b_{\delta+1}(s m)]
$$
代表。具体取带宽稿的 $d\nu_*$ 等于上述磁质量测度，即解得 (2)，在 $d(B_* s^{2\delta})$ 中用 $\mathbf1_{[0,s]}$ 对应这枚向量。对参考长度紧支输入，它的配对就是参考质量波在零点的值。由于该代表本身在静止零行且长度至多 $s$，已经是每层的 Riesz 向量。因而 $B_j=B_*$ 对全部 $j$，$b_g$ 恰为将 $f$ 中 $\chi$ 换成 $b_{\delta+1}$ 的波。

取一列 $\chi_n$，每枚由到达波稿的光滑偶概率窗给出，$\chi_n\to b_{\delta+1}$ 在 $L^2(m^{2\delta-1}dm)$ 中成立。具体先把所用 Beta 密度向内缩，再同偶光滑近似单位卷积。对应实频操作是二次空间中强连续的伸缩及有界趋一乘子，因而可保持支撑严格在 $(-1,1)$。由换元 $m=|r|u$，相应 $f_n\to b_g$ 于 $\mathscr V$。每个固定 $n$ 有 $\|p_R\mathcal G_R(f-f_n)\|\to0$，由到达波稿 (1)。于是
$\limsup_R\|p_R w_R\|\le\|b_g\|$。这和 (3) 给出普通极限的等号，证明反向。

## 与内点读数比较

$1/B$ 可完全从另一份普通波读出。用[纯伸缩 (2)](../critical/limit.md)，取任一非零纯时间内窗 $v_F$，有
$$
       \frac1B=\lim_{s\to\infty}
          \frac{e^{\delta s}\|p_1\mathscr U_{-s}v_F\|^2}
                         {2\pi\int_0^\infty E^\delta |F(\sqrt E)|^2dE}.
$$
两份读数均为实际谱投影的范数，只用同一逆权。不允许把 $P/R$ 在门槛一的原子从[矩阵公式](../critical/matrix.md)的开侧直接补上，那恰会略去 (3) 的 Hardy 余项。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
