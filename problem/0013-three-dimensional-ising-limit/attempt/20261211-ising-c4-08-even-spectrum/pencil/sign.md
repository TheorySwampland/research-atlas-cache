# 一侧交换子界排除泄漏

本端 Lacia。采用[真长度联络型 (1)–(8)](../ward/connection.md)、02 的[伸缩积分式 (1)–(4)](../../20261211-ising-c4-02-entropy/balance/virial.md)及本端[高质量主项](../crest/phase.md)、[临界矩](../crest/moment.md)、[高能读数 (1)–(3)](../crest/energy.md)的物理候选输入。高能读数中额外的 $Cd=0$、$Cv_1\in L^2$ 将在下文推出。先在有限不变概率上作证明，末节处理 [02 的回归测度](../../20261211-ising-c4-02-entropy/balance/spin.md)。

## 结论

取 $\mathcal V_A=\operatorname{Dom}(1+A)^{1/2}$，$T=i C:\mathcal V_A\to\mathcal V_A^*$ 为斜 Hermitian 型，内积右线性。写
$$
 \begin{gathered}
     H=A-\tfrac14,\qquad P_\epsilon=(1+\epsilon H)^{-1},
                     \quad 0<\epsilon<1,\\
     K[w]=2\Re T(Aw,w)=2\Re T(Hw,w)
                 \qquad(w\in\operatorname{Dom}(1+A)^{3/2}),\\
             \alpha_*=4-\frac{48}{\pi^2+16}>2 .
 \end{gathered}
$$
$K$ 是 $i[A,C]$ 的二次型。下列任一条件都推出 $d=0$，从而 $q_\kappa=0$。

* $K[w]\ge0$ 在上述定义域成立。允许只在该域的图稠密核上验证。
* $C:\mathcal V_A\to\mathcal N$ 图有界，且 $K[w]\ge-\alpha_* \|C w\|^2$ 在上述定义域成立。

事实上可只用一项同时涵盖两者的条件。对每个 $u\in\mathcal V_A$，设
$$
 \boxed{\qquad
   \limsup_{\epsilon\downarrow0}
        \left(K[P_\epsilon u]+\alpha_*
                  \|P_\epsilon^{1/2} T u\|^2\right)\ge0 .
       \qquad}                                                       \tag{1}
$$
这里 $P_\epsilon^{1/2}$ 从 $\mathcal V_A^*$ 连续到角空间 $\mathcal N$，故即使 $C$ 仅为型，括号也是实数。第一种条件显然给 (1)。第二种条件下 $T P_\epsilon u\to Tu$ 且 $P_\epsilon^{1/2}Tu\to Tu$ 均在 $\mathcal N$，也给 (1)。

本页不要求 $C$ 存在自伴实现，或 $A,C$ 强对易。尚未在实际网证明 (1)。与[紧交换子](compact.md)的条件不同，这里允许交换子的正部很大。

## 迹列的符号

有精确的平滑等式
$$
 \begin{split}
    K[P_\epsilon u]
       &=2\Re T(H P_\epsilon u,u)\\
       &=2\Re\langle P_\epsilon^{1/2}H u,
                               P_\epsilon^{1/2}T u\rangle .
 \end{split}                                                         \tag{2}
$$
确实 $u=P_\epsilon u+\epsilon H P_\epsilon u$，而 $H P_\epsilon u\in\mathcal V_A$，所以第一行只去掉斜型对角的实部。第二行由自伴算子 $H$ 的 Hilbert 级对偶直接得到。又
$$
     2\Re\langle P_\epsilon^{1/2}u,P_\epsilon^{1/2}Tu\rangle
            =2\Re T(P_\epsilon u,u)=-\epsilon K[P_\epsilon u].
$$
[角方程 (8)](../ward/connection.md)在 $\mathcal V_A^*$ 给 $H d=2d-3T d$，故
$$
  \boxed{\qquad
       (1+2\epsilon)K[P_\epsilon d]
                       =-6\|P_\epsilon^{1/2}T d\|^2 .
       \qquad}                                                       \tag{3}
$$
$\alpha_*<6$。若 $Td\ne0$，则它在某个 $A$ 的有界谱带上的投影非零，由此 $\|P_\epsilon^{1/2}Td\|$ 在 $\epsilon$ 足够小时有严格正下界。(3) 违反 (1)，故 $Cd=0$。这一步只需要对 $d$ 本身成立的 (1)，系数可另取任意固定的 $\alpha<6$。

以下反设 $d\ne0$，将应力标签一同重标至 $\|d\|=1$。于是 $Ad=9d/4$。按[三半阶约化](../ward/trace.md)及[高能读数](../crest/energy.md)，$\lambda=\sqrt\kappa$，$P$ 表逐长度投到 $d$ 的正交投影，有
$$
      Pv_1=d\,\mathcal H[(1+m^2)^{-1}],\qquad
          B=\frac{\pi}2,\qquad \|Pv_1\|^2=\frac B2 .
$$
此处尚不使用 $Cv_1$ 的额外域。

## 逐 Mellin 频率的实部

取 $D=\lambda\partial_\lambda$，$v=v_1$，使用 02 [伸缩积分式 (3)](../../20261211-ising-c4-02-entropy/balance/virial.md)的真向量
$$
  \mathcal R v=(H-2T(D-1/2))v,\qquad
       \|\mathcal R v\|^2=4\|N_1\|^2=4(2B-J_0)\le4B .              \tag{4}
$$
该式采用全输出换轴。$J_0=\|\mathsf M N_1\|^2\ge B$ 也可由[两位置式 (2)](../../20261211-c4-06-exterior-response/scalar/variance.md)读取。按 02 同稿的角域论证，$v,Dv$ 均在 $L^2(d\lambda;\mathcal V_A)$。这里 $H$ 只作用在角变量上，与质量权 $1+m^2$ 不混用。

令 $\mathcal F$ 表 $v(\lambda)\mapsto e^{x/2}v(e^x)$ 后作 $x=\log\lambda$ 的酉 Fourier 变换，故 $D+1/2$ 对应 $i\xi$。取
$$
       u=\mathcal Fv(\xi),\qquad f=\mathcal F(\mathcal R v)(\xi).
$$
几乎处处有 $u\in\mathcal V_A,\ f\in\mathcal N$，且在 $\mathcal V_A^*$ 中
$$
                 f=(H-2i\xi T)u+2Tu .
$$
以 $P_\epsilon^{1/2} T u$ 配 $P_\epsilon^{1/2} f$，由 (2) 得
$$
 \boxed{\quad
   K[P_\epsilon u]+4\|P_\epsilon^{1/2}Tu\|^2
      =2\Re\langle P_\epsilon^{1/2} f,P_\epsilon^{1/2}Tu\rangle .
   \quad}                                                          \tag{5}
$$
这里 $-2i\xi$ 倍向量与原向量的配对实部为零。

现在固定该 $\xi$。若 $\limsup$ 如 (1)，可逐点选一列 $\epsilon\downarrow0$ 使所写括号下极限非负。因 $4-\alpha_*>0$，由 (5) 及 Cauchy 得 $P_\epsilon^{1/2}Tu$ 在该列上有界。于是 $Tu\in\mathcal N$，先取任意有界 $A$ 谱带得到投影范数的一致上界，再穷尽即可。由此 $H u$ 也属于 $\mathcal N$。故
$$
       (4-\alpha_*)\|Tu\|^2\le 2\Re\langle f,Tu\rangle,
           \qquad \|Tu\|\le\frac{2}{4-\alpha_*}\|f\| .
$$
这里没有对频率作可测选列。$Tu$ 本身在反对偶中可测，其有界角带投影是 $\mathcal N$ 值可测函数，取极限即得 $\mathcal N$ 值可测性。积分及 Plancherel 给
$$
      C v_1\in L^2,\qquad
           (4-\alpha_*)\|Cv_1\|^2\le 2\Re\langle\mathcal Rv,Tv\rangle .
                                                                      \tag{6}
$$
反 Fourier 在 $L^2(\mathcal V_A^*)$ 中还原同一个角型作用，故它是物理正长度上的该枚代表。

## 与高能下界不相容

此时 [换轴主项 (1)–(2)](../crest/phase.md)的额外条件均已具备。记 $U=R_1N$，在质量表示有
$$
     \mathcal R v=2U,\qquad 2T v=E,\qquad
      (1+m^2)U(m)=e+E(m),\qquad \langle e,E(m)\rangle=0 .
$$
这里 $e$ 为质量纤维中对应径向 $d$ 的固定单位向量。由[换轴总能量](../crest/energy.md)及 $\int_0^\infty (1+m^2)^{-1}dm=B$，
$$
  2\Re\langle\mathcal Rv,Tv\rangle
        =2\int_0^\infty\frac{\|E(m)\|^2}{1+m^2}dm
        =2\left(\|(1+\mathsf M^2)^{1/2}N\|^2-B\right)
        =2B .                                                      \tag{7}
$$
同时由[临界矩](../crest/moment.md)和[高能读数 (3)](../crest/energy.md)，
$$
     \|Cv_1\|^2>\frac{\pi^2+16}{24}B
                       =\frac{2B}{4-\alpha_*} ,
$$
与 (6) 矛盾。在只取高能弱下界时，结论仍对每个 $\alpha<\alpha_*$ 有效。

## 不假定一侧界的负方向

若已知 $Cd=0,\ d\ne0$，可直接读出交换子必须有多负。对每个 $\epsilon$ 置
$$
   \mathcal K_\epsilon(v)=\int_0^\infty K[P_\epsilon v(\lambda)]d\lambda,
       \qquad L_\epsilon(v)=\|P_\epsilon^{1/2} T v\|^2 .
$$
两者有限，因为 $P_\epsilon$ 将 $\mathcal V_A$ 有界送到 $\operatorname{Dom}(1+A)^{3/2}$。用 Plancherel 积分 (5) 得到
$$
     \mathcal K_\epsilon(v)+4L_\epsilon(v)
       =2\Re\langle P_\epsilon^{1/2}\mathcal Rv,P_\epsilon^{1/2}Tv\rangle .
$$
若 $Tv\notin L^2$，由穷尽有界谱带知 $L_\epsilon(v)\to\infty$，故 $\mathcal K_\epsilon(v)/L_\epsilon(v)\to-4$。若 $Tv\in L^2$，可直接应用 (7)。两者合为
$$
  \boxed{\quad
      \lim_{\epsilon\downarrow0}\mathcal K_\epsilon(v)
        = 2B-4\|Cv\|^2 < -\frac{\pi^2+4}{6}B .
    \quad}                                                         \tag{8}
$$
此处无穷的平方范数按扩充实数读。(8) 无需逐频率的 (1)，是针对一枚真实波的必要条件。

还有一个容许负部随 $A$ 线性增长的推论。设 $Cd=0$ 且 $C:\mathcal V_A\to\mathcal N$ 图有界。若在与 $d$ 正交的 $\operatorname{Dom}(1+A)^{3/2}$ 向量上有
$$
        K[w]\ge -\beta H[w]+\eta\|Cw\|^2,\qquad
        \eta>-4,\qquad 2+2\beta\le (4+\eta)\frac{\pi^2+16}{24} ,
                                                                      \tag{9}
$$
则 $d=0$。确实，若 $d\ne0$，取 $w=P_\epsilon(I-P)v$ 积分，因 $P$ 约化角型且 $TP=0$，$K$ 的积分仍是 $\mathcal K_\epsilon(v)$。由 02 [伸缩积分式 (2)](../../20261211-ising-c4-02-entropy/balance/virial.md)，
$$
        \int H[(I-P)v]=3B-2\|Pv\|^2=2B .
$$
$P_\epsilon(I-P)v\to(I-P)v$ 在角型图中，故 (8) 迫使 $(4+\eta)\|Cv\|^2\le(2+2\beta)B$，矛盾。特别地，$\beta=\eta=2$ 可用。此例为
$$
       K[w]+2H[w]-2\|Cw\|^2\ge0 .                                 \tag{10}
$$
在 $A,T$ 全部乘积有共同不变光滑核时，(10) 对应真长度的加速度非负。确实 $\mathsf M^2=-(\partial_\lambda+T/\lambda)^2+\lambda^{-2}(H+T^2)$，故
$$
    -[\mathsf M^2,[\mathsf M^2,\lambda]]
        =2\lambda^{-3}\big([H,T]+2(H+T^2)\big)
$$
于内带光滑核。这里不主张光面正能量本身推出加速度非负，也不把该算子等式用在缺少共同核的情形。

## 无穷测度的使用

取 [02 的非固定回归测度](../../20261211-ising-c4-02-entropy/balance/return.md)，采用[真长度中心稿](../residue/center.md)的候选条件。在它的角空间中取 (1)，或者取本页开头两种易用的充分条件之一。迹列本身已在 $\mathcal V_A$ 给出上述角方程，所以 (3) 先推出 $Cd=0$。再按中心稿取一个非零有限不变片。该片的中心投影在长度表示中为常角投影，约化 $A,C$ 两型，故也约化 $H,P_\epsilon$。于是 (1) 在该片的角空间保持，重标该片为不变概率不影响此条件。现在可用有限片上的 (4)–(7) 及高能下界，排除该片非零的 $d$。无限测度上没有直接把纯剪切列当成平方可积的向量。

**剩余问题。** 条件 (1) 是一侧的角交换子界。一个实际非零泄漏必须在迹方向违反系数小于六的界，或在 $Cd=0$ 后于剪切角波的某些 Mellin 频率违反系数 $\alpha_*$ 的界。没有从位置速度饱和单独证明该不等式。
