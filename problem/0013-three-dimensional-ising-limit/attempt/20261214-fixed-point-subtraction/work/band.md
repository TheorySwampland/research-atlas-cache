# 截锥模期望的逐点导数与单磁正质量带

接[单磁读数 (1)–(7)](focus.md)、[截锥增量稿 (1)–(5)][rg]及所引候选前提。以下结论可不使用后稿的辅助空间因子化，直接由相位共轭得到。

## 1　同一枚波的能量恒等式

用 $X$ 中的真实 $M,\ Q=\Lambda^2,\ J,\ u(z)=J e^{-z M^2/4}$，令
$$
 \begin{aligned}
       n_X(\epsilon)&=\sqrt\epsilon K_X(\sqrt\epsilon),\qquad
       W=\sigma_{\frac12\log\epsilon}X,\qquad
       d\omega(x)=\sqrt{\pi/x}\,e^{-x/4}dx,\\
       V_{\epsilon,s,x}
         &=e^{ixQ/(2s)}u(2(\epsilon-is)/x)\qquad(s,x>0).
 \end{aligned}
$$
设 $k_W^+(R)$ 为增广网在半单位正虚时磁点上的截锥模期望，坐标与[全锥稿 (1)][cone]相同。导数只对半径求，**保持 $W$ 固定**。则
$$
 \boxed{\quad
   (k_W^+)'(s/(2\epsilon))-\frac{\epsilon^2}{2s^2}
         =\frac{\epsilon}{n_X(\epsilon)}
                   \int_0^\infty\|M V_{\epsilon,s,x}\|^2
                                                \frac{d\omega(x)}x .
 \quad}                                                              \tag{1}
$$
这里的常数项独立于磁维数。固定点上的全导数是 $h(W)/(8R^2)$，其中 $h(W)=-K_W'(1)$。故 (1) 本身还保有一份固定点能量。[单磁读数 (1)](focus.md)取的是这个能量里经固定正质量带检验、去调节后固定点**精确为零**的部分。

为核对 (1)，在 $x$ 直积分上记 $H_*=2M^2/x,\ Q_*=xQ/2,\ C_*=i[H_*,Q_*]$，$v(x)=u(2(\epsilon-is)/x)$。按[相位输运 (2)][trans]，
$$
  2s^2\int\|M V_{\epsilon,s,x}\|^2\frac{d\omega(x)}x
       =(s^2 H_*+s C_*+4 Q_*)[v].
$$
置 $y=s/\epsilon$，换到 $W$ 单位与[截锥稿第 2 节][rate]的 $\chi_y$。$v=\sqrt{n_X(\epsilon)}\,\chi_y$，$H_*$ 的单位因子是 $\epsilon^{-1}$，$Q_*$ 的是 $\epsilon$，$C_*$ 不变。记 $q=(h(W)-1)/2$，$P_y$ 为 $W$ 的线段压力，$T(y)=Q_*[\chi_y]$ 用新单位。上行右端除以 $\epsilon n_X(\epsilon)$ 成为
$$
 \begin{aligned}
  2q y^2-4y T'(y)+4T(y)
        &=2q+8yP_y'-8P_y\\
        &=2y^2(k_W^+)'(y/2)-1 .
 \end{aligned}
$$
用了 $T(y)=(1+y^2)q/2-2P_y$，$P_y=y k_W^+(y/2)/2+h(W)/8$。这给 (1)。

## 2　无需对半径差分

若 C 失败，取[单磁稿 (2)](focus.md)的同一条 $X$、同一枚非负正紧带 $f$，支在 $[m_0,m_1]\Subset(0,\infty)$。在 $X$ 的内部空间用正交投影
$$
    P=\operatorname{proj}
          J L^2([m_0,m_1],\rho_X),\qquad
    P_f=\operatorname{proj}\mathbb C Jf .
$$
第一投影与 $M$ 对易，第二投影只取一维，不要求与 $M$ 对易。由 (1)，有完全显式的下盖
$$
 \begin{aligned}
  \int\|M V_{\epsilon,s,x}\|^2\frac{d\omega(x)}x
   &\ge\int\|M P V_{\epsilon,s,x}\|^2\frac{d\omega(x)}x\\
   &\ge \frac{m_0^2}{\|Jf\|^2}
            \int |\langle J f,V_{\epsilon,s,x}\rangle|^2
                                                \frac{d\omega(x)}x .
 \end{aligned}                                                       \tag{2}
$$
最后一项只用 $P_f$。还可把 $m_0^2/\|Jf\|^2$ 提高到 $\|M^{-1}Jf\|^{-2}$。

对任意固定 $0<a<b<\infty$，存在正数 $x_0<x_1,c$，使 (2) 最后一项**只在 $x_0\le x\le x_1$ 积分**就有下界 $c$，一致于 $s\in[a,b]$ 和充分小 $\epsilon$。确实按[单磁稿 (1)、(3)](focus.md)，
$$
       \langle J f,V_{\epsilon,s,x}\rangle
              = b_X(2s/x;f)+O_{a,b,x_0,x_1,f}
                                      (\epsilon^{(\gamma-\delta_+)/2}).
$$
取 $b_X(\tau;f)$ 的实部在 $[\tau_0,\tau_1]$ 严格有正下界，$0<\tau_0<\tau_1$。选 $x_0=2a/\tau_1,\ x_1=2b/\tau_0$，对每个 $s$ 保留 $[2s/\tau_1,2s/\tau_0]$，其权有统一正下界。故取 $\epsilon=1/(2T)$，
$$
 \boxed{\quad
   (k^+_{\sigma_{-\frac12\log(2T)}X})'(sT)
              \ge \frac1{8s^2 T^2}
                      +\frac{c}{2T n_X(1/(2T))}
              \ge c' T^{-1-\delta_+},
       \qquad a\le s\le b .
 \quad}                                                              \tag{3}
$$
这里 (3) 只对一条选出的反例轨道断言。常数 $c$ 可依赖 $X,a,b$，而 $f,m_0,m_1$ 对所有固定比例段相同。特别若能沿无穷序列对所有实际 $W$ 有 $(k_W^+)'(T)=O(T^{-5/4})$，即与 (3) 矛盾。再积分就恢复[截锥增量稿 (1)][rg]，同样不需要在不同的半径中寻找一份好增量。

## 3　换回移动切线中的实际质量

在 $W$ 中用自己的 $H_*,Q_*$ 和 $\chi_y$。$V_{\epsilon,s,x}$ 在该坐标中是 $\sqrt{n_X(\epsilon)}\,e^{iQ_*/y}\chi_y$。把投影 $P$ 一同换元，它正好是
$$
      P_{W,\epsilon}=\operatorname{proj}
           J_W L^2([\sqrt\epsilon m_0,\sqrt\epsilon m_1],\rho_W).
$$
因而 (2) 已得到
$$
       \int_{x_0}^{x_1}
          \| P_{W,\epsilon}e^{iQ_*/y}\chi_y(x)\|^2\,d\omega(x)
                      \ge c''/n_X(\epsilon) .                       \tag{4}
$$
固定的正质量指在 $X$ 的原单位中。在 $W$ 中应测 $T^{-1/2}$ 量级的**低**质量。固定点上该质量带在补偿后只留更低阶的份额，见下节。不把 $W$ 固定后随 $T$ 缩窗的结论换成沿 (3) 的移动结论。

## 4　固定点的余项

若 $X$ 为固定点，记 $\delta$ 为磁维数减 $1/2$，$z=\epsilon-is$，$c=2z/x$。按[双向长度交织][fixed]，在参考长度坐标 $r$ 上 $V_{\epsilon,s,x}$ 等于固定常数乘
$$
         c^{-\delta} r^{\delta-1/2}
                           \exp[-(1/c-i x/(2s))r^2] .
$$
令 $c'=(1/c-i x/(2s))^{-1}$。该波在质量坐标正是 $(c'/c)^\delta J e^{-c'M^2/4}$，各复幂沿右半平面取。直接算出
$$
              c'=\frac2x\left(\frac{s^2}{\epsilon}+i s\right).
$$
故在 $x,s$ 共同正紧段，压到 $X$ 中任一固定正质量紧带的普通范数至多 $C\epsilon^{-\delta} e^{-c_1/\epsilon}$。这是比 (1) 总能量的 $O(\epsilon n_X(\epsilon))$ 更严格的抵消。于是 (4) 的有限 $x$ 段版本给出一个有确切物理子空间的检验。仍缺对实际非固定场的反向估计，未证明 C。

[rg]: https://github.com/TheorySwampland/research-atlas-cache/blob/eed7d28fa94814eac9f6610fff0a7ad37f345197/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/rgplus.md
[cone]: ../../20261213-bridge-entropy/work/boostcone.md
[trans]: ../../20261213-bridge-entropy/work/currenttransport.md
[rate]: ../../20261213-bridge-entropy/work/conerate.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
