# 零质量边界的带号角向内积

使用 [调和内积](../wave/gram.md)、[正则性](../wave/regular.md)、[应力插入的传递](../wave/transfer.md) 与[换轴向量式](../global/vector.md) 的候选前提。用同一伸缩不变概率的增广网。令 $Z=J_t1$，仅在 $\Lambda=\sqrt\kappa>0$ 的紧带上解读，$N_p=\nu(p)Z$，$W_{p,r}=\nu(p)Z_r$。$\nu(p)=I-m(e^{ipz})$，$m$ 为内部测度乘子。$J=MS$ 的号取[自旋稿 (2)](spin.md)。在静止点 $k=0$，$J/M=(N-G)/\sqrt2$ 将空间 $(x,y)=((v-u)/\sqrt2,y)$ 变到 $(x-\theta y,y+\theta x)+O(\theta^2)$。因此 $e^{i\theta S}t=\cos(2\theta)t+\sin(2\theta)w$，$St=-2i w$。在 [任意自旋行](../global/angle.md) 的正行上 $S$ 为 $+j$，故换轴反射 $\mathscr R(s)$ 满足
$$
                 \mathscr R'(s)=\frac{2iJ}{s^2+M^2}\mathscr R(s) .
$$
该式先限在有限自旋、正质量紧带。下文 $E$ 图范数是 $\|(1+M^2)^{1/2}v\|$。

## 结论

对 $p,q$ 非零，按两变量分布读，有
$$
 \boxed{\quad
    2i\langle N_p,J N_q\rangle
       =-p q B\,\operatorname{sgn}(q-p)
               +\frac{q-p}{p q}\langle M N_p,M N_q\rangle .
       \quad}                                                       \tag{1}
$$
$B$ 与[调和内积 (1)](../wave/gram.md) 相同。左侧先分别在 $p,q$ 用离开零点的紧支光滑窗磨光，再作带号半阶配对。此式未断言任一未磨光 $N_p$ 在自旋半阶域，也不提供无符号的一阶矩。

## 参数磨光给自旋图收敛

对 $\rho\in C_c^\infty(\mathbb R\setminus\{0\})$，有
$$
 \int\rho(p) W_{p,r}\,dp\longrightarrow\int\rho(p)N_p\,dp
     \quad\text{于 } \operatorname{Dom}M\cap\operatorname{Dom}|J|^{1/2}
                  \quad(r\to0,\ r\ne0).                           \tag{2}
$$
在每个固定正、负紧段，$W_{p,r}\to N_p$ 于 $E$ 图中一致成立。普通范数用 $\|v_r\|=O(\sqrt{|r|})$，质量项用[正则性 (4)](../wave/regular.md)关于第二参数的 $C |r|^{-1/2}$ 导数界，按伸缩与反射换元。

在 $P=\mathbf1_{|S|>2}$ 上，写
$$
   P W_{p,r}=\mathscr R(p+r)P X_{p,r},\qquad
   X_{p,r}=\frac{p^2}{r^2}\nu(r)Z_p .                               \tag{3}
$$
由[向量式 (1)](../global/vector.md)，所去的是低自旋中的真实应力项。$X_{p,r}$ 及其 $p$ 导数在 $E$ 图中一致有界。先对实部与虚部分别取 $g(z)=(1-\cos(rz))/r^2$ 与 $\sin(rz)/r^2$，二者满足
$$
 |g(z)-g'(0)z|\le C z^2,\qquad |g'(z)-g'(0)|\le C |z|.
$$
质心为零，故 $|m(g)|\le C\kappa$。用 [02 调和式 (1)](../../20261211-ising-c4-02-entropy/harmonic.md) 和导数方差界得到 $m(g)Z_p$ 的 $E$ 图上盖。对 $\partial_p Z_p$ 在[正则性 (4) 的导数证明](../wave/regular.md#绕开真实应力余项求导)中保留 $\Gamma_g\le C\kappa$，得到
$$
 \|(M^2+p^2)^{1/2} m(g)\partial_p Z_p\|^2
    \le C\|\Lambda\partial_p Z_p\|^2
       +2|p|\,\|m(g)Z_p\|\|m(g)\partial_p Z_p\|.
$$
长度核在 $p$ 离零时给 $\Lambda,\kappa$ 各次所需导数界，故一致于 $r$。每个固定 $r$ 的 $E$ 图微分由同一差商论证成立。

在上述有限谱段微分 (3)，乘 $(M^2+(p+r)^2)\rho(p)$ 并积分。对 $\partial_p W_{p,r}$ 分部，把 $J$ 留在左侧，得
$$
 2i J\int \rho(p) P W_{p,r}\,dp
  =-\int ((M^2+(p+r)^2)\rho(p))' P W_{p,r}\,dp
     -\int (M^2+(p+r)^2)\rho(p)\mathscr R(p+r)P\partial_p X_{p,r}\,dp .
$$
右侧乘 $(1+M^2)^{-1/2}$ 后按 $E$ 图有一致范数上盖，解除谱段仍成立。低自旋用 $|J|\le2M$。配合 $E$ 图收敛及
$\||J|^{1/2}u\|^2\le\|J(1+M^2)^{-1/2}u\|\|u\|_E$
即得 (2)。该证明只需图上盖，无须对 $X_{p,r}$ 取含 $J$ 的强极限。

## 传递带号型

令 $g_\rho(z)=\int\rho(p)(1-e^{ipz})\,dp$。它在零点为零，在无穷处为常数加 Schwartz 函数。对固定 $r\ne0$，[传递式 (1)](../wave/transfer.md) 两端取同一 $Z_r$，并可用 $g_\rho$ 的实、虚部。具体先乘 $\chi(z/L)$，$\chi$ 为零附近恒一的光滑紧支窗。Schwartz 部分的 Fourier 变换与近似单位卷积后，带任意固定多项式权的 $L^1$ 收敛。常数部分的差换为 $p=O(1/L)$ 的 Schwartz 缩放核读 $\nu(p) Z_r$，按[自旋图正则性 (1)](../wave/regular.md)趋零。右侧 $\mathcal B$ 的每项在 $\Lambda$ 小时可减去常数或线性项，整体以 $C\kappa$ 上盖；在大长度上用统一有界性，注意 $z(\chi(z/L))'$ 一致有界。故有支配收敛。

在 $r\to0$ 时，(2) 处理左侧。右侧由 $\mathcal B$ 受 $C\min(1,\kappa)$ 控制及 $Z_r-Z=-v_r$ 在正长度上误差 $O(\sqrt{|r|})$ 即可取极限。$Z$ 在楔模反酉下为实向量，$J$、实剖面乘子也保此实结构。故实剖面时左侧两个型配对相等，各为实数。再分别反线性、线性延拓，按 $p,q$ 的分布记法得到
$$
 \begin{aligned}
 2\langle N_p,J N_q\rangle
   &=p q\langle Z,m(z e^{i(q-p)z})Z\rangle
     +i(p-q)\langle Z,C(1-e^{-ipz},1-e^{iqz})Z\rangle .
 \end{aligned}
$$
首项是分布导数 $i p q B\,\operatorname{sgn}(q-p)$，由 $\langle Z,\nu(t)Z\rangle=B|t|$，先作平滑再在 $\Lambda$ 正紧带上求导，按上面的界解除。第二项中的协方差按[调和内积 (1) 证明](../wave/gram.md#精确内积)等于 $\langle M N_p,M N_q\rangle/(p q)$。乘 $i$ 得 (1)。

## 与转动的首项

令 $K=B(|p|+|q|-|q-p|)$，$F=\langle N_p,N_q\rangle$，并记
$$
           L_q=N'_q-\frac{2iJ}{M^2+q^2} N_q .
$$
按 [调和内积 (4)](../wave/gram.md#剩下的是转动)，有
$L_q=V'_q-2iJ V_q/(M^2+q^2)+\mathscr R(q)Y'_q$
于分布意义，右侧在正紧段上是 $E$ 图有界函数。这里 $Y'_q$ 先用该稿的 Lipschitz 结论取几乎处处的强导数即可。由 (1) 及 $\langle M N_p,M N_q\rangle=p q(K-F)$，
$$
 \langle M N_p,M L_q\rangle + q^2\langle N_p,L_q\rangle
      =(2p-q)(K-F)+p q B\operatorname{sgn}q+q(q-p)\partial_q F.      \tag{4}
$$
左端按 $p$ 固定、$q$ 磨光读取时涉及的 $J$ 项也可先在 $p$ 上磨光，与 (1) 的口径一致。显式的 $\operatorname{sgn}(q-p)$ 首项相消，不能由 (1) 的跳跃直接推出 $B=0$。
