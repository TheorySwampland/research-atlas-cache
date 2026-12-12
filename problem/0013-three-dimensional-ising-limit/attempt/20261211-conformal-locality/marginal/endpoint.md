# 低质量与大静止自旋的共同端点

按[全轨道接触谱](../light/tail.md)记内部质量为 $M>0$，整数静止自旋为 $S$，$D=(1+M^2)^{1/2}$，$A=2SM/(1+M^2)$，$N_p=\nu(p)Z$。本页沿用该稿的候选前提。还要用 06 端[复零点](../../20261211-c4-06-exterior-response/light/zero.md)、[指数上盖 (1)](../../20261211-c4-06-exterior-response/light/exponential.md)、[质量分辨 (1)](../../20261211-c4-06-exterior-response/scalar/mass.md)和 02 端[逐纤维消去 (1)](../../20261211-ising-c4-02-entropy/balance/vector.md)。先区分三种极限。第一种允许轨道总质量无穷。

## 极限的负矩

若 C 失败，取[异侧比值 (1)–(3)](../light/ratio.md)的 $m,\sigma,B$。记 $\rho$ 为无量纲位置概率，均值为零、方差为一。取 $w=\rho(\{y\})$，$t=\sqrt{1/w-1}$，在 $w=0$ 处取 $t=\infty$。由[全轨道接触谱 (1)–(2)](../light/tail.md)，
$$
  H(du)=\frac{\pi}{2B}\int d\sigma(\rho)\int |y|\delta_{t}(du)\,d\rho(y)
$$
是联合角尾的极限质量律。则
$$
   \boxed{\qquad \int_{[0,\infty]}\frac{dH(u)}u
                         \le \frac{\pi\,\sigma(1)}{2B}<\infty .\qquad}  \tag{1}
$$
等号当且仅当 $\sigma$ 几乎处处为二点剖面，意指几乎每个 $\rho$ 恰支在两个点上。确实 $w<1$，而在 $w>0$ 处
$$
     1-\frac{y^2}{t^2}=
          \int_{z\ne y}\left(z+\frac{wy}{1-w}\right)^2d\rho(z)\ge0.
$$
原子外约定 $|y|/t=0$，故 (1) 及其取等断言成立。特别对 $0<\delta\le1$，
$$
 \limsup_{R\to\infty}R\|\mathbf1_{M\le\delta,\ |A|>R}DN_1\|^2
       \le \frac{2B}{\pi}H([0,\delta])=o(\delta)
                            \quad(\delta\downarrow0).               \tag{2}
$$
用闭集上盖并在 $|A|/R=1$ 处用无原子性。末项由 $H([0,\delta])/\delta\le\int_{[0,\delta]}u^{-1}dH$。此处 $R$ 先趋于无穷。

## 两参数同时变化

现在在一枚固定切线 $X$ 上写
$$
      Q_{L,\delta}=\mathbf1_{M\le\delta L,\ |S|\ge L(1+M^2/L^2)},
                \qquad L\ge3,\quad 0<\delta\le1 .
$$
有
$$
 \boxed{\qquad
     \|Q_{L,\delta}N_{L,X}\|\le C,\qquad
     \lim_{L\to\infty,\ \delta\downarrow0}
                           \|Q_{L,\delta}N_{L,X}\|=0 .\qquad}       \tag{3}
$$
上盖对 $X$ 一致，极限只要求沿任意给定的双参数序列。这里没有给出后一收敛对 $X$ 的一致性。

证明 (3)。按 [02 的换元 (4)](../../20261211-ising-c4-02-entropy/tail.md) 把 $X$ 换到 $X'=\sigma_{-\log L}X$。新单位下 $M'=M/L$，$S'=S$，$N_{L,X}$ 对应 $\sqrt L\,N_{1,X'}$。对带实参数的波 $\nu_X(L)Z_{-s,X}$，对应 $\sqrt L\,\nu_{X'}(1)Z_{-s/L,X'}$，这由[逐切线零动量 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/zero.md)的两个质量标签换元得到。于是 06 的指数上盖直接给
$$
      \|Q_{L,\delta}\nu_X(L)Z_{-s,X}\|\le C e^{-cs},
                 \qquad 0\le s\le L ,                              \tag{4}
$$
$s=0$ 按 $N_L$ 读。以下固定任意 $s>0$，$Z=Z_{-s}+v_{-s}$ 只在 $\nu(L)$ 后使用。$v_{-s}$ 是真实剪切波，$Q_{L,\delta}v_{-s}=0$。因此
$$
     \|Q_{L,\delta}N_L\|\le C e^{-cs}
         +\|\mathbf1_{M\le\delta L}G(e^{iLx})v_{-s}\| ,
                  \qquad L\ge\max(3,s).                            \tag{5}
$$
对固定 $v_{-s}$，06 的质量分辨以常截面 $F(\omega,x)=v_{-s}(\omega)$ 给出末项的平方上极限不超过
$$
      \int d\rho_*(\omega)\int_{p_\omega(\{x\})=1}
            \|v_{-s}(\omega)\|^2p_\omega(dx).
$$
这里 $\rho_*$ 是内部交换表示的底测度，$p_\omega$ 是原长度单位的位置概率。可先用任意在零附近为一的非负连续截断上盖，再令其支撑缩到零。质心为零强迫上述事件内 $x=0$。02 的消去式 $\mu(\{0\})J_t=\mu(\{0\})J_w=0$ 使该积分为零。令 $s\to\infty$ 即得 (3)。本步不需假设 $M$ 与 $\mu$ 可同时对角化。

对任意**有限**伸缩不变测度，(3) 及支配收敛给
$$
      \boxed{\quad
      \lim_{L\to\infty,\ \delta\downarrow0}
        L\|\mathbf1_{M\le\delta,\ |S|\ge L(1+M^2)}DN_1\|^2=0 .
      \quad}                                                       \tag{6}
$$
$D$ 在此带内至多 $\sqrt2$。取 $L=R/(2\delta)$ 得
$$
      R\|\mathbf1_{M\le\delta,\ |A|>R}DN_1\|^2=o(\delta)
                       \qquad(R/\delta\to\infty,\ \delta\downarrow0).
$$
这也允许 $R$ 固定或趋零。在单切线上，只要同时把输入切线改为 $X'=\sigma_{-\log L}X$，(6) 仍成立。

**核验边界**　(3) 的一致常数来自复零点上盖，(5) 的第二项涉及纯剪切波。轨道总质量无穷时不能照此在整个直积分上取极限，也不能把 (2) 自动读成 (6)。有限测度下的 (6) 仍容许 $H$ 在每个低质量开区间给出正质量。
