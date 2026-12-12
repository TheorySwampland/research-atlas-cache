# 压缩位置的波速和源谱

采用[动量波前 (1)–(7)](front.md)、07 [全半径预解 (1)–(4)][orbit]、10 [高频源 (1)][source]及各自的候选输入，沿用 $U_r,\Lambda_\infty,G,H$。令 $\mathcal H$ 为去常数真面二次空间，取 $D=\mathcal U A^{1/2}$ 的极分解。标记空间上的位置 $y$ 经水平 Fourier 后为动量微分。真面动量模写 $p$，勿和下文出现的另一份谱参数 $t$ 混同。

07 [实矩 (2)][moment]同期也采用了这个压缩。该稿的 $R$ 与这里的 $T$ 由 $\mathcal U$ 酉等价，$d\sigma_X$ 对应下文 $d\sigma$ 在 $t\mapsto t^2$ 下的推前。此处用平方根频率以便取波动方程和圆周边值。

## 同一正算子的全部预解

在 $\mathcal H$ 上定义非负算子 $T$，用闭型
$$
        \mathfrak t[u]=\|y\,\mathcal Uu\|^2,\qquad
        \operatorname{Dom}\mathfrak t
                  =A^{1/2}\operatorname{Dom}(A+Q)^{1/2}.
$$
取二次时钟最大型域。确实该域在 $u=A^{1/2}v$ 下的型图平方为 $\langle A+Q\rangle_v$，因去常数谱隙为完整范数。其稠密性用正高度紧支预测在 $A$ 型域为核且属最大型域，及 $A$ 在去常数空间无核。$\ker T=0$，否则 $\widehat{\mathcal Uu}$ 为常向量且二次可积。$\mathfrak t$ 是梯度闭像上位置平方的压缩，只在本页的型意义使用。

置 $u_r=A^{1/2}U_r$，$f=(T+1)u_1$ 先视为 $T$ 算子图上的泛函。则
$$
 \boxed{\qquad
      u_r=(T+r^2)^{-1} f,\qquad
      G(r)=\int_0^\infty\frac{d\sigma(t)}{(t^2+r^2)^2},\qquad
      H(r)=\int_0^\infty\frac{r^2\,d\sigma(t)}{t^2(t^2+r^2)} .
       \qquad}                                                      \tag{1}
$$
这里 $d\sigma(t)=(1+t^2)^2 d\langle u_1,\mathbf1_{\sqrt T\in dt}u_1\rangle$。由预解差的 $Q$ 公式，$u_r-u_1$ 在 $\mathfrak t$ 域且
$T(u_r-u_1)=u_1-r^2u_r$，得首式。$G$ 取范数，$H$ 用 $H(0+)=0$ 从零积分正量 $2rG(r)$。特别 $\int d\sigma/(t^2(1+t^2))<\infty$。

## 波前支撑

取偶 Schwartz 函数 $h$，若 $\operatorname{supp}\widehat h\subset[-R,R]$，则
$$
            \boxed{\qquad
                    \mathbf1_{p>R} h(\sqrt T) f=0 .
                     \qquad}                                       \tag{2}
$$
从而对任何 $r>0$，在 $p>R$ 部分有
$$
 \|\mathbf1_{p>R}u_r\|^2
       \le \inf_h\int_0^\infty
                     |(t^2+r^2)^{-1}-h(t)|^2\,d\sigma(t).
$$

先证 $\cos(s\sqrt T)$ 对 $p$ 有速度一的传播。任意实有界光滑径向乘子 $\chi(p)$，在原点附近常值且一阶导数有界时，保持 $\mathfrak t$ 域，因为 $A^{1/2}$ 及 $\mathcal U$ 交织水平乘子。若二阶导数也有界则保持 $T$ 算子域。确实用 Fourier 的梯度平方配对作分部，$[T,\chi]u$ 是
$-2\nabla\chi\cdot\nabla\widehat{\mathcal Uu}-(\Delta\chi)\widehat{\mathcal Uu}$
投回 $\mathcal H$ 的向量。设 $u$ 在 $T$ 算子域且支在 $p\le R_0$。写 $v(s)=\cos(s\sqrt T)u$，$F(s)=\widehat{\mathcal U v(s)}$。在 $s\ge0$ 用 $\chi_s=\chi(p-R_0-s)$，此处一元 $\chi$ 光滑有界非减，在非正半轴为零，在正半轴严格正。外部能量
$$
         \frac12\int\chi_s
             \big(\|\dot F\|^2+\|\nabla F\|^2\big)\frac{d^2\mathbf p}{2\pi}
$$
的导数为非正。由波动方程对 $\chi_s\dot v$ 测试，只余 $-\chi'$ 乘同一半份平方及 $-\chi'\Re\langle\dot F,\partial_p F\rangle$ 的积分。初值为零，故 $F$ 在 $p>R_0+s$ 为零。对普通二次向量先在略放大支撑上乘光滑截断逼近，得到同一结论。负 $s$ 用偶性。

再取径向光滑 $\eta_n$ 在 $p\le1/n$ 为一、在 $p\ge2/n$ 为零、介于零和一之间。按 10 [高频源 (1)][source]将低端半径取成 $1/n$，得
$$
       f_n=(T+1)(1-\eta_n)u_1\in\mathcal H,\qquad
                    \operatorname{supp}_p f_n\subset[1/n,2/n].
$$
具体若 $D_n^+=(A+Q)(1-\eta_n)U_1$，则 $f_n=A^{-1/2}D_n^+$，因为梯度型配对可移至 $D_n^+$，其水平动量避开零，$A\ge p$。又 $\eta_n u_1\to0$，故 $f_n\to f$ 于 $T$ 图的对偶。对 $h(\sqrt T)f_n$ 作余弦反演，支撑界为 $R+2/n$，取强极限得 (2)。不要求 $f$ 自身为二次向量。

## 波前外极限的解析上盖

令 $\mu$ 为正半轴 $d\sigma(t)/t^2$ 的偶对称分摊，即正负半轴各取一半。定义右半平面上的
$$
      B(z)=\int_{\mathbb R}\frac z{z^2+t^2}d\mu(t),
              \qquad B(r)=H(r)/r \quad(r>0).
$$
$\Re B>0$。取[波前稿 (1)–(3)](front.md)的 $a_r,\mathcal G_r$，则有向量值全纯延拓 $N(z),\mathcal J(z)$，满足
$$
 \boxed{\qquad
    N(r)=a_r/\sqrt r,\qquad
    \mathcal J(r)=\mathcal G_r/r,\qquad
    \|N(z)\|^2+(\Re z)\|\mathcal J(z)\|^2=\Re B(z).
       \qquad}                                                      \tag{3}
$$
这里延拓了外极限的相位向量及扣低频后的梯度，并未先取复半径下的振荡壳极限。

确实 $k_z(t)=1/(z+it)$ 在 $L^2(\mu)$ 中全纯，且
$$
       \langle k_w,k_z\rangle
                  =\frac{\overline{B(w)}+B(z)}{\bar w+z}.
$$
计算可先取对称有限段，避免一次 Cauchy 核未必绝对可积的问题。由[波前稿 (3)](front.md)有等距
$$
       k_r\ \longmapsto\
          \left(\mathcal G_r/r,\quad v\longmapsto
                                 \sqrt{2/r}\, e^{-rv}a_r\right),
                                  \qquad v>0 .
$$
后一槽按 $dv$ 积分。实正 $r$ 所张的闭空间包含全部 $k_z$，由对正交补配对的唯一延拓即得。等距之像记为 $(\mathcal J(z),W_z)$。定义
$N(z)=(1+z)\int_0^\infty e^{-v}W_z(v)dv/\sqrt2$。
它在实轴符合 (3)，故全纯延拓给 $W_z(v)=\sqrt2 e^{-zv}N(z)$ 作为二次向量成立。代入范数即证。

## 对数密度障碍

写 $g(t)=d\mu_{\rm ac}/dt$ 为绝对连续部分的密度，允许有另外的奇异部分。有
$$
 \boxed{\quad
       M_{rr}\le r\exp\left\{
            \int_{\mathbb R}\log(\pi g(t))\,
                       \frac{r\,dt}{\pi(r^2+t^2)}\right\}
                      \le (1-c)H(r) ,
       \quad r>0
       \quad}                                                       \tag{4}
$$
$c>0$ 对实际切线及半径一致。若负对数不可积，右侧第一项取零，于是该切线上**每个**半径的 $M_{rr}$ 均为零。也可由 (3) 知道，若未全零，其零点至多离散。

证明。将 $z=r(1+\zeta)/(1-\zeta)$ 代入，$|\zeta|<1$。实部 $\Re B(z)$ 是圆上正测度 $\nu_r$ 的 Poisson 积分，$\nu_r$ 是 $r\,d\mu(t)/(r^2+t^2)$ 在 $t\mapsto(it-r)/(it+r)$ 下的推前。用 $\mu$ 偶性和 Poisson 核直接计算即可。总量 $B(r)$，其相对圆周概率 $dm$ 的密度是 $\pi g(t)$，因为 $dm=r\,dt/(\pi(r^2+t^2))$。

若 $N(r)\ne0$，用其单位方向和 $N(z)$ 配对，取对数平方的圆周均值，再用 (3)。对任一严格正连续圆周函数 $h$，由对数凹性，先在半径 $\rho<1$ 的圆上计算，再送 $\rho\uparrow1$，得
$$
         \|N(r)\|^2
             \le \left(\int h\,d\nu_r\right)
                            \exp\left(-\int\log h\,dm\right).
$$
弱收敛只在连续测试 $h$ 下使用。固定正上下界后可按 $\nu_r+m$ 一次逼近扩到有界 Borel 函数。令 $g_0=d(\nu_r)_{\rm ac}/dm$，在奇异部分所在的 $m$ 零集取 $h_n=1/n$，其余取 $h_n=1/[(g_0\vee n^{-1})\wedge n]$。则 $\limsup\int h_n\,d\nu_r\le1$，由 $g_0$ 在 $m$ 下可积及 $\{g_0>n\}$ 的尾部趋零。$\int \log (1/h_n)\,dm\to\int\log g_0\,dm$，正部由可积性，负部单调。给 (4) 的第一步。

最后 $G(r),H(r)$ 的共同上下盖及滑动幂给 $B(Ar)/B(r)\le C A^{2\beta-2}$，故可固定大 $A$ 使此比至多 $1/2$。写 $P_A$ 为单位盘在 $(A-1)/(A+1)$ 处的 Poisson 核，则 $\int P_A\,d\nu_r\le B(r)/2$，但 $\int P_A\,dm=1$。因 $P_A$ 有统一上盖，取足够小的固定 $\eta>0$，以 $h=1+\eta P_A$ 得
$$
    \exp\left(\int\log g_0\,dm\right)
       \le \int h\,d\nu_r\,\exp\left(-\int\log h\,dm\right)
       \le B(r)(1+\eta/2)e^{-\eta+C_A\eta^2}.
$$
首步仍由对数凹性。此式给共同的严格因子。

例如若额外已知 $H(r)=c_0 r^\gamma$，$0<\gamma<1$，那么 (4) 的第一项等于 $H(r)\sin(\pi\gamma/2)$。确实 $B(z)=c_0 z^{\gamma-1}$，从 $\Re B$ 在虚轴上离零紧段的连续边值和 Poisson 核可读 $\pi g(t)=c_0\sin(\pi\gamma/2)|t|^{\gamma-1}$ 几乎处处，再用 $t/r$ 取倒数时的对称性。一般切线未采用幂律。

(4) 压低的是无限动量后可能剩余的常数项。即使该项消失，也没有给出 10 [实磁源判据][green]中有限高频尾按真实磁单位下降的速度和系数。

[orbit]: ../../20261211-ising-c4-07-radial-comparison/exterior/orbit.md
[source]: ../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
[moment]: ../../20261211-ising-c4-07-radial-comparison/exterior/moment.md
