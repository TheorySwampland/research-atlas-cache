# 代数例子的标量软硬对照

采用[标量一致性 (7)](contact.md)为条件输入。它排除了 [08 的横轴例子](../../20261211-ising-c4-08-even-spectrum/helicity/example.md)作为完整物理色散数据。该例本来只检验其所列代数假设，此处并不质疑这些假设下的反例结论。

沿用该稿的辅助长度 $\lambda$，向量 $d,e,v,w$ 和角分布 $\nu_0$。在此页用 $\mathcal N(q)=I-\mu(q)$ 表[标量一致性 (7)](contact.md)中的 $\nu(q)$，避免同角分布混淆。令 $q>0$。写 $N(x)=I-\int e^{ixy}\nu_0(dy)$。由例子的式 (2)，
$$
 \langle e,N(x)d\rangle=\langle e,N(x)w\rangle=0,\qquad
 \langle e,N(x)v\rangle=2[1-(1+x)e^{-x}],\quad x>0.
$$
这里用了 $\int_{\mathbb R}2e^{ixy}/(\pi(1+y^2)^2)\,dy=(1+x)e^{-x}$，由一重极点公式对分母中的质量求导即可。

将[例子 (4)](../../20261211-ising-c4-08-even-spectrum/helicity/example.md#内部空间)代入 [02 长度表示 (3)](../../20261211-ising-c4-02-entropy/contact.md#零质量边界值)，得到
$$
 Z_{-q}(\lambda)=\sqrt{\pi/2}\,e^{-q\lambda}
                 [(\lambda^{-1}+q)d+qv-iqw] .
$$
确实 $\mathcal C\mathcal H g=\int_\lambda^\infty g(s)\,ds/s-g(\lambda)$，取 $g(s)=(s^{-1}+q)e^{-qs}$ 时该差为 $-q e^{-q\lambda}$。$J_\ell^*=-2\mathcal H\langle d,\cdot\rangle-\mathcal C\langle e,\cdot\rangle$。将 $t=q\lambda$ 代入 $J_\ell^*\mathcal N(q)Z_{-q}$。因 $N(t)=O(\min(1,t^2))$，有一致可积上盖 $C e^{-t}(1+t^{-1})\min(1,t^2)$。固定输出 $M$ 时，$\mathcal H$ 核趋零，$\mathcal C$ 核趋 $\sqrt{2/\pi}$。故
$$
 \lim_{q\to\infty}[\mathcal N(q)Z_{-q}]_\ell(M)
       = -2\int_0^\infty e^{-t}[1-(1+t)e^{-t}]\,dt=-\frac12 .
$$
而 $A=5$，所需值为 $-5/8$，二者不同。例子还给 $q_\kappa=4$，所以该极限等于 $-q_\kappa/8$。这项等于 $-q_\kappa/8$ 的观察限于本例，尚未一般化。
