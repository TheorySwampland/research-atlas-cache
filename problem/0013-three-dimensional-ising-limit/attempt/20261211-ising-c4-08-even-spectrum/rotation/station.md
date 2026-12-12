# 有限自旋上盖失效时的唯一纵位置

Lacia，ising-c2-08。模型是三维最近邻单位耦合、精确临界、零场、无限体积自由态的实际磁切线。采用 12 [逐级降阶 (8)–(11)][ladder]、t16w [内部表示 (1)][order]、[保留两个端点的纵测量 (1)–(2)][one]、07 [两段横坐标 (1)–(6)][oscillator]及各自候选前提，特别用这些网、时空能量估计和内部表示在同一归一单位的切线列上的版本。下文只作它们的衔接，不需要 t16w 单点稿中的磁权、全一分支或特定试腿。

## 局部向量

按 12 的 (10)–(11)，改用 $s_i$ 长度单位，仍以 $M_i,\Lambda_i$ 表新单位的质量与长度，写 $\delta=\beta-1/2<1/4$。只用以下输入。$\xi_i$ 不要求普通范数一致有界，
$$
   \|\mathbf1_{\Lambda_i\le1}\xi_i\|=1,\qquad
   \|\mathbf1_{\Lambda_i\le T}\xi_i\|\le C T^\delta\quad(T\ge1),
               \qquad \|M_i^2\xi_i\|\to0 .                         \tag{1}
$$
取实光滑紧支 $f$ 在 $[0,1]$ 恒一，$[2,\infty)$ 恒零，$0\le f\le1$。在普通范数超积中
$$
       w_T=[f(\Lambda_i/T)\xi_i]\in\mathcal K_c,\qquad
       \|w_T\|\le C' T^\delta,\qquad
       \|M_*w_T\|\le C' T^{\delta-1}\qquad(T\ge1).
                                                                    \tag{2}
$$
这里 $\mathcal K_c$ 是质量和长度谱尾紧的子空间，$M_*,\Lambda_*$ 取相应的传递。确实由 12 的 (11) 或 t16w [长度截断 (3)](../../20261211-conformal-locality/horizon/confined.md#长度截断)，截断后质量型的平方等于
$$
         \Re\langle M_i^2\xi_i,f(\Lambda_i/T)^2\xi_i\rangle
               +T^{-2}\|f'(\Lambda_i/T)\xi_i\|^2 .
$$
先对每个固定 $T$ 取极限，第一项趋零。质量图上盖保证质量紧，长度紧由支撑直接得到。转到极限算子只需下半连续。局部相容性是 $w_R=f(\Lambda_*/R)w_T$ 于 $T\ge 2R$。不把整个 $\xi_i$ 放进普通范数超积。

## 分裂部分

任取一列纵尺度 $N_i\to\infty$，令 $\widetilde\rho$ 表[含两端的共同测量][one]，内部坐标为 $\zeta=bv/N_i,\ x=y-Y$，$2ab=M^2+k^2$。即使纵端逃逸也计入 $-\infty,+\infty$。令 $P_{\rm sep}$ 为纵边际非单点的谱事件。它约化 $M_*,\Lambda_*$，由 [07 横坐标上盖 (3)][oscillator] 有
$$
       \|\mathbf1_{\Lambda_*\le R}P_{\rm sep}
                         \mathbf1_{M_*\le a}\|
                        \le C\sqrt{Ra}\qquad(R,a>0).
$$
这里保留真长度，因传递的二阶矩仅需 $\widetilde\rho(x^2)\le\Lambda_*^2$。两段纵权可很不均衡，但分裂要求两份在极限读数中均为正。

对任意 $u\in\operatorname{Dom}M_*$ 有
$$
       \|\mathbf1_{\Lambda_*\le R}P_{\rm sep} u\|
                   \le C\sqrt{R\|u\|\,\|M_*u\|}.
                                                                    \tag{3}
$$
确实，在 $M_*\le a$ 上费用为 $C\sqrt{Ra}\|u\|$，在 $2^ja<M_*\le2^{j+1}a$ 上费用至多 $C\sqrt{R/(2^j a)}\|M_*u\|$。求和后优化 $a$ 即可，零质量核用 $a\downarrow0$。

对于 $R\ge1,\ T\ge 2R$，以 (3) 取 $u=w_T$ 和上端 $2R$，
$$
      \|P_{\rm sep} w_R\|\le C\sqrt R\,T^{\delta-1/2}.
$$
故对任意这类列和所有固定 $R$，
$$
          \boxed{\qquad P_{\rm sep}w_R=0.\qquad}                    \tag{4}
$$
相同结论逐一适用于 $g(\Lambda_*)w_R$ 及其质量演算像，其中 $g$ 为任意有界 Borel 窗。特别 $w_1$ 非零。如果在其中一份局部波上另有 $|MS|/N_i$ 谱尾紧，t16w [单点 (4)][one]的均值反测给位置必为零。此处不由未截断波 $S_i\xi_i=0$ 推出已截波具该紧性。

## 界线

(4) 同时允许偏心、一端及逐尺度变动的单点。06 [轻团 (1)](../../20261211-c4-06-exterior-response/disk/light.md)指出，在没有转动尾控制时，这种读数甚至可与非零的偏心位置相容。该例保留的相对横动量给出了进一步排除的方向。这里尚未将趋零的纵权重新标定为 (3) 的一份正权，也没有把有限 $j$ 的上盖转成一致常数。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[order]: ../../20261211-conformal-locality/disk/order.md
[one]: ../../20261211-conformal-locality/disk/one.md
[oscillator]: ../../20261211-ising-c4-07-radial-comparison/pole/oscillator.md
