# 内外张量上的单侧检验

Lacia。采用 03 [整圈 (1)][annulus]、[分腿 (1)–(2)][column]、[零动量 (1)][zero]及本端[宏观零旋转 (3)](tilt.md)、[两楔支撑 (1)](wedge.md)的题定实际切线、增广网和各自候选前提。保留二次荷 $Q$ 的真二阶矩以及截锥的代数对偶。以下不是关于任意非真空态的无条件结论。

## 只须一份非零配对

设 $z=[z_i]\in\mathcal E=\ker A\cap\ker D\subset\mathcal T$，单位，$R_i\to_\omega\infty$，以 $(u,v/R_i^2,y/R_i)$ 为单位，取空环的 $l_i\to_\omega0,\ L_i\to_\omega\infty$。用 $\zeta_i$ 表分腿纯向量，第一腿记录内盘，第二腿只读外面。记内盘的实时间普通右楔代数为 $\mathcal M_+$，在第二腿取 $\mathcal N_c=e^{icQ}\mathcal M_+e^{-icQ}$，$c>0$ 固定。设 $s_c$ 为
$$
 \overline{\{[C_i(\Omega_i\otimes\Omega_i)]:
       C_i\in\mathcal M_{i,+}\bar\otimes\mathcal N_{i,c},
       \quad \sup_i\|C_i\|<\infty\}}
$$
上的投影。若 $\eta$ 是 $\zeta$ 在第二腿去真空所得的向量，则
$$
    \boxed{\qquad s_c\eta=0,\qquad
             \|s_c\zeta\|^2\le\lim_\omega\operatorname{Tr}(p_i\sigma_i).
               \qquad}                                              \tag{1}
$$
$p_i$ 是该腿的真空投影。尤其若 $z_i$ 在原物理副本上弱零，以 03 [反向角频末段][angle]的充分慢倍率，则只需构造**一列**在这些张量代数上的有界元，使其真空腿与 $\zeta_i$ 配对不趋零，就会矛盾。无需证明该张量代数给全态制备，亦无需对改变中的 Schmidt 秩付费。

## 总推进

记 $\mathscr U_s=e^{is(B_1+B_2)}$ 为张量共同推进。$\zeta_i$ 对此群有一致小参数连续模。确实分腿稿 (2) 适用于任意有界推进参数列，分腿收缩在 $z_i$ 上逼近 $\zeta_i$，而 $z_i$ 在 $\mathcal T$ 中。故 $\eta_i$ 同样有此模。另一方面对任意固定 $H$，
$$
                \|\mathbf1_{\{Q_2\le H\}}\eta_i\|\to_\omega0 .       \tag{2}
$$
由 03 外腿稿 $a_2\to0$，在每份正纵动量 $b$ 下取 $Q_2\ge bY^2$ 和 $a_2\ge k^2/(2b)$ 的外轴 Fourier 区间估计即可。具体 $\|\mathbf1_{a_2\le\epsilon}\mathbf1_{Q_2\le H}(1-p_i)\|\le C(\epsilon H)^{1/4}$，取伴随、先截 $a_2$ 再送 $\epsilon\downarrow0$。在真空外没有另一条 $b=0$ 射线。此步在第一因子上张恒等，所以与秩无关。

设 $x_i=C_i(\Omega_i\otimes\Omega_i)$，$\|C_i\|\le1$。置 $Y_i=1\otimes Q_i$，$B=B_1+B_2$，
$$
       y_i=e^{-icY_i}x_i,\qquad
                         \|e^{-\pi B} y_i\|\le1                      \tag{3}
$$
按原点两右楔的 Tomita 估计。对任意固定紧 $B$ 谱窗 $[-K,K]$ 的单位测试 $h_i$，在 $0\le\Im s\le\pi/2$ 读
$$
            \langle\mathscr U_{\bar s} h_i,\,
                      e^{ic e^s Y_i}\mathscr U_s y_i\rangle .
$$
它在闭带上有界且连续，内部解析，实边恒为 $\langle h_i,x_i\rangle$。用 $s=i\pi/2$，得
$$
           |\langle h_i,x_i\rangle|
               \le\|e^{-cY_i}\mathscr U_{-i\pi/2} h_i\| .           \tag{4}
$$
对 $h_i=\chi(B)\eta_i$，$\chi$ 光滑紧支，右端趋零。确实 $\mathscr U_{-i\pi/2}\chi(B)$ 是推进群的一次可积平均，任意有界实参数段上 (2) 对所有推进仍一致。故热因子使范数趋零，尾用核的一次范数。由 $\eta$ 的总推进连续模撤去 $\chi$，即得 (1)。这里用到的是 $B_1+B_2$ 的紧性，不要求两腿的推进分别谱紧。

## 两个放宽

可以把第二腿换成沿宏观 $u,v$ 有界平移的 $\mathcal N_c$。先在第二腿撤去平移，由外腿稿和宏观零旋转稿，平移在 $\eta_i$ 上作用到 $o(1)$。还可让第二腿的正剖面改成 $f_i$，只要 $f_i(y)\ge c y^2-C$ 在宏观单位一致成立。相应 $Y_i$ 换成 $H_{n,f_i+C}$，它仍按相同方式伸缩且在 (2) 上有同一谱包含，常数纵移如前撤去。

第一腿也允许先沿 $u$ 作固定平移、沿原 $v$ 作有界平移。总推进共轭给出的附加位移在原单位随参数趋零，而第一腿有原单位的能量紧性，由分腿稿 (2) 对平移及谱锥保证。故平移后的总推进模仍在。若第一腿也装非负剖面，可把 (3) 的 $cY_i$ 换成这两份正荷之和，仍有第二腿的热消去。不能在第一腿随意加大负的宏观纵切口，因为原波的宏观纵动量可能逃逸。

**后接。** 只看第二腿的混合态有 03 [模估计 (1)][modular]的秩代价。联合张量上的检验已由[过格 (2)](pass.md)及 03 [对偶稿 (1)](../../20261211-ising-c4-03-even-channel/remote/dual.md)接回原制备。

[annulus]: ../../20261211-ising-c4-03-even-channel/remote/annulus.md
[column]: ../../20261211-ising-c4-03-even-channel/remote/column.md
[zero]: ../../20261211-ising-c4-03-even-channel/remote/zero.md
[angle]: ../../20261211-ising-c4-03-even-channel/remote/angle.md
[modular]: ../../20261211-ising-c4-03-even-channel/remote/modular.md
