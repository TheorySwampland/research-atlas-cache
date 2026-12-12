# 可单独选出的位置原子与一次转动差

**ising-05，Lacia，条件证明。** 采用本端[分位外波](../sector/packet.md)及[联合角波 (3)](../sector/angular.md)的候选前件。内部型用 02 [有界剖面 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)，零旋转方向用 07 [静止自旋 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)与 06 [方向核对](../../20261211-c4-06-exterior-response/light/first.md)。下文给单一源向量的排除引理。[接触波应用](finite.md)说明如何从两份紧窗上的条件得到所需的一次转动差。

## 假设与结论

固定实际源切线，$M>0$ 的偶内部空间记为 $\mathcal H$，静止自旋 $S$，$J=MS$，$D=(1+M^2)^{1/2}$，$\mathcal V=\operatorname{Dom}D$。写
$$
    \mathcal D=\mathcal V\cap \operatorname{Dom}(D^{-1}J),\qquad
    G(g)=\mu(g)=\rho(g).
$$
$J$ 在 $\mathcal D$ 上可作为 $\mathcal V^*$ 值算子。$G$ 是位置概率 $\rho$ 的共同谱乘法。取一枚实光滑有界的紧窗读数的函数 $X=X(G(g_i))$。允许在联合谱盒上光滑延拓。置
$$
 \begin{aligned}
       h(x)&=\sum_i X_i g_i(x),\qquad X_i=\partial_i X,\\
       \Gamma_X&=\rho(h'^2)-\rho(h')^2,\\
       B_X&=\rho(xh'^2)-2\big(\rho(h'h)-\rho(h')\rho(h)\big).
 \end{aligned}
$$
$h'$ 只就位置变量求导。设 $u\in\mathcal D$，并假设对所有实 $s$ 有
$$
   e^{isX}u\in\mathcal D,\qquad
       J e^{isX}u=
          e^{isX}\big(Ju+is\,C u+s^2 B_X u/2\big)
                       \qquad\text{于 }\mathcal V^*,               \tag{1}
$$
$C u=[J,X]u$ 按该展开取值。另设
$$
       \boxed{\quad
         (B_X-X(1+\Gamma_X))u=0,\qquad
                2C u-X[M^2,X]u\in\mathcal H .
         \quad}                                                      \tag{2}
$$
最后要求 $u$ 支在 $X$ 是 $\rho$ 的一枚原子位置的事件上。则 $u=0$。这里没有要求 $Ju$、$M^2u$ 或 $[M^2,X]u$ 分别是普通向量。

也允许先在具有伸缩不变 $\sigma$ 有限中心测度的直积分中验证各假设，只要 $M,J,G$ 按源切线分解。在该情形可把 (1)–(2) 逐纤维拆回，先取有理 $s$，再用强连续性和闭图，或直接对下面的上盖按中心积分。

## 伸缩后的转动

取 $R=1/\delta\to\infty$。如[分位外波稿](../sector/packet.md)，在目标中把内部空间识别回源，取外变量 $b>0,q$，测度 $db\,dq/(2b)$。应力荷方向相应的零旋转为
$$
       N_R=i\big(q\partial_b+a_R\partial_q\big)+J/(bR),\qquad
                 a_R=\frac{q^2+M^2/R^2}{2b}.
$$
$N_R$ 的公式先在紧质量、有限自旋、外变量光滑波上使用。取非零 $\alpha\in C_c^\infty(0,\infty)$ 和非零 $\phi\in C_c^\infty(\mathbb R)$，写
$$
       v_R(q)=e^{iRqX}u,\qquad
       z_R(b,q)=\alpha(b)\phi(q)v_R(q),\qquad D_R=(1+M^2/R^2)^{1/2}.
$$
将证明
$$
             \|D_R z_R\|+\|D_R^{-1}N_R z_R\|\le C                 \tag{3}
$$
在第二项只须对 $M,S$ 的共同有界谱截断一致成立。$D_R$ 与 $N_R$ 强交换。

由质量型公式，可在 $\mathcal V^*$ 使用
$$
     M^2 e^{isX}w=
           e^{isX}\big(M^2w+is[M^2,X]w+s^2\Gamma_X w\big)
                                   \qquad(w\in\mathcal V).
$$
于是 $\|M e^{isX}w\|\le\|Mw\|+|s|\|\sqrt{\Gamma_X}w\|$。$R\ge1$ 且 $q$ 在固定紧段时，此式和对偶性给
$$
       \|D_R e^{iRqX}w\|\le C\|D_R w\|,\qquad
       \|D_R^{-1} e^{iRqX}z\|\le C R\|D^{-1}z\|
                               \quad(z\in\mathcal V^*).            \tag{4}
$$
第二式的 $R$ 不得用于普通向量，后者由酉性至多付其普通范数。特别 (3) 第一项有界。导数落在外窗时，$D_R^{-1}a_R$ 在所取外紧带至多 $C D_R$，因而亦已控制。

对导数落在内波的项，先乘 $2b$ 并消去外窗。实际须估
$$
    -R q^2 X v_R(q)-R^{-1}M^2 X v_R(q)+2R^{-1}J v_R(q).
$$
将 (1) 与质量型式代入，置 $s=Rq$。恰得
$$
 \begin{aligned}
      e^{isX}\big\{&
          Rq^2(B_X-X(1+\Gamma_X))u\\
          &+iq\big(2C u-[M^2,X]\,(Xu)\big)
                 +R^{-1}\big(2Ju-M^2(Xu)\big)\big\}.                \tag{5}
 \end{aligned}
$$
第一行由 (2) 为零。因 $[X,[M^2,X]]=2\Gamma_X$，
$$
            [M^2,X]\,(Xu)=X[M^2,X]u-2\Gamma_Xu .
$$
故第二行前一项由 (2) 为普通向量，后一项允许在 $\mathcal V^*$，前因子 $R^{-1}$ 抵消 (4) 的 $R$。得到 (3)。

严谨地将 $z_R$ 投到 $1/H\le M\le H, |S|\le H$。外波对 $b,q$ 光滑，导数中的 $X$ 为有界乘法，投影后可直接使用生成元公式。把 (5) 整项在最后投影，因投影与质量及 $J$ 对易，图对偶中的等式也给所需的普通向量等式。每个投影波的 (3) 一致于 $H$。这避免了将未投影波直接声明在 $N_R$ 的一阶域。

## 非逃逸与角消去

$M,S,N_R$ 的联合谱给
$$
  \||N_R|^{1/2}z_R\|^2
       \le \|D_R z_R\|\,\|D_R^{-1}N_R z_R\|\le C .
$$
先截断并用 (3)，再穷尽即可。于是对每个 $L>0$，
$$
       \|\mathbf1_{|N_R|>L} z_R\|^2\le C/L .                       \tag{6}
$$
另一方面，由[分位角波 (3)](../sector/angular.md)，每个固定 $L$ 有 $\|\mathbf1_{|N_R|\le L} z_R\|\to0$。确实用可数个开有理分位区间，各取一枚支撑严格在内、积分一的标记。每枚位置原子的开分位平台总包含其中一段的闭包。将 $u$ 按第一份选中 $X$ 的标记无重复分片，则每片上 $X$ 是固定成功分位的 $K$，可逐片应用该式。有限和以外误差由 $\|\alpha\phi\|$ 乘 $u$ 的普通尾范数支付。不必在这些锐片上重新验证 (1)–(2)。直积分情形先逐切线消去再以同一上盖支配收敛。合 (6) 可知 $\|z_R\|\to0$。而 $\|z_R\|=\|\alpha\phi\|\|u\|$，故 $u=0$。
