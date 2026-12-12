# 位置读数落在短集合中的上盖

本端 ising-03，Lacia。采用[临界法向尾 (1)、(7)](normal.md)及其全部上游，特别是 $K_*^2=2ab$ 的剖面速度等号。工作在 $b$ 正紧带上，先取任一实际切线的单位伸缩窗，容许使用实有界中心乘子。08 本机 b37083d5 的[光滑密度障碍 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/selection/angular/density.md)已在伸缩不变概率上排除正质量区间上的 $H^{1/2+\eta}_{\rm loc}$ 密度。这里用一次原函数直接局部化标量读数，达到临界阶并给出逐频概率上盖。上游均作候选使用。

## 短集合

沿用[临界法向尾](normal.md)的 $g_p$，$p\ge2$。记 $A=G_{g_p}$，$\Gamma=G_{(g_p')^2}$。$G_g$ 读完整位置 $Y+x$ 的概率，下文记该概率为 $\widetilde\nu$。在任意固定 $\sigma>1$ 的 Gevrey 稠密族上，对每个 $z$ 及所有 $0<t<1/2$，
$$
  \boxed{\qquad
    \sup_{p\ge2,\ |D|\le t/p}
       p^{-2}\langle z,\mathbf1_D(A)\Gamma z\rangle
         \ \le\ C_z \exp(-c_z|\log t|^{1/\sigma}).
       \qquad}                                                       \tag{1}
$$
$D$ 取任意 Borel 集，$|D|$ 为 Lebesgue 测度。常数对满足所列范数界的剖面一致。对任意固定的带内 Hilbert 向量，左侧仍在 $t\downarrow0$ 时趋零，未给与向量无关的速度。

先取实 $\psi\in C^\infty$，$0\le\psi'\le1$，$\|\psi\|_\infty\le2t/p$，记 $V=\psi(A)$。双对易子在型域满足
$$
      \Gamma(A,V)=\psi'(A)\Gamma,\qquad
                 \Gamma(V,V)=\psi'(A)^2\Gamma .
$$
具体在有界谱上先用多项式的乘积法则，固定光滑函数再经 Fourier 演算。指数群 $e^{is A}$ 的图上盖至多随 $s$ 线性增长，由 $\Gamma\le p^2$ 与正能量即得。以下 $z$ 为上述稠密族的元素，具有全部 $K_*$ 幂域。令
$$
                    X=p^{-2}\langle z,\psi'(A)\Gamma z\rangle .
$$
因 $A,V$ 交换且自伴，按质量型的实极化，
$$
 \begin{aligned}
      p^2 X&=\Re\langle K_* A z,K_* V z\rangle
                         -\Re\langle K_*^2 z,A V z\rangle ,\\
      \|K_* V z\|^2 &\le p^2 X+C_z t^2/p^2,\qquad
                \|K_* A z\|\le C_z p .
 \end{aligned}
$$
将首式的能量内积分在 $K_*=Rp^2$ 两侧。低带中 $\|K_* V z\|$ 只付 $2Rpt\|z\|$，高带中的 $K_* A z$ 用[法向尾 (7)](normal.md#gevrey-版本)。故
$$
       X\le C_z\left(Rt+e^{-c_z(\log R)^{1/\sigma}}
                                      (X^{1/2}+t/p^2)\right).
$$
取 $R=\max(2,t^{-1/2})$ 即有所需上盖。对 $D$ 的每个紧子集，取光滑 $\psi'$ 在此紧集为一，支在总长度小于 $2t/p$ 的开集，用其原函数即可。按谱有限测度内正则性得到 (1)。由于 $p^{-2}\mathbf1_D(A)\Gamma$ 是统一有界的正算子，稠密逼近给任意固定向量的趋零。

## 复振幅

令 $\chi$ 实光滑紧支，$\phi$ 在其邻域光滑实值。记
$$
             m_p=\widetilde\nu(\chi e^{ip\phi}),\qquad
                       q=\widetilde\nu(\chi^2|\phi'|^2).
$$
在 (1) 中分别取实部、虚部剖面，二者导数平方和为 $(\chi')^2+p^2\chi^2|\phi'|^2$。允许固定常数归一。于是
$$
    \boxed{\quad
       \sup_{p\ge2,\ c\in\mathbb C}
          \langle z,\mathbf1_{\{|m_p-c|\le t/p\}} q z\rangle
                            \le C_z e^{-c_z|\log t|^{1/\sigma}} .
          \quad}                                                     \tag{2}
$$
实部及虚部的可能取值均在长 $2t/p$ 的区间内，故用 (1) 两次即得。固定 $z$ 若无 Gevrey 前提，左侧仍趋零。因此若 $\langle z,qz\rangle>0$，则
$$
              \inf_{p\ge2,\ c\in\mathbb C}
                           p\,\|(m_p-c)z\|>0 .
                                                                    \tag{3}
$$
取 $t$ 固定充分小，只看例外圆盘外的 $q$ 质量即可。这里 $c$ 是任意普通复数，不能依谱点改变。

## 临界密度与频块

在内部位置概率 $\mu$ 的共同谱上，用 $\nu$ 表逐点标量概率。对每个事先固定的实光滑紧窗 $f$，写
$$
         m_f(p)=\nu(f(x)e^{ipx}),\qquad
         Q_j(f)=\int_{2^j}^{2^{j+1}}p\,|m_f(p)|^2\,dp .
$$
下面给出内部版本时只需要相位 $\phi(y)=y$。为从完整位置移到内部位置，先在带内统一允许剖面
$$
                  g_{p,Y_0}(y)=f(y-Y_0)e^{ip(y-Y_0)}
$$
的实虚部，其中 $Y_0$ 为任意常数。它们满足[法向稿](normal.md)的一致范数条件。若直接把 $Y_0$ 置为变量 $Y$，原图估计没有给控制。以下先保留完整位置的测试，再用实空间的紧窗和频率卷积传回内部读数。

先保留完整位置，在共同谱上记
$$
       \widetilde Q_j(f)=
            \int_{2^j}^{2^{j+1}}
                  p\,|\widetilde\nu(f(y)e^{ipy})|^2\,dp .
$$
对每个 $z$，按 (2) 对 $p\in[2^j,2^{j+1}]$ 以 $dp/p$ 平均。如果 $\widetilde Q_j(f)\le t^2\log2/2$，则至少一半的对数区间满足 $p|m_p|\le t$。因此
$$
     \sup_{j\ge1}
          \langle z,\mathbf1_{\{\widetilde Q_j(f)\le t^2\log2/2\}}
                                  \widetilde\nu(f^2) z\rangle
                                \longrightarrow0\qquad(t\downarrow0).
                                                                    \tag{4}
$$
在 Gevrey 稠密族上仍有 (2) 的速度。故对共同谱几乎每一点，若 $\widetilde\nu(f^2)>0$，则 $\widetilde Q_j(f)$ 不趋于零。确实在趋零集合上，对每个固定 $t>0$，(4) 中的指标最终为一，按 Fatou 再送 $t\downarrow0$。另对每个 $\epsilon>0$，
$$
     \widetilde Q_j(f)>\exp\big(-(\log j)^{1+\epsilon}\big)
                                \quad\text{最终成立}.                \tag{5}
$$
取 $1<\sigma<1+\epsilon$，把右侧代入 (4) 的门槛，上盖可求和。对一组稠密测试取谱投影即得几乎处处的结论。等价地，若失败区域的谱投影非零，只需选一个稠密族向量使其投影非零。这样不用假定各向量的常数共同。

现在从完整位置推回内部。对任意预定的实紧窗 $f$，若内部 $\nu(f^2)>0$ 而 $Q_j(f)$ 在某个谱点给出一项异常，未必能直接把该事件按横移传给每一枚固定横窗。可无损传递的是以下**局部密度结论**，以及下一节带内窗的版本。
$$
 \boxed{\quad
    \nu(J)>0\quad\Longrightarrow\quad
       \nu|_J\ \text{不能由 }H^{1/2}_{\rm loc}(J)
                    \text{ 密度给出，}\quad
                         J\text{ 为任意开区间}.
       \quad}                                                       \tag{6}
$$
事实上，若某个区间有正质量且有此密度，取支在该区间的有理紧窗，覆盖一段正质量紧集。乘窗后由 Plancherel 得 $\sum_j Q_j<\infty$。这一性质在任何平移后仍成立，只需重选有理窗。对完整位置的可数稠密开区间及覆盖窗同时用 (4) 的不趋零，得到几乎处处排除。因为 $\widetilde\nu$ 就是内部概率 $\nu$ 经 $x\mapsto Y+x$ 平移，存在某一正质量开区间有此密度的事件在每个 $Y$ 上相同，得到 (6)。此处所谓有理窗可用可数个光滑紧支函数，每个在一枚有理内闭区间上为一、支在稍大有理开区间内。测度事件可通过这些窗的加权 Fourier 平方积分与局部质量检验表示。

## 内部紧窗

设固定实光滑紧窗 $f$。在 $\nu(f^2)>0$ 的共同谱点上，几乎处处有
$$
 \boxed{\quad
          Q_j(f)\not\longrightarrow0,\qquad
            Q_{j-1}(f)+Q_j(f)+Q_{j+1}(f)>
                  \exp\big(-(\log j)^{1+\epsilon}\big)
                   \quad(j\text{ 充分大}).
      \quad}                                                        \tag{7}
$$
以下给出横移所需的局部化。选一段紧区间 $I$，其上 $|f|$ 与零留正距，$\nu(I)>0$，同时取稍大的开区间 $O$，其上仍有同样的性质。对每个 $|Y|\le1$，取某枚有理窗 $\chi$ 支在 $Y+O$，在正质量子区间上为一。于是
$$
        \widetilde\nu(\chi(y)e^{ipy})
            =e^{ipY}\nu(f(x)b(x)e^{ipx}),\qquad
                           b(x)=\chi(Y+x)/f(x)
$$
商只在 $O$ 内读取，支撑外补零。对任一固定谱点及所选平移，$b$ 光滑紧支，常数可依赖于该选取。在 $[2^j,2^{j+1}]$ 上卷积 $\widehat b$，频差小于 $2^{j-2}$ 的项用 Young 不等式，余项用 $|m_f|\le\|f\|_\infty$ 及 Fourier 迅降。得到
$$
             \widetilde Q_j(\chi)
                    \le C_b\sum_{l=j-1}^{j+1}Q_l(f)
                                       +C_{b,N} 2^{-Nj} .
$$
故若 $Q_j(f)\to0$，则违反 (4)。若第二项失败无限次，取稍小的正 $\epsilon'$ 应用 (5) 亦矛盾。实际还可把完整位置的频块限制在 $[5\cdot2^{j-2},7\cdot2^{j-2}]$，其对数长度固定。用相同 (4)–(5) 后，只须 $Q_j(f)$ 一项，故 (7) 第二项可加强成对每个足够大的 $j$ 单独成立。所用完整位置检验只涉及可数多枚有理窗及可数指数，可同时取共同满测集。由于内部异常将使每个横移后的完整位置都异常，内部结论成立。

## 量词与限制

上述结论在单位中心窗内先对几乎每个中心参数成立。由 02 [单位搬运 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)，内部位置只按固定正倍率伸缩。性质 (6) 对此不变，故每枚指定实际切线都满足 (6)，在该枚切线内部共同谱上以几乎处处理解。对 (7) 的频块，先把 (4)–(5) 的检验区间同时取为 $[a2^j,b2^j]$，$0<a<b$ 任意有理数。固定倍率重标后，每一目标频块内有一份缩放后的固定有理内段，卷积估计仍只需目标块的平方积分。这给同样的逐切线 (7)。

没有从 (6) 排除所有绝对连续概率。粗糙密度、奇异连续概率、随共同谱点移动的原子均仍可能。式 (2) 也是对固定向量一致于频率的概率上盖，不能将它改为每个谱点对全部实频率的同时逐点下界。
