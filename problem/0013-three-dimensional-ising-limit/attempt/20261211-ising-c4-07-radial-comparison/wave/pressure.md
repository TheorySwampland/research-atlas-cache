# 三变量余项在两个实轴截面的下界

仍取[去相位的内积 (1)–(2)](speed.md)的记号与前提。第二节还取[任意次乘积的弱转动 (1)](../commutator/power.md)及其候选上游。这里 $D_0=(1+M^2)^{1/2}$，$F$ 为三变量余项。

## 由两槽能量给逐点下界

定义 $u=s/2$，
$$
 \begin{split}
      H(s)&=B\big(\cosh(3u)-\cosh u+2s\sinh u\big),\\
      T(s)&=8V(\cosh u-1)+\tfrac83(2B-V)(\cosh s-\cosh u).
 \end{split}
$$
对 $s\ne0,\ p=e^{s/2},\ r=\epsilon e^{-s/2}$，有
$$
   \boxed{\qquad
     H(s)-T(s)\ \le\ 2\sinh^2s\,(p-r)^2 F(p,0,-r)\
                     \le\ H(s)+T(s).
   \qquad}                                                         \tag{1}
$$
$B>0$ 时两处均严格，且左端正。因此 $F(a,0,b)>0$ 对任意不等模的两个非零实数成立。若 $a=-b\ne0$，由[导数范数 (1)](speed.md#结论)也严格正。$a=b\ne0$ 处仅由连续性给非负。

事实上记 $E_\epsilon=C_{\epsilon,1}+\cosh s\, C_{\epsilon,0}$。对 [speed (2)](speed.md#结论) 中在零点值及一阶导数为零的乘积解二阶方程，得
$$
      \sinh^2s\,P_\epsilon(s)=
                H(s)-4\int_0^s\sinh((s-t)/2)E_\epsilon(t)dt .
$$
两份 Cauchy 给 $|E_\epsilon(t)|\le V+(2B-V)\cosh t$。$B>0$ 且 $t\ne0$ 时不能取等，因同向或反向的两枚归一波若平行，则非零有限质量谱测度在非单位比例下不变，违背无零质量。将上盖代入积分得到 (1)。又 $V\ge B$，故
$$
 B(\cosh(3t/2)+\cosh(t/2))-\big(V+(2B-V)\cosh t\big)
               \ge 2B\cosh(t/2)\big(\cosh t-\cosh(t/2)\big).
$$
正核积分后即得所说的正号。

## 单个常数控制所有测度多项式

写 $\mathbb E P=\langle Z,P Z\rangle$，在正长度谱上积分。每个谱点给一份标量概率 $\rho$，其位置读取记 $m(h)=\int h(x)\rho(dx)$，$C(h,g)=m(hg)-m(h)m(g)$。取 $g_j$ 实光滑紧支于 $\mathbb R^\times$，$P$ 为有限个 $m(g_j)$ 的多项式，常数项为零，允许复系数。写
$$
       U(x)=\sum_j P_j\,g_j(x),\qquad
       P_j=(\partial_jP)(m(g_1),\ldots,m(g_k)),\qquad e(x)=e^{ix}.
$$
这里的 $U$ 是一阶变分剖面，不是 [speed](speed.md) 的换轴向量。则
$$
 \boxed{\begin{split}
  &\left|\mathbb E\left[
           -m(U')m(xe)-2iC(U',e)+C(U,e)-iP\,m(xe)\right]\right|^2\\
  &\qquad\le (24F_*+V)\,\mathbb E\left[|P|^2+C(\overline{U'},U')\right].
 \end{split}}                                                       \tag{2}
$$
式中可将 $U$ 加上任意依赖 $\rho$ 的一次仿射剖面而不改变两边。$m(x)=0$ 在这里必要。左侧读取的是同一份标量概率上的多个乘积，较只作一次测量保留更多条件信息。

**向量来源。** 对 $q>0$ 记
$$
         L_q=N'_q-\frac{2iJ}{M^2+q^2}N_q
                   =\mathscr R(q)\,\partial_q(\mathscr R(q)N_q).
$$
第一种写法按参数分布解释；第二种是质量图中连续的向量，由[角向边界 (4)](../commutator/boundary.md#与转动的首项)及[去相位稿的解析性](speed.md#换轴后的有理项)。因此 $\|D_0 L_1\|^2=24F_*+V$。下面证明 (2) 左侧绝对值内的数是 $\langle D_0\bar P Z,D_0 L_1\rangle$，右末项是 $\|D_0\bar P Z\|^2$，从而 Cauchy 即可。

**零动量的图极限。** 对上述 $g=g_j$，
$$
   m(g)Z_r\to m(g) Z\quad\text{在 }\operatorname{Dom}M\text{ 中},
      \qquad \sup_{0<|r|<1/2}\|D_0^{-1}J m(g) Z_r\|<\infty .        \tag{3}
$$
第一式见 [06 转动型 (1)](../../20261211-c4-06-exterior-response/light/current.md)。说明第二式的零频率。写 $g(x)=\int\psi(q)e^{iqx}dq$，$\int\psi=0$。在 $|S|>2$ 投影中，用 [角向边界 (3)](../commutator/boundary.md#参数磨光给自旋图收敛) 的分部式，所需控制
$$
   W_{q,r}=\nu(q)Z_r,\qquad
                \partial_q X_{q,r}=\partial_q(q^2\nu(r)Z_q/r^2)
$$
在 $D_0$ 图中对 $q$ 的绝对积分，权是 $\psi$ 或 $\psi'$ 乘固定多项式。前一个有 $C(|q|^{1/2}+|q|^{3/2})$ 的上盖，由[02 接触 (2)](../../20261211-ising-c4-02-entropy/contact.md)和调和型中的 $\Gamma\le C q^2\min(1,q^2\Lambda^2)$，按长度二幂段求和。后一个有 $C(|q|^{-1/2}+|q|^{1/2})$ 的上盖，具体对 $\nu(r)/r^2$ 分成两份实剖面，读数不超过 $C\kappa$，导数方差不超过 $C\kappa$，用 [06 能量差估计 (2)–(3)](../../20261211-c4-06-exterior-response/light/energy.md#调和能量的差) 的同一证明，分别在两半轴微分。$X_{q,r}$ 的普通和质量范数在零处趋零，故分部不留端项。低自旋只需 $|J|\le2M$。这证明 (3)。同样证明还适用于 Fourier 参数支在离零紧带之内的 $\nu(q)$ 叠加，不需求系数积分为零，因为此时直接在 $W_{q,r}$ 上积分。

对多项式 $P$，将 $PZ_r$ 写成每项至少带一枚 $m(g_j)Z_r$ 的和，得到质量图强收敛。[任意次乘积的 (1)](../commutator/power.md#结论) 将 (3) 的第二个上盖传给 $P Z_r$。系数乘子在 $\operatorname{Dom}M$ 有界，故也在其反对偶有界。未导数的 $Z_r$ 所带的 $\mathcal B$ 是 $O(\min(1,\kappa))$，乘 $Z_r$ 后一致有界。因而 $D_0^{-1}J PZ_r$ 有弱极限 $D_0^{-1}J P Z$，用有限谱段识别。这里 $\nu(q)$ 叠加对应的常数加 Schwartz 函数也允许进入乘积式。可先将该函数乘大尺度截断，其 $\operatorname{Dom}M$ 乘子作用逐向量强收敛，按二重对易子及导数上盖先对 $\operatorname{Dom}M^2$ 测试验证。含 $J$ 的单乘子项在固定 $r$ 处由[带符号 (5)–(6)](signed.md#参数导数的消去)和 Fourier 近似单位收敛，常数部分用 $q=0$ 处的上盖。右端 $\mathcal B$ 组合仍有统一的 $C\min(1,\kappa)$ 控制。送走大尺度截断后才能用 (3) 与 $r\to0$。

由质量型及 [任意次乘积](../commutator/power.md)，极化后把 $r\to0$。零参数输入是实向量，质量及 $J$ 保实，实剖面间的两份转动配对正好相同。在 $f=1-e^{iqx}$ 的频率磨光意义下有
$$
 \begin{aligned}
   \langle M\bar P Z,M N_q\rangle&=\mathbb E C(U',f'),\\
   2\langle \bar P Z,J N_q\rangle
              &=\mathbb E\big[m(xU'f')-C(U',f)-C(f',U)\big].
 \end{aligned}                                                       \tag{4}
$$
为免未乘剖面的 $Z_r$ 单独配对，下面直接核验转动项。

取一枚实测度多项式 $H$ 无常数项。在配对中记 $z=Z_r$。若 $P=\prod_{i=1}^k F_i$，$F_i=m(g_i)$，则
$$
 \langle JPz,H z\rangle=
 \sum_i\langle J F_i z,P_{\widehat i}H z\rangle
       +2ir(k-1)\langle Pz,H z\rangle
       -\sum_{i<j}\langle \mathcal B(g_i,g_j)P_{\widehat i,\widehat j}z,H z\rangle .
$$
下标帽子表示删去相应因子，第一槽反线性。为计算 $n\ge2$ 个实因子的配对，令 $l_i=\langle J F_i z,\prod_{j\ne i}F_j z\rangle$，$b_{ij}=\langle \mathcal B(g_i,g_j) z,\prod_{k\ne i,j}F_k z\rangle$，空乘积时用两端的合并型。对 $n\ge3$，单独将 $F_i$ 放第一槽，对余下 $n-1$ 项用上式，得到
$$
        l_i=\sum_{j\ne i}\overline{l_j}
                    -\sum_{j<k,\ j,k\ne i} b_{jk}+O(r).
$$
在 $r\to0$ 后各量为实，故 $2l_i=\sum_j l_j-\sum_{j<k}b_{jk}+\sum_{j\ne i}b_{ij}$。求和即得 $\sum_j l_j=\sum_{j<k}b_{jk}$，$2l_i=\sum_{j\ne i}b_{ij}$。$n=2$ 用[传递 (1)](transfer.md#结果)。因此 (4) 成立。质量配对同理或直接用[多次读数 (3)](multiple.md#型等式)的固定参数版本后取实极化。两端按各自线性延拓可使用复剖面。

**配对化简。** 在 $L_q$ 第一式中，$f$ 的参数导数在 $q=1$ 为 $-ixe$，其位置导数为 $(x-i)e$。由 (4) 及普通乘子配对，得
$$
 \begin{split}
   \langle D_0\bar P Z,D_0 L_1\rangle
    &=\mathbb E\big[-iP\,m(xe)+C(U',(x-i)e)\\
    &\hspace{27mm}{}-m(xU'e)-iC(U',e)+C(e,U)\big].
 \end{split}
$$
展开第一份协方差即为 (2) 左侧的量。由分布求导转成逐点值是合法的。具体在 [08 径向表示](../../20261211-ising-c4-08-even-spectrum/radial.md) 写 $\lambda=\Lambda$，$\mathbb E$ 的积分权为一份有限角测度乘 $d\lambda/\lambda^2$，$\rho$ 是单位方差概率在 $y\mapsto\lambda y$ 的推前。小端有 $\rho(I)\le C_I\lambda^2$，$I$ 为全部 $g_j$ 的共同离零紧支撑。大端含位置因子的项至多 $C(1+\lambda)\rho(I)$。对任一角测度点，
$$
        \int_1^\infty\rho(I)\frac{d\lambda}{\lambda}
                  \le 2\log(R/a)
$$
只要 $I\subset\{a\le |x|\le R\}$，由先固定 $y$ 积分即可。因此有绝对可积上盖。这也核对了只对 $q$ 取导时的交换。
