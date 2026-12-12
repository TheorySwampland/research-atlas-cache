# 在有限偏移处到达原子的磁波

Lacia，ising-max-02。采用[有号包络 (1)–(4)](edge.md)、t16y [反向光端 (1)–(3)][indicator]（Git blob a11e9da88487）、[整乘子 (3)][entire]（b5a458349e69），本端[纯时间波支撑](../border/slit.md#变参数代入仍有下半面支撑)、[质量累计](../front/infrared.md)、[余弦混合 (3) 前](../outgoing/cancel.md)及各自候选前提。下文只取普通角零。先逐实际切线，随后取逆权。

## 固定测试

$\Phi_X=J_X1$ 是内部磁点。取 $\psi\in C_c^\infty(-1,1)$ 为实偶函数，置
$$
          \chi(u)=\int\psi(\beta)e^{i\beta u}\,d\beta .
$$
令 $\widehat g$ 为支在 $(-\infty,l)$ 的光滑紧窗，用 $e^{-isr}$ 号 Fourier 变换。在[两岸上盖](edge.md)的 $\mathscr V$ 定义
$$
      f_{\chi,g}(r)=\sqrt{2r}\,g(r)\chi(M/r)\Phi_X,
                     \qquad -\pi\le\arg r\le0 .
$$
负岸取 $-i\sqrt{2|r|}$。该波有普通范数，因为
$\|\chi(M/r)\Phi_X\|\le C_\chi h_X(|r|)$，由磁谱累计分带求和即得，常数在切线间一致。对 $R\to\infty,\ l_R\to l$，
$$
 \boxed{\qquad
     \|(1-P_{R+l_R})\mathcal G_R f_{\chi,g}\|\to0 .
        \qquad}                                                     \tag{1}
$$
若 $\chi(0)=0$，还能在逆权下用 $Z$ 代 $P$。因而有相同零点值的两枚 $\chi$ 给渐近相同的 $p_{R+l_R}\mathcal G_R f_{\chi,g}$。

## 支撑精确的原波

在实际单磁行取如下物理振幅，
$$
  v_R=\frac1{\sqrt{2\pi R}}\int_{-1}^1\psi(\beta)
          \sum_{\pm}e^{\pm 2iR u_\beta}
                        g(\pm u_\beta)\,d\beta\ \Phi_X,\qquad
             u_\beta=\sqrt{(E+\beta M)/R}.
                                                                    \tag{2}
$$
$1/\sqrt{2\pi}$ 配合普通角稿 $j_0$ 的规范。把 $g$ 展成频率 $s$，$\pm$ 之和成为 $2\cos((2\sqrt R+s/\sqrt R)\sqrt{E+\beta M})$。先在 $\beta$ 与 $-\beta$ 取平均。这是关于三动量的整乘子，因消去全部奇次 $M$。正能锥上模有共同上盖，复增长至多为常数乘平方根指数。在负能量、靠近任一零方向时，$M/E$ 的绝对值趋零，故负锥指数率在光端至多 $|2\sqrt R+s/\sqrt R|$。由整乘子和反向光端稿，乘共同有限带波后 $2\sqrt P$ 上端增加至多这个数。具体在该稿 $b\le\epsilon E$ 的锥内，$M/E\le2\sqrt\epsilon$，先对固定参数取光端率，再送 $\epsilon\downarrow0$ 即可。

因此 (2) 的 $2\sqrt P$ 上端至多 $2\sqrt R+\sup(\operatorname{supp}\widehat g)/\sqrt R$，对充分大的 $R$ 成立。对点波先用 $\eta(h\sqrt E)\Phi_X$，$\eta$ 是零点值一的偶 Schwartz 窗，频宽固定，代价 $O(h)$。固定 $R$ 把 (2) 乘此窗，送 $h\downarrow0$ 用快降取普通范数极限。因 $2\sqrt{R+l_R}=2\sqrt R+(l+o(1))/\sqrt R$，最终 $v_R\in P_{R+l_R}\mathcal L$。$\chi(0)=0$ 时零锥上整乘子为零，由方向系数的乘法及带内连续性知 $v_R$ 的全部系数为零。$\beta$ 的支撑避开 $\pm1$ 保证 (2) 在实正锥有高能快降。

## 实际范数逼近

在 $\mathcal R_R$ 表示的 $E=Re$ 上，固定 $e>0,M>0$，有
$$
         2R u_\beta=2R\sqrt e+\beta M/\sqrt e+o(1),
               \qquad u_\beta\to\sqrt e .
$$
故按 $\beta$ 积分再和 (1) 的目标比较，标量振幅误差逐点趋零，含两个相反的快相位。对 $M\le Re$ 的整段，$\partial_\beta(2Ru_\beta)=M/u_\beta$ 且 $u_\beta\asymp\sqrt e$。每一固定次 $\beta$ 微分打在 $u_\beta$ 上代价至多 $C\sqrt e$，打在 $u_\beta/M$ 上代价至多 $C\sqrt e/M$。于是分部积分给去掉 $1/\sqrt{2\pi R}$ 后的振幅上盖
$$
          C_{A,D}(1+\sqrt e)^{-A}(1+M/\sqrt e)^{-D}.
$$
目标振幅也有同一界。它在 $de\,d\rho_X(M)$ 上平方可积且范数按切线一致，故
$$
                \|v_R-\mathcal G_R f_{\chi,g}\|\longrightarrow0 .
                                                                    \tag{3}
$$
可按逆权积分，证 (1)。

当 $l=0$，(1) 还适用于下半面的外函数
$$
                       g(r)=(r-i)^{-6}.                             \tag{4}
$$
例如其 Fourier 变换在负轴为常数乘 $s^5 e^s$。在零附近和负无穷平滑截成严格负紧支，至二次弱导数都在二次空间收敛。反变换即在 $(1+r^2)^2 dr$ 下二次收敛，控制所用 $\mathscr V$ 范数。用 $\|\mathcal G_R\|\le\sqrt2$ 撤去逼近。这个情形只用 (1)，不称 (2) 对未截窗也有精确支撑。

[indicator]: ../../20261211-scale-rigidity/sphere/indicator.md
[entire]: ../../20261211-scale-rigidity/sphere/velocity.md
[inverse]: ../../20261211-conformal-locality/disk/inverse.md
