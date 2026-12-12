# 份额窄窗与撤去阻尼可以交换

ising-max-03，Lacia。用[阻尼磁点 (1)–(5)](normaltest.md)、[份额速度 (1)–(3)](step.md)及其候选输入。仍记 $\epsilon_i=R_i^{-2}$，$G_i=f_i(\tau_i)$，$\|f_i\|_2\le C$，$\alpha_i=\epsilon_i\|f_i'\|_2\to_\omega0$。总 $b$ 在固定正紧带。$D_i=\sqrt{2a_i}$，$C_i(t)=\cos(tD_i)$，$E_i(l)=e^{-l a_i}$，$J_i(L)=\mathbf1_{\sqrt{U_i}\le L}$。$\Psi_i$ 是阻尼磁点稿的两纵频已经各自限在正紧段的负阶双磁波。单个指标下所有窗都光滑，故所写运算在相应图间定义，未假设 $G_i$ 范数一致。

## 所需的局部极限

取任意 $2\beta-1<s<1$。对 $0<l\le1$，$L\ge1$ 有
$$
 \boxed{\begin{aligned}
   \|J_i(L)(E_i(l)G_i-G_i E_i(l))\Psi_i\|
                 &\le C_s(1+L)^m\alpha_i\, l^{(1-s)/2},\\
   \|J_i(L)E_i(l)G_i\Psi_i\| &\le C_s(1+L)^m l^{-s/2}.
 \end{aligned}}                                                     \tag{1}
$$
$m$ 是固定有限数。若 $v_i$ 支在 $\sqrt{U_i}\le L$ 且 $\|v_i\|+\|D_i v_i\|\le C$，则
$$
 \boxed{\quad
     |\langle v_i,G_i(\Psi_i-E_i(l)\Psi_i)\rangle|
                 \le C_{s,L} l^{(1-s)/2}.
       \quad}                                                       \tag{2}
$$
这里允许 $v_i$ 依赖同一枚 $f_i$。对前一式的 $i$ 只需在 $\alpha_i\le1$ 的大集。

## 变时间格宽

给 $0<r\le1$ 和实数 $t$，令
$$
        d=\epsilon_i(r+|t|(1+L+|t|)).
$$
则
$$
 \|J_i(L)[C_i(t),G_i] E_i(r)\Psi_i\|
         \le C_s\, d \|f_i'\|_2\,r^{-s/2}.                         \tag{3}
$$
确实输出紧窗时，输入只需 $\sqrt U_i\le L+C|t|$。按份额速度稿 (1)，以 $d$ 为间距分格，只需保留共同固定数目的对角线。输入各格的范数至多 $C_s\sqrt d\,r^{-s/2}$，因为 $d\ge\epsilon_i r$，由阻尼磁点稿 (1)。减去共同常数后局部乘子振幅只付 $\sqrt d$ 乘局部导数二次范数。按份额速度稿 (3) 的正交求和即得。格宽大于一时只用全区间和同一粗上盖。余弦按方差 $r$ 的 Gaussian 平均得
$$
       \|J_i(L)[E_i(r),G_i]E_i(r)\Psi_i\|
                \le C_s(1+L)\alpha_i\,r^{(1-s)/2}.                 \tag{4}
$$

对每个指标先作精确的二分
$$
     [E_i(l),G_i]\Psi_i =
        \sum_{r=l/2,l/4,\ldots} E_i(l-2r)
                          [E_i(r),G_i] E_i(r)\Psi_i .
$$
余项是 $E_i(l-r)[E_i(r),G_i]\Psi_i$，$r\downarrow0$ 时按负阶图趋零，左乘正时间后普通范数趋零。不能在无限制长度上直接求和 (4)。先给左边加 $J_i(L)$，对每层最左的热算子再用余弦平均。每个余弦时间 $u$ 只需在 (4) 用 $L+C|u|$，Gaussian 的方差至多一，故各层仍用同一线性上盖。因为 $s<1$，二幂可和，得 (1) 首行。另
$$
            \|G_i E_i(l)\Psi_i\|\le C_s l^{-s/2}
$$
由阻尼磁点稿 (1) 在 $\epsilon_i l$ 格上求和，使用联合密度稿 (3) 后的一维区间上盖。与首行给出次行。

## 配对端的极限

先比较 $\langle v_i,E_i(2r)G_i\Psi_i\rangle$ 与 $\langle v_i,E_i(r)G_i\Psi_i\rangle$。差由 $(E_i(r)-1)v_i$ 与 $E_i(r)G_i\Psi_i$ 的配对给出。在余弦时间 $t$，第一项 $(C_i(t)-1)v_i$ 的范数至多 $|t|\|D_i v_i\|$，长度支在 $L+C|t|$ 内，所以 (1) 次行和方差 $r$ 的平均给差的上盖 $C_{s,L}r^{(1-s)/2}$。逐层减半到零，每个指标的极限用 $v_i$ 的一阶图和 $G_i\Psi_i$ 的负阶图读取。最后再用 (1) 首行，于是得 (2)。此证明没有在未阻尼的向量上直接估算发散的 $\|G_i\|$。
