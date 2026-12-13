# 份额可缩到短尺度的一个正幂

Lacia，ising-max-02。题定临界无限自由态的任意固定实际磁切线 $X$，用[质心平台 (1)–(5)](plateau.md)、[逐中心 (1)–(6)](record.md)（8096d81e）、[剩余范数 (1)–(4)](residual.md)和其中的候选前提。另用 03 [内调和 (3)–(6)][twin]、[退楔 (1)][retreat]、[记录 (1)–(2)][box]、[读数 (1)–(4)][atom]、[精确配对 (3)][erase]。固定平台几何，延用逐中心稿记号。全奇余幂 $\eta$ 如剩余范数稿。取
$$
             0<\gamma<\min(2\eta,3/2-2\beta).
$$
$R=1/h$，$g$ 是 $[0,1]$ 上次数至多 $R^\gamma$ 的三角多项式，按 $d\tau$ 的二次范数不超过一。取光滑内紧窗 $\rho$ 在 $\psi$ 支撑附近为一，写 $\tilde g=\rho g$。$x$ 已含 $\psi(\tau)$。

## 结论

在 $c\in\mathcal C$ 和上述**全部** $g$ 上一致有
$$
 \boxed{\quad
    K_X(h)^2\|G(q_{h,c})g(\tau)x\|^2
     =\|g(w)G(V^\otimes)\mathcal A_{X_h}(c)\|^2+o(1)
       \quad(h\downarrow0).
       \quad}                                                       \tag{1}
$$
$G$ 为逐中心稿的光滑紧窗或指数。右边按普通两份空间积分，$w=b_2/b$。一次 $a$ 能量有同一公式，把左边的范数平方改作 $h^2 a[\ \cdot\ ]$，右边以 $\sqrt{2V^\otimes}G'(V^\otimes)$ 代替 $G$。在任意变动列 $h_i\to0,\ c_i\to_\omega c_*,\ X_{h_i}\to_\omega U$，$|\tilde g_i|^2d\tau\Rightarrow_\omega\mu_g$，强公式为
$$
 \boxed{\quad
 [K_X(h_i) G(q_{h_i,c_i})g_i(\tau)x]
       = I_{\tilde g}\big(G(V^\otimes)\mathcal A_U(c_*)\big).
       \quad}                                                       \tag{2}
$$
括号内函数用底测度 $\mu_g$，没有再乘一次 $g$。注意 $\mu_g$ 可含原子。短单位的半图亦成立。

## 频带纪录

定 $\gamma/2<2\epsilon<\eta$，使 $2\beta+2\epsilon<3/2$。先取指数 $G$。设
$$
       L(h)=\sup_{c,g}K_X(h)\|e^{-q_{h,c}/2}g(\tau)x\|.
$$
各个远离零的尺度段有界。若无共同上盖，可取 $h_i\downarrow0,\ c_i,g_i$ 使 $s_i=\|e^{-q_{h_i,c_i}/2}g_i(\tau)x\|$ 满足
$K_X(h_i)s_i\to\infty$ 且 $\sup_{h_i\le h\le1} L(h)\le 2K_X(h_i)s_i$。
在 $t\ge1,\ th_i\le1$ 把 $g_i$ 的 Fourier 系数分成 $O(t^\gamma)$ 块。每块移频后为 $(th_i)^{-\gamma}$ 次以内，移频相位不改变当前范数。各块二次范数平方和至多一，故
$$
        \|\mathbf1_{q_{h_i,c_i}\le t^2}g_i(\tau)x\|
           \le C s_i\,t^{\gamma/2}K_X(h_i)/K_X(th_i).               \tag{3}
$$
若 $L$ 已有共同上盖，则任意列取 $s_i=K_X(h_i)^{-1}$ 也有 (3)。以下只需 (3) 和 $\lambda_i=(K_X(h_i)s_i)^{-1}\le C$。令 $\lambda=\lim_\omega\lambda_i$。原波除以 $s_i$ 再换短单位记 $u_i$，含 $g_i$，未截 $V$。$\|g_i^{(j)}\|_\infty\le C_j R_i^{(j+1/2)\gamma}$，从而在 $th_i>1$ 时只用 $\|u_i\|\le C R_i^{2\beta+\gamma/2}$。真实增长和固定多项式尾均够用。

## 对制备及局部方程的核对

第一，固定 $b$ 正紧带，份额乘子 $m_i=\psi g_i$ 有
$$
          \Gamma_a(m_i)\ \le\ C R_i^{3\gamma}V_c
$$
按实虚部读。逐中心稿 (4) 前型恒等式的两个误差变成 $O(h_i^2R_i^{2\beta+\gamma/2})$ 与 $O(h_i^4 R_i^{4\beta+3\gamma})$。第一项留 $m_i G$ 在已知范数的槽，另一份 $m_i$ 用上确界。它们都趋零。主项仍是该稿 (4)，将 $x$ 换成 $g_i(\tau)x$。上盖可先用实部、虚部分别算，(3) 对二者也成立。内调和稿 (4) 在固定 $V_i$ 窗上变为
$$
           |(2A_i)(w_i,u_i)|
                    \le C_L h_i^2 R_i^{2\beta+3\gamma/2} =o(1)
                                                                    \tag{4}
$$
对该稿的一阶图有界测试。主项仅用 $m_i$ 的上确界，交换子用其梯度和未乘 $m_i$ 的局部一阶图 $O(R_i^{2\beta})$。故仍有局部余弦。总纵推进不读 $g_i$，因 $\tau$ 与之对易。由 (3) 对固定 $t$ 取极限，$\mathcal Z=e^{V/2}[e^{-V_i/2}u_i]$ 满足剩余范数稿的增长与谱紧条件。

第二，取 $2\beta+\gamma<3\nu/2<3/2$，$0<\nu<\alpha<1$。平台稿 (4) 的两端普通误差允许预付 $R^{\gamma/2}$，只须取固定充分大 $m$ 和尾阶。取 $\theta_0(b)$ 为正紧带上的光滑平台。$\theta_0(b)m_i(x'/b)$，$x'=H_{d_2}$，零延拓后在 $(b,x')$ 上的 $j$ 阶导数二次范数为 $O_j(R^{j\gamma})$。因此 Fourier 逆核在边长 $R^{\gamma+\varepsilon}$ 的盒内一次范数 $O(R^{\gamma+\varepsilon})$，盒外为任意逆幂，用 Cauchy、Plancherel 和充分高的固定阶。取 $\varepsilon>0$ 充分小并在平台稿另用更小的截断幂，得归一后算子范数 $o(R^{3\nu/2})$，纵退量 $o(R^\nu)$。于是退楔稿 (1) 给 $R^\alpha$ 退量下的一致有界逼近。

第三，记录稿 (1) 仍用于原来的固定 $f$。末节的份额 Fourier 一次范数变成上述固定多项式。该稿 (2) 可按任意给定逆幂选择，末步投影误差和截断尾同样可按需取小。其横距近似对原未乘 $m_i$ 的输入做，乘回只须多预付 $O(R^{\gamma/2})$。故每个 $\chi(V)\mathcal Z$ 符合零时面记录上限。没有要求窄窗自身在零退量下具有有界两楔制备。

## 给定底上的读数

取任一剩余范数稿所需的测试窗 $f_i$，令 $|f_i|^2d\tau\Rightarrow_\omega \mu_f$，$\overline{f_i}\tilde g_i\,d\tau\Rightarrow_\omega\nu_{fg}$。交叉测度可由极化定义。则
$$
 \boxed{\quad I_f^*\mathcal Z
       =\lambda\,\frac{d\nu_{fg}}{d\mu_f}\,\mathcal A_U(c_*)
                   \quad\text{在有限窗内}. \quad}                  \tag{5}
$$
确实，由 03 可变底稿交织及读数稿 (1) 前的分类，$I_f^*\mathcal Z$ 的未知数只有份额系数。这些步骤只用余弦、真实增长、总 $F$ 分离和偶性。该稿 (3) 撤阻尼时原槽 $\gamma(U_i)u_i$ 的一阶图由 (3)–(4) 前的型估计满足，测试槽仍是同一 $f_i$。另一面用精确配对稿 (3)，给测试槽再乘 $f_i$ 逐指标合法。$\overline{\tilde g_i} f_i$ 的一次范数有共同上盖，故替换中心仍只有 $o(1)$，取复共轭后给 (5)。$d\nu_{fg}/d\mu_f\in L^2(d\mu_f)$ 由 Cauchy 得出，平方范数至多 $\mu_g([0,1])$。

另一方面，$I_f^* I_{\tilde g}$ 在这些有限窗上正是先按该交叉密度换底，用两窗之和极化可变底稿 (4) 的阻尼密集表，再按二次范数延拓。故 (5) 给剩余范数稿 (1)，对应 $\mathcal U=\lambda I_{\tilde g}\mathcal A_U(c_*)$。该稿 (2) 确认整波相等。若原归一波趋零，(5) 亦可由同一撤阻尼直接得出，取 $f_i=\tilde g_i$ 即可。

## 撤纪录和一次矩

无界纪录时 $\lambda=0$，与单位范数矛盾。故 $L$ 有界，在任意列上改用 $s_i=1/K_X(h_i)$，得 (2)。按正紧份额上的连续纤维与短带强连续性，普通积分和可变底积分有相同极限，故 (1) 一致成立。由逐中心稿 (6) 在任意内紧底测度上的同一证明和本页型估计，实窗的一次矩收敛且紧，故半图强收敛。复窗先拆实虚部，用两份实窗对应的等距极化，或用两份一次矩尾同时撤高频即可。

[twin]: ../../20261211-ising-c4-03-even-channel/cone/twin.md
[retreat]: ../../20261211-ising-c4-03-even-channel/cone/retreat.md
[box]: ../../20261211-ising-c4-03-even-channel/cone/box.md
[atom]: ../../20261211-ising-c4-03-even-channel/cone/atom.md
[erase]: ../../20261211-ising-c4-03-even-channel/cone/erase.md
