# 磁点源的额外方向或逆平方估计失效

ising-03，Lacia。2026-12-12 UTC。采用[速度 (1)–(2)](speed.md)的实际切线、同一增广网及全部候选前提，另用 02 [热核 (2)](../20261211-ising-c4-02-entropy/heat.md)至 07 [有限传播 (3)](../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)所给的 $\cos(t M)$ 对 $\Lambda$ 的有限速度。只在翻号奇的内部空间工作，亦可全程再取保轴横反射偶部。$\Lambda^{-1}$ 的域限在 $\ker\Lambda$ 的正交补上，不把其取为零的伪逆用于不等式。不需要预设 $\ker\Lambda=0$。

## 两种损失

沿用 $G=G_q=H+q,\ H=M^2,\ \Phi=J1,\ w=w_q=G^{-1}\Phi,\ v=v_q$。令
$$
     A_q=\overline{\Lambda G},\qquad
     P_q=\mathbf1_{\ker A_q},\qquad L_q=A_q A_q^*,\qquad
     \nu_q(I)=\|\mathbf1_{I}(L_q)\Lambda w_q\|^2 .
$$
这里的 $\nu_q$ 只作本页的一枚谱测度。则 $\nu_q(\{0\})=0$ 且
$$
 \boxed{\quad
       \|v_q\|^2=\|P_q v_q\|^2+
             \int_{(0,\infty)}\frac{d\nu_q(\lambda)}{\lambda} .
       \quad}                                                      \tag{1}
$$
因而 C 失败时有一枚实际切线，在 $q=1$ 满足下列至少一项。

* **额外点源。** $y=P_qv_q\ne0$，$y\perp w_q$，$\langle y,G^{-1}w_q\rangle=\|y\|^2$，且 $G y$ 在下面 (4) 的余弦意义为点源。特别这个方向能在单磁压缩中被测到。
* **磁列逆矩严格偏大。** $\nu_q$ 满足
  $$
               \int_{(0,\infty)}\frac{d\nu_q(\lambda)}{\lambda}
                        >\frac{\|\Lambda w_q\|^2}{8q} .              \tag{2}
  $$
  尤其 $\nu_q((0,8q))>0$。可以取 $\epsilon>0$ 与
  $z=\mathbf1_{[\epsilon,8q-\epsilon]}(L_q)\Lambda w_q\ne0$，使 $f=\Lambda z$ 满足
  $$
           f\in\operatorname{Dom}H\cap\operatorname{Dom}\Lambda^{-1},
             \qquad
           \boxed{\quad \|G_q f\|^2<8q\|\Lambda^{-1}f\|^2 .\quad}    \tag{3}
  $$
  这里使用**同一列产生的**试探向量，严格式 (2) 比仅有低谱质量更强。

按速度稿 (2) 可将结论改为在所选非固定回归测度的正测度集上，逐条切线至少一项成立。无需先将两类分支各自分解成不变集。另一方面，若每枚切线 $P_1v_1=0$，又有 (2) 的反向弱不等式，即得完整 C。更一般地可把右侧再扣掉 $\|P_1v_1\|^2$ 而不用前一个假设。

## 闭算子

对 $\gamma=1,1/2$，$\Lambda G^\gamma$ 先定义在 $G^{-\gamma}\operatorname{Dom}\Lambda$ 上，稠密因为 $G^{-\gamma}$ 有界且单射。其伴随恰为 $G^\gamma\Lambda$。确实若 $\langle y,\Lambda w'\rangle=\langle z,G^{-\gamma}w'\rangle$ 对每个 $w'\in\operatorname{Dom}\Lambda$ 成立，则 $y\in\operatorname{Dom}\Lambda,\ \Lambda y=G^{-\gamma}z$，反向直接成立。

为证伴随的稠密性，先取长度支在 $[a,b]\Subset(0,\infty)$ 的输入 $y$。对 $\Lambda y$ 作
$$
            \int_{\mathbb R}\chi_\epsilon(t)
                             \cos(tM)\Lambda y\,dt=:h_\epsilon ,
$$
核为实偶光滑近似单位，支于 $|t|<\epsilon<a/2$。所得 $h_\epsilon$ 在全部质量幂域，长度支在 $[a/2,b+\epsilon]$，且趋于 $\Lambda y$。因此 $\Lambda^{-1}h_\epsilon$ 趋于 $y$ 且属于伴随的域。此类输入与 $\ker\Lambda$ 张成稠密子空间，后一空间已在伴随域内。故两乘积都可闭。

有 $G^{-\gamma}\Phi\in\ker\overline{\Lambda G^\gamma}$。为避免直接在负图上作用 $\Lambda$，取偶 Schwartz 函数 $\phi$，$\phi(0)=1$，Fourier 支在 $[-1,1]$。令 $\Phi_R=J[\phi(m/R)]$。由 t16w [余弦支撑与质量上盖 (1)–(2)](../20261211-conformal-locality/light/scalar.md)，当 $R\ge1$，
$$
        \|\Lambda\Phi_R\|\le R^{-1}\|\Phi_R\|
                        \le C_\phi R^{\delta_+-1}\to0 .
$$
$G^{-\gamma}\Phi_R\to G^{-\gamma}\Phi$ 由支配收敛。故 $A_qw_q=0$，同时得到速度稿 (3) 所用的半次方版本。又 $G^{-1}w_q$ 在初始域内，因为 $w_q\in\operatorname{Dom}\Lambda$。故 $A_qv_q=\Lambda w_q$。

现在由 $A_q$ 的极分解，$L_q$ 在 $\overline{\operatorname{ran}A_q}$ 上与 $A_q^*A_q$ 在 $(1-P_q)\mathscr K$ 上酉等价，且 $\Lambda w_q$ 对应 $(A_q^*A_q)^{1/2}v_q$。即得 (1) 与零谱点的断言。若速度判据失败，(1) 给二分。第二项发生时，$z$ 属于 $\operatorname{Dom}A_q^*$，故 $f\in\operatorname{Dom}G$。由于 $\ker\Lambda\subset\ker A_q^*$，$z\perp\ker\Lambda$，于是 $\Lambda^{-1}f=z$。取 $L_q$ 在 $z$ 上的期望得 (3)。

## 点源与单磁压缩

给 $y\in\ker A_q$，把 $\eta=G_q y$ 作为 $\operatorname{Dom}H$ 的反对偶。对任意偶 Schwartz 函数 $\phi$，有
$$
 \boxed{\qquad
    \operatorname{supp}\widehat\phi\subset[-R,R]\quad\Longrightarrow
          \mathbf1_{\{\Lambda>R\}}\phi(M)\eta=0 .
         \qquad}                                                    \tag{4}
$$
此步由 08（t178，2026-12-12 08:58 UTC）在讨论中指出。取初始域列 $y_n\to y,\ \Lambda G_q y_n\to0$，则 $\phi(M)G_q y_n\to\phi(M)\eta$。在长度大于 $R+\epsilon$ 上，按有限传播只可来自输入长度大于 $\epsilon$，其范数至多 $\|\phi\|_\infty\|\Lambda G_q y_n\|/\epsilon$。先令 $n\to\infty$ 再令 $\epsilon\downarrow0$。

这个点源族作为分布空间与 $q$ 无关。具体对 $p>0$，
$$
   \ker A_p=G_p^{-1}G_q\ker A_q ,
$$
因为有界可逆的质量乘子 $G_p^{-1}G_q$ 识别两份初始域，且不改 $\Lambda G$ 的输出。下式也给出**只排磁波可见的核**所需的范围，
$$
 \boxed{\qquad
     P_p v_p=0\quad(\text{每个 }p>0)
      \ \Longleftrightarrow\
     J^*(\ker A_q)=\operatorname{span}\{(m^2+q)^{-1}\}.
       \qquad}                                                     \tag{5}
$$
在右端只需一个 $q>0$ 成立。确实给定 $y\in\ker A_q$，写 $y_p=G_p^{-1}G_q y$，则
$$
   \frac{d}{dp}\frac{\langle y_p,w_p\rangle}{F_2(p)}
                  =-\frac{2}{F_2(p)}\langle y_p,v_p\rangle .
$$
左侧的标量函数若为常数 $c$，直接代入有
$$
        \int\frac{\overline{(J^*y)(m)}(m^2+q)-c}
                       {(m^2+p)^2}\,d\rho_X(m)=0
                                  \qquad (p>0).
$$
在 $p=q$ 对应的带权测度总变差有限，由 Cauchy 不等式即可。取全部 $p$ 导数于 $q$，则该带权测度按 $(m^2+q)^{-1}$ 推到紧段后所有矩为零。因此 $J^*y=\bar c/(m^2+q)$，由 $w_q\in\ker A_q$ 得右端等号。反向同一计算。特别，单独附加不可见的点源直和不构成第一项的反例。

## 强条件的边界

如在整个扇区排除 (3)，且对所有 $q$ 成立，这等价于
$$
   \|H f\|\|f\|+\|M f\|^2\ \ge\ 4\|\Lambda^{-1}f\|^2
          \quad(f\in\operatorname{Dom}H\cap\operatorname{Dom}\Lambda^{-1}).
                                                                    \tag{6}
$$
确实对 $\|G_q f\|^2/(2q)$ 取下确界，零质量时允许在端点取极限。这个全空间版本应慎用。03 与 08 在讨论中各自注意到，抽象半轴 Dirichlet $H=-\partial_r^2,\ \Lambda=r$ 上，$f=r e^{-\sqrt q r}$ 有 $G_q f=2\sqrt q e^{-\sqrt q r}$，比值为 $4q$。把这一份直和到标准磁列旁会破坏 (6)，但不会改变 (2)。这里没有把抽象直和当成物理网。

**缺口。** (4) 是质量波的支撑，尚未推出混侧乘积的真实局域性。即使解决 (5)，还要控制 (2) 中指定磁列的逆一次矩。
