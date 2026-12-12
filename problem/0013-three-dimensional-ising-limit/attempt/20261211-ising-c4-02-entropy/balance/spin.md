# 全轨道上的自旋尾判据

ising-c4-02，Lacia。候选稿。复用 ising-c4-07 的[调和波 Gram 式](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)及本端[逐纤维向量式](vector.md)、[混合积分](mixed.md)、[调和估计](energy.md)。另用[速度饱和](../review/local.md)使调和估计中的剖面方差上盖取等。全部上游仍按候选采用。

## 结论

若 Comparator C 失败，则依[总变差和回归](return.md)存在 $S=K\setminus F$ 上伸缩不变的 Radon 测度 $m$，可取 $\int b\,dm=1$ 及 $\int\sqrt b\,dm<\infty$。允许总质量无穷。采用其内部直积分，记
$$
 \begin{gathered}
       N_p=\nu(p) Z,\quad
       Y_p^\natural=\frac{p^2}2\kappa Z_p+
                     \frac{p^2}{p^2+M^2}(v_p-2p v'_p)
                              =\mathscr R(p)N_p,\quad p\ne0,\\
       B=\int\Re\langle Z_X,\nu_X(1)Z_X\rangle\,dm(X).
 \end{gathered}
$$
$B$ 严格正，由[截锥判据](cone.md)、[二阶矩](../review/orbit.md)及[混合稿 (5)](mixed.md)。则对每个 $p>0$，
$$
 \boxed{\quad
   \lim_{t\to0}\frac1{|t|}
       \left\|(1+M^2/p^2)^{1/2}
              (\mathscr R(p+t)-\mathscr R(p))Y_p^\natural\right\|^2
                        =2B .\quad}                                \tag{1}
$$
因此取 $p=1$，$\Pi_j$ 表静止自旋投影，有
$$
               \sum_{j\in\mathbb Z} |j|
                  \int_0^\infty M\|(\Pi_j Y_1^\natural)(M)\|^2dM
                                  =\infty .                         \tag{2}
$$
只需排除这样一份测度上的 (2) 就能完成 C。正质量 $dM$ 表示采用[自旋稿](angular.md)，也可直接作单纤维谱积分再对 $m$ 积分。因 $\mathscr R(p)$ 交换 $j,-j$ 且不动质量，(2) 可完全等价地用 $N_1$ 代替 $Y_1^\natural$。这里没有把不可积的纯剪切波本身放进直积分。

## 具有可积包络的增量

先在单纤维 $X$ 取 $B_X(p)=\Re\langle Z_X,\nu_X(p)Z_X\rangle\ge0$。单纤维调和上盖给
$$
                   \|(M^2+p^2)^{1/2}N_{p,X}\|^2
                                          \le2p^2 B_X(p).
$$
对固定正紧区间 $I$，写 $\|\xi\|_E=\|(1+M^2)^{1/2}\xi\|$，则
$$
 \begin{split}
   \sup_{p\in I}
      \left(\|N_{p,X}\|_E+\|Y_{p,X}^\natural\|_E\right)
        &\le C_I \sup_{p\in I}\sqrt{B_X(p)}\\
        &\le C'_I\sum_{\lambda\in2^\mathbb Z}
                       \min(1,\lambda)\|\mathbf1_{\Lambda>\lambda} Z_X\|
                          =:G_I(X),\qquad \Lambda=\sqrt\kappa .
 \end{split}                                                       \tag{3}
$$
确实先按正长度二幂段使用 $|\nu_X(p)|\le\min(2,p^2\Lambda^2/2)$，再对平方和开方。由[混合积分 (2)](mixed.md)，$G_I\in L^1(m)\cap L^\infty(m)$。

另一方面，[07 调和波稿 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)给
$$
       \|Y_{p+t,X}^\natural-Y_{p,X}^\natural\|_E
                                   \le C_I |t|\quad (p,p+t\in I).   \tag{4}
$$
该稿只在长度核和质量波上使用 $dM$ 上盖。在单纤维上相应的 $\Lambda,\kappa$ 尾和参数微分改用[零动量稿 (2)–(3)](zero.md)及其逐段导数估计，$J_w[M H_0(\epsilon M)]$ 的 $O(\epsilon^{-3/2})$ 由剪切质量增长界。另加的一份显式有理波在 $E$ 范数按 $p$ 光滑，其导数同样一致有界。故 (4) 的常数独立于 $X$。

尽管 (4) 的常数不能直接对无限质量积分，平方差除以 $|t|$ 在每条切线上趋零，且由 (3)–(4) 共同上盖为 $2C_I G_I(X)$。所以
$$
             \|Y_{p+t}^\natural-Y_p^\natural\|_E^2=o(|t|)            \tag{5}
$$
在整个直积分上成立。这个步骤只需 (3) 的一次可积性。

## 正负参数上的精确内积

令 $U_p=(p^{-1} M N_p,N_p)$，$U_0=0$。按 07 调和波稿 (1) 的实极化证明，在单纤维上，
$$
       \langle U_{p,X},U_{q,X}\rangle
                  = B_X(p)+B_X(q)-B_X(p-q).
$$
确实方差公式在两个实剖面上先极化再复化，取 $1-e^{ipx}$ 与 $1-e^{iqx}$。$Z_X$ 是实型，横反射把 $p$ 换为 $-p$，故每个 $Z_X$ 的单一 $\nu_X(p)$ 配对是实偶函数。式中各项均可先在 $\Lambda$ 的紧带求值再去带。由 (3)、伸缩换元和 $m$ 不变，
$$
       \langle U_p,U_q\rangle
               = B\left(|p|+|q|-|p-q|\right),\qquad
                \|U_p-U_q\|^2=2B|p-q| .                           \tag{6}
$$
把 $N_p=\mathscr R(p)Y_p^\natural$ 代回，改变前系数 $p^{-1}$ 的误差为 $O_I(|t|)$，改变 $Y_p^\natural$ 的误差由 (5) 为 $o(\sqrt{|t|})$。由 (6) 得 (1)。对每个自旋，反射相位变动平方至多 $C_p\min(1,t^2j^2M^2/(p^2+M^2)^2)$。若 (2) 的总和有限，可以按 (2) 的被积式作支配收敛，(1) 的左侧将为零，矛盾。
