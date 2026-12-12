# 楔盘模对数差的正型极限

Lacia，ising-12。沿用[归一化边界 (1)–(6)](boundary.md)及其前提。图与 Fourier 规范用 06 [Hardy 图 (1)–(5)](../../20261211-c4-06-exterior-response/disk/hardy.md)。以下将两枚模生成元之差定义成正型，避免对变动定义域上的无界算子形式求导。

## 结论

令 $K_j=-\log\Delta_j/(2\pi)$。对标准实空间 $G_D\subset G_W$，记 $\rho_j(t)=(1+t\Delta_j)^{-1}$，定义

$$
     \mathfrak q_{W,D}(h)=\frac1{2\pi}\int_0^\infty
          \langle h,(\rho_W(t)-\rho_D(t))h\rangle\frac{dt}t .        \tag{1}
$$

该非负闭二次型允许取 $+\infty$。在两枚 $|K_j|^{1/2}$ 的共同域上等于 $K_W-K_D$ 的型，见下文。对题定实际切线，$D=D_R$ 取原开盘或外正则盘，(1) 稠密定义，记对应正自伴算子为 $H_{W,D_R}$。置

$$
        H_R(s)=L_R e^{-isK_W}H_{W,D_R}e^{isK_W}L_R^* .
$$

对一切实列 $s_R\to s$，有

$$
    \boxed{\qquad H_R(s_R)\longrightarrow
        (e^{-s}+e^s)A=\tfrac12\cosh(s) Q_y
                            \quad\text{强预解收敛}.\qquad}          \tag{2}
$$

对任一 $h\in\operatorname{Dom}Q_y^{1/2}$，可选同一列 $h_R\to h$，使 (2) 的型值收敛，且将 $W\supset D_R$ 经任一 $C_\pm$ 分成两级时，每级分别收敛至相应光荷。精确式见末节。这里不主张原固定 $h$ 无需逼近就有型值上盖。

## 交补评价核给出模对数差

对 $G_D\subset G_W$ 令 $U(z)=e^{-izK_W}e^{izK_D}$ 取条带延拓，$P=P_{U\mathscr H}$。写

$$
            C_U h(z)=k_0(z)(1-U(z))h .
$$

取 Hardy 范数，若不在该空间内记为 $+\infty$。则

$$
   \boxed{\qquad
      \mathfrak q_{W,D}(h)=2\pi\|C_U h\|_{\mathscr H}^2 .
          \qquad}                                                  \tag{3}
$$

为证此式，将 $\operatorname{Dom}\Delta_j^{1/2}$ 赋图范数
$\|x\|_{j,t}^2=\|x\|^2+t\|\Delta_j^{1/2}x\|^2$。Tomita 图包含给出等距闭嵌入。$\rho_j(t)h$ 是该图上与 $h$ 作物理配对的表示向量，故从 $W$ 图向 $D$ 图的正交投影把 $\rho_W(t)h$ 送到 $\rho_D(t)h$。于是

$$
      \|(\rho_W(t)-\rho_D(t))h\|_{W,t}^2
                      =\langle h,(\rho_W(t)-\rho_D(t))h\rangle .
$$

这也说明 (1) 是非负闭型，由有界区间截断的正型递增而得。对任一标量 $a>0$，

$$
     \int_0^\infty [(1+ta)^{-1}-(1+t)^{-1}]\,dt/t=-\log a,
$$

且被积函数恒定号，故在前述共同域上可分别按谱积分，给出两生成元之差。

用 06 的图酉 $\mathcal T_W$。令 $w=-iu$，$0<u<\pi/2$，$t=e^{2\pi\xi}$。在 $W$ 图的第 $\xi$ 纤维上，

$$
    (\mathcal T_W k_w h)(\xi)=
       (2\pi)^{-1/2} e^{u(\xi-K_W)}\rho_W(t)h .
$$

图范数至多 $\|h\|/\sqrt{2\pi}$，因 $e^{u b}/\sqrt{1+e^{2\pi b}}\le1$。令 $u\downarrow0$，按谱支配收敛后取交补投影，可知 $\mathcal T_W(1-P)k_w h$ 逐纤维图收敛至

$$
         d(\xi)=(2\pi)^{-1/2}(\rho_W(t)-\rho_D(t))h .
$$

故其极限函数的积分图范数平方为 $\mathfrak q_{W,D}(h)/(2\pi)$。

若 $d$ 平方可积，则 $\mathcal T_W^{-1}d=C_U h$。确实与任意 $k_z g$ 配对，其中 $z$ 为内点，$g$ 在 $K_W$ 紧谱中。$\mathcal T_W k_z g$ 的图范数随 $|\xi|$ 指数衰减，由上式以 $u=-\Im z$ 替代、再添实相位即可。故以上逐纤维极限可按统一图上盖取配对。另一方面，交补评价核与 $U(w)^*\to1$ 强收敛给出同一配对的极限为 $\langle g,C_Uh(z)\rangle$。紧谱测试稠密，得所述等式。

反之，若 $C_U h\in\mathscr H$，则

$$
           (1-P)k_w h=(1-P)\left[\frac{k_w}{k_0}C_U h\right]
                                   \longrightarrow (1-P)C_U h
                                           \quad\text{在 }\mathscr H .
$$

这是因为减去的 $k_w U h$ 在值域内，$k_w/k_0$ 由条带核公式可见一致有界且两边几乎处处趋一。逐纤维极限于是平方可积，证得 (3)。

## 取边界和移动实参数

对任一具有酉边值的条带内乘子 $T$，定义

$$
      C_{T,s}h(z)=k_s(z)(1-T(z)T(s)^*)h,\qquad
              q_{T,s}(h)=2\pi\|C_{T,s}h\|^2.
$$

相对模乘子满足 $U(s+z)U(s)^*=e^{-isK_W}U(z)e^{isK_W}$，故实平移和 (3) 将 $q_{U_R,s}$ 识别为 (2) 左侧的型。对 $B(z)=e^{i(e^{-z}-e^z)A}$，有

$$
        q_{B,s}(h)=(e^{-s}+e^s)\|A^{1/2}h\|^2 .                     \tag{4}
$$

先取 $A=a$ 标量。交补评价核在 $w=s-iu$ 给出的范数平方为
$(1-e^{-2(e^{-s}+e^s)a\sin u})/(4\pi\sin u)$。此时 $B$ 在边点光滑，$C_{B,s}$ 属于 Hardy 空间。可见于 $k_w(1-B(z)B(s)^*)$ 的两边支配收敛。按 (3) 证明末段的投影论证再用内点评价，所得极限恰为 $\|C_{B,s}\|^2$。谱分解得 (4)，也可先截紧谱再按正交惟一延拓。

若 $G\in T\mathscr H$ 两边有界且在 $s$ 附近 Lipschitz，$h=G(s)$，则

$$
          C_{T,s} h=(1-P_{T\mathscr H})\,[k_s(h-G)] .                 \tag{5}
$$

确实 $k_w(h-G)\to k_s(h-G)$ 在 Hardy 空间，由[边界 (4)](boundary.md#用交内的函数消去评价核的极点)的同一支配。取交补投影再作内点评价即得。每个固定 $R$，取 $\lambda>1$，将 $V_{\lambda,R}$ 对应的外正则小盘乘子乘一枚标量高斯及任一常向量，按[边界的平移余量](boundary.md#留出实平移余量)用越来越窄的实核平滑。因小盘乘子实边酉且强连续，(5) 给出的有限型值向量在物理空间稠密。

## 型的上下极限

若 $h_R\rightharpoonup h$，则

$$
         q_{B,s}(h)\le\liminf_R q_{U_R,s_R}(h_R).
$$

在右侧有界的实现列上取 $C_{U_R,s_R}h_R$ 的弱聚点。[归一化边界 (2)](boundary.md)给乘子和伴随收敛，逐内点评价识别该聚点为 $C_{B,s}h$，即得下盖。

反向，固定 $\lambda>1$ 及 $h\in\operatorname{Dom}A^{1/2}$。对

$$
             F(z)=e^{-(z-s)^2} B_\lambda(z)B_\lambda(s)^*h
$$

取[归一化边界稿](boundary.md)的 $F_R,G_R,G$，先固定一枚小支撑平滑核。$h_R=G_R(s_R)\to G(s)$。由两边一致 $C^1$ 控制及收敛，

$$
             k_{s_R}(h_R-G_R)\longrightarrow k_s(G(s)-G)
                                            \quad\text{在 }\mathscr H .
$$

在极点附近用同一常数上盖，远区有共同指数尾。由 (5) 和投影强收敛，得 $C_{U_R,s_R}h_R\to C_{B,s}G(s)$ 强收敛。最后令平滑核趋单位，$G(s)\to h$ 在 $A^{1/2}$ 图中成立，因为 $B_\lambda$ 的实边值与 $A$ 强对易。按 (4) 取慢对角得恢复列。上下两向合为 Mosco 收敛。具体地，对任一 $g$ 在型上加 $\|x-g\|^2$ 后取极小值，恢复列给上盖，极小点的任意弱极限由下盖必为极限型的唯一极小点，且 $\|x-g\|$ 收敛，故极小点强收敛。这正是 (2) 的预解式收敛。

## 两级的同一恢复列

以 $U_{\pm,R}$ 和 $T_{\pm,R}$ 分别记共同作 $L_R$ 共轭后的 $W,C_\pm$ 和 $C_\pm,D_R$ 两级乘子。由模乘法 $U_R=U_{\pm,R}T_{\pm,R}$ 及 (1) 的正型可加性，

$$
    q_{U_R,s_R}(h_R)=
         q_{U_{\pm,R},s_R}(h_R)
         +q_{T_{\pm,R},s_R}\big(U_{\pm,R}(s_R)^*h_R\big).
                                                                    \tag{6}
$$

两项都是用原楔的同一实推进搬运后再取型。第一项为 $e^{\mp s_R}\|A_{\pm,R}^{1/2}h_R\|^2$，由[单侧条带 (4)](../strip.md)同 (4) 的标量计算。第二项乘子在两条边等于 $U_{\pm,R}^*U_R$，故强且强伴随趋于另一侧的极限乘子，内点同样成立，由有界解析函数按两边 Poisson 积分即可。于是式 (6) 的两项具有弱列下盖，分别为

$$
          e^{\mp s}\|A^{1/2}h\|^2,\qquad
          e^{\pm s}\|A^{1/2}h\|^2 .
$$

下盖之和恰为 (4)。因此上节为左侧取得的同一恢复列已使两种拆法的每一项达到极限。特别 $s=0$ 时，每一级均强预解趋于 $Q_y/4$。这不推出有限 $R$ 的盘荷等于两个截锥荷之和。
