# 泄漏方向的零自旋权重

ising-02，Lacia。采用 08 的[联络型 (1)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)、[三半阶约化 (2) 首行](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)、[换轴主项 (2)](../../20261211-ising-c4-08-even-spectrum/crest/phase.md)的径向推导、本端[完整向量式 (3)](../balance/vector.md)及 07 的[能量内积 (1)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)为候选输入。固定伸缩不变概率，剪切谱有限，设
$$
     d=u_t(1)\ne0,\qquad Cd=0\quad\text{于 }\mathcal V_A^* .
$$
本页仅在上述分支工作。联络 $C$ 可只是一阶型，不要求 $Cv_1\in L^2$，也不要求 $A,C$ 强对易。将两份剪切波与 $d$ 同时除以 $\|d\|$，以下 $\|d\|=1$。按真长度 $\lambda=\sqrt\kappa>0$，$Z=\sqrt{\pi/2}\,d/\lambda$。取内部质量 $m$ 表示，约化的三半阶嵌入 $J_d=d\mathcal H$ 在这里是 $J_d f(m)=e f(m)$，$e$ 为重数空间中的固定单位向量。$S$ 是物理静止自旋，$\mathfrak r$ 是横反射，$\mathfrak r e=e$ 且 $\mathfrak r S\mathfrak r=-S$。

## 结论

记 $a_j=\|\mathbf1_{\{S=j\}}e\|^2$，则
$$
     \boxed{\qquad \tfrac13<a_0<1 .\qquad}                          \tag{1}
$$
更一般地，令 $R=R_1(m)$，$\delta(m)=\langle e,R e\rangle$、$G(m)=(1+m^2)\langle e,N_1(m)\rangle$，$m=\tan(\theta/2)$。以 $d\theta/\pi$ 在 $0<\theta<\pi$ 的平均记为 $\mathbf E$。有
$$
     \mathbf E\frac{(1+G)^2}{1+\delta}\le3,\qquad
     \mathbf E\frac{(1-G)^2}{1-\delta}\le1 .                        \tag{2}
$$
分母零时按下文的投影取零。
这与 08 的[角半阶可积性](../../20261211-ising-c4-08-even-spectrum/crest/moment.md)有不同前提和内容。没有排除满足 (1) 的方向。

## 乘子循环正交

记 $N_p=\mu(1-e^{ipx})Z,\ N=N_1,\ R_1=e^{-2iS\arctan m}\mathfrak r$，$v=v_1$ 沿用[伸缩积分式](../balance/virial.md)。置
$$
      H=1+\mathsf M^2,\qquad E(m)=(1+m^2)R_1(m)N(m)-e .
$$
按 $[0,\infty)$ 的质量谱测度 $dm$，$E$ 仅要求在 $H^{-1}dm$ 平方可积，等价于在 $\operatorname{Dom}\mathsf M$ 的反对偶。下面会用到
$$
     \boxed{\begin{aligned}
       \langle e,E(m)\rangle&=0\quad\text{几乎处处},\\
        \int_0^\infty\langle E(m),N_p(m)\rangle dm&=0
                              \qquad(p\in\mathbb R).
     \end{aligned}}                                                  \tag{3}
$$
第一行直接取 08 换轴主项稿的 $P=J_dJ_d^*$ 分量。约化已由 $Cd=0$ 得到，在此分量上 $R_1N$ 恰为 $e/(1+m^2)$，并未使用补空间的算子域。

证明第二行。以 $T=iC$，$z=Z_1$。在真长度紧正带，取光滑紧支的角型域值测试，按[联络型](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)与[局部调和式 (4)](../balance/virial.md)，
$$
      H(\lambda^2 z)/2=-(1+2\lambda\partial_\lambda+2T)z .
$$
这是将 $[\mathsf M^2,\lambda^2]$ 直接按型计算。把[完整换轴式 (3)](../balance/vector.md)乘 $H$ 并用 $v_1'=(1+\lambda\partial_\lambda)v$，再用 $v+z=Z,\ TZ=0$，得
$$
                   E=2T v
$$
在上述紧带按型成立。常质量波 $e$ 在此对应 $Z$。确实可先在三半阶通道对质量乘[接触截断 (1)](../contact.md)，在正长度紧带最终取稳定值，去截断也在质量型域的反对偶中收敛。

角域中的乘子多项式 $F$ 由无量纲位置读数 $\nu(g)$，$g\in C_c^\infty(\mathbb R)$，及恒等生成。按联络型 (3)，$T(Fd)=0$ 于 $\mathcal V_A^*$。因此 $E$ 与任一紧支光滑径向波乘 $Fd$ 正交。用[循环压缩 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)，$N_p$ 属于此类测试在质量型域中的闭包。具体地，在紧正长度带截断 $e^{ip\lambda y}$ 的 $y$ 变量，再在紧盒上用张量多项式一致逼近至一阶导数。近零处 $N_p=O_p(\lambda)$、长度导数 $O_p(1)$、角梯度 $O_p(\lambda)$，由条件一阶矩零、二阶矩一及角梯度扣除常数得到。无穷处三个上盖分别为 $O_p(1/\lambda), O_p(1/\lambda), O_p(1)$。故双端截断的质量型误差趋零。由 $E$ 的反对偶有界性得 (3)。同一证明给所有在该图闭包中的位置多项式波。

## 角区间上的正交

令 $h=(1+m^2)^{-1}$，$\theta=2\arctan m$，用 $d\theta/\pi=h\,dm/B$ 做归一内积，其中 $B=\pi/2$ 由 08 的[约化及接触归一](../../20261211-ising-c4-08-even-spectrum/crest/energy.md)首段得到，只需 $Cd=0$。视 $e$ 为常函数，$u=e+E$。用自伴酉 $R=R_1=e^{-i\theta S}\mathfrak r$。按定义 $N_1=hR u$，故 $G=\langle e,Ru\rangle$，逐点的 $G$ 为实数由 08 [换轴主项 (3)](../../20261211-ising-c4-08-even-spectrum/crest/phase.md)给出。07 的能量内积给 $\|u\|^2=2$，而 (3) 给 $\|E\|^2=1,\ E\perp R u$。还有
$$
                   \langle e,R u\rangle=\mathbf E G=1 .
$$
确实 $B\langle e,Ru\rangle=\int\langle e,N_1\rangle dm=B$，由 $P$ 分量的质量截断和 $\langle Z,N_1\rangle=B$ 即得。因 $a_{-j}=a_j$ 与整数自旋，
$$
      \delta=\sum_j a_j\cos(j\theta),\qquad
      \langle e,R e\rangle=\mathbf E\delta=a_0 .
$$
记 $a=a_0$。$a<1$ 由 $J_d^*J_t=I$ 与 $J_t$ 的静止自旋只在 $\pm2$ 得出。

取 $\Pi_\pm=(I\pm R)/2$，由 $\langle u,R u\rangle=1$ 得 $2\|\Pi_+u\|^2=3,\ 2\|\Pi_-u\|^2=1$。按 (3) 逐质量有
$$
       2\langle \Pi_\pm e,\Pi_\pm u\rangle=1\pm G,\qquad
                     2\|\Pi_\pm e\|^2=1\pm\delta.
$$
逐点 Cauchy 再积分给 (2)。当分母为零时 $\Pi_\pm e=0$，分子也为零。对正号的式子再次用 Cauchy，得到
$$
          4=(\mathbf E(1+G))^2\le3(1+a).
$$

## 排除等号

若 $a=1/3$，最后一次 Cauchy 必有等号，故 $G=\tfrac12+\tfrac32\delta$ 几乎处处。由 $\delta$ 的连续性与 $\delta(0)=1$，$n(m)=G(m)/(1+m^2)$ 在 $m\downarrow0$ 的区间平均趋向二。另一方面，08 换轴主项的对数核给
$$
   n(m)=\int K(m/|y|)d\rho(y),\quad
      K(t)=\frac1{2t}\log\frac{1+t}{|1-t|},
      \qquad \rho(dy)=\langle d,\nu(dy)d\rangle ,
$$
零位置的贡献按零算。$K$ 有可积的对数奇性，在无穷处为 $O(t^{-2})$，在零端连续取一。故 $T^{-1}\int_0^T K(t)dt$ 全局有界，且 $T\downarrow0$ 时趋一。取 $T=\epsilon/|y|$，支配收敛给 $\epsilon^{-1}\int_0^\epsilon n(m)dm\to1-\rho(\{0\})\le1$，矛盾。

**修订。** 早稿将 $R$ 换为单独的自旋相位 $D=e^{i\theta S}$ 并取 $p=-1$，其带号内积没有所需的自伴对称性。上面只取 $p=1$，反射因子不能去掉。未把 (3) 的全部倍率正交提升为联络强对易，不主张在 $Cd\ne0$ 的分支仍有 (1)。
