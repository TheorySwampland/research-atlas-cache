# 应力迹、占据和后验平方的零频秩

ising-04，Lacia。沿用 [完整积分](integral.md)、[协方差核](kernel.md)、[后验平方](square.md) 和 [尺度判别](strict.md) 的模型、$X,t,Q$ 与候选前提。写 $S=S(0)$，本页只在 $S<\infty$ 时作零频秩的陈述。该条件对每条实际切线在几乎处处剂量成立，由 [结构因子 (3)](../structure.md)。不要求压强存在二阶导数。

## 结论

用同一枚非负径向光滑紧支概率窗 $\chi$，$\chi_z(x)=\chi(x-z)$。取三份标量
$$
     L_z=\tfrac23\Theta_z,\qquad B_z=B(\chi_z),\qquad n_z=n(\chi_z)
                                                 =\int\chi_z m^2 .
$$
对每对读数将协方差按相对位置积分。写 $h_0=\widehat h(0),d_0=\widehat d(0)$ 为 [后验平方 (1)](square.md) 的量，$\lambda=\tfrac23[x,n_0]$。则积分矩阵为
$$
   \mathcal M=
       \begin{pmatrix}
          W&E&\lambda\\
          E&S&S-E-h_0\\
          \lambda&S-E-h_0&S-E-h_0-2d_0
       \end{pmatrix}.
                                                                    \tag{1}
$$
各项绝对可积，由 [完整积分 (1)–(3)](integral.md) 与 [后验平方 (2)](square.md)。下标零用于 $n_0$ 时指位置零点。

**判别。** $B,n$ 的二阶主子矩阵严格正定。若 $X$ 有尺度律，$\mathcal M$ 的秩为二，唯一关系是 $L-(E/S) B$。若 $X$ 无尺度律，则 $\mathcal M$ 严格正定。因而写
$$
      b=S-E-h_0,\qquad k=b-2d_0-b^2/S ,
$$
总有 $k>0$，且
$$
        \boxed{\quad
          W\ \ge\ \frac{E^2}{S}
                  +\frac{(\lambda-E b/S)^2}{k}.
         \quad}                                                     \tag{2}
$$
当且仅当有尺度律时取等，此时平方分子为零。式 (2) 只为 $W$ 给下盖。

证明只需说明 $\mathcal M$ 的任意零向量第三坐标必为零。其余由 [应力迹判别 (1)](strict.md)、$S>0$ 和 Schur 补得到。核心是在两枚磁标碰撞时保留后验平方的二阶响应。

## 一份局部散度

取常数 $a,b',c$，假设
$$
                F_z=a\Theta_z+b' B_z+c n_z,\qquad
                \int\operatorname{Cov}_Q(F_0,F_z)dz=0.             \tag{3}
$$
$\Theta$ 的常数因子已经收到 $a$ 里。取任一固定光滑有界局部柱函数 $\Phi$，测试窗光滑紧支，各阶导数有界，且 $E_Q\Phi=0$。对实光滑紧支窗 $f$ 记 $\partial_f$ 为仪器方向导数，定义
$$
 \begin{aligned}
      \delta^f u&=(Y(f)-2m(f))u-\partial_f u,\\
      Z_f&=\delta^f\big(Y(f)\Phi-\partial_f\Phi\big).
 \end{aligned}                                                       \tag{4}
$$
在有限盒上用 $Q_\Lambda,m_\Lambda$ 时，$Z_f$ 是下式对 $\Phi$ 的伴随，
$$
             \mathcal A_f G=\partial_f^2 G+2m_\Lambda(f)\partial_f G .
$$
这是因为 $\delta^f\Phi+2m_\Lambda(f)\Phi=Y(f)\Phi-\partial_f\Phi$。整空间的 $Z_f$ 均值为零，和只读 $f$ 支撑外的读数正交。

按 [散度稿 (2)–(4)](strict.md#将零频等号测到一只小盒) 的试验，由 (3) 有
$$
                      \int E_Q Z_f F_z\,dz=0 .                    \tag{5}
$$
确实，$F$ 的归一化缓变窗方差由 (3) 和绝对可积性趋零。在固定间距格网上放置 $Z_f$ 平移副本，归一化缓变和的二次范数有界，再按平移不变性传递。这里散度系数 $Y(f)\Phi-\partial_f\Phi$ 可以不有界，在有限盒分部积分前对单坐标作光滑截断，再用其四次矩和一阶导数的二次矩去截断即得同一上盖。也可用 [核稿](kernel.md) 的快速局部化及 $Z_f$ 的支撑外正交，直接得到这些平移之间的任意幂协方差尾。此处每个 $f$ 固定后先得精确的 (5)。

## 紧支化与两标记

取 $x$ 在单位球 $U$ 内，$f=f_{x,r}=r^{-3}\phi((\cdot-x)/r)$，其中 $\phi$ 为单位球内光滑非负概率窗，$0<r<1/4$。取固定光滑紧支 $\psi$ 在单位球上为一，$0\le\psi\le1$。对 $R$ 大令
$$
     \psi_{x,R}(y)=\psi((y-x)/R),\qquad v(y)=(y-x)\psi_{x,R}(y),
                   \qquad w=\chi*\psi_{x,R}.
$$
由 (5) 得
$$
       |E_Q Z_f(a U(v)+b' B(w)+c n(w))|
                                       \le C_{\Phi,N} r^{-3}R^{-N} .\tag{6}
$$
常数还可依固定 $a,b',c$。此处 $\|Z_f\|_2\le C_\Phi r^{-3}$，由 $\|f\|_2=O(r^{-3/2})$、局部输入密度和 $m$ 矩上盖。对 $B,n$ 的积分只需在截断外用支撑外正交与快速局部化。对 $U(v)$ 用 [仿射稿 (4)–(5)](affine.md) 的 $J_z(v)$。在 $|z-x|<R/2$ 内可把速度换成 $y-x$，二次范数代价任意负幂，常平移消去后即得 $\Theta_z$。较远的 $z$ 在扣除 $v(z)$ 后用一致的速度一阶上盖和 $Z_f$ 的支撑外正交。各误差只需乘上 $\|Z_f\|_2$，可在选幂时计入体积。

记
$$
     P_{f,g}=J(f,g)+m(f)m(g),\qquad
     A_v=v\cdot\nabla+\tfrac12\operatorname{div}v .
$$
以下三式中所有期望在 $Q$ 下，积分性由固定支撑上的局部界给出。
$$
\begin{aligned}
 E Z_f U(v)
       &=-2 E\Phi P_{A_v f,f}+E P_{f,f}(D_v\Phi-2U(v)\Phi),\\
 E Z_f B(w)
       &= 2 E\Phi P_{w f,f}+ E P_{f,f}\,\mathcal N_w\Phi,\\
 E Z_f n(w)
       &=2 E\Phi\int w(y)J(f,y)^2\,dy\\
       &\quad+2 E P_{f,f}\left\{\Phi(B(w)-n(w))
                                      -\langle w m,D_Y\Phi\rangle\right\}.
\end{aligned}                                                       \tag{7}
$$
其中 $D_v\Phi=\partial_s\Phi(T_sY)|_0$ 是 [谱稿 (5)](spectrum.md) 的仪器换元，$T_s$ 是紧支速度 $v$ 的半 Jacobian 酉流。$\mathcal N_w\Phi=d\Gamma(w)\Phi-2\langle w m,D_Y\Phi\rangle$，即重权梯度伴随作用在 $w D_Y\Phi$。

逐式核对如下。先置于任意足够大立方 $\Lambda$，所有算子均用相应有限域版本。$P_{f,f}$ 即 $p_\Lambda^{-1}\partial_f^2 p_\Lambda$。若 $\dot p_\Lambda=p_\Lambda G$，则 $\dot P_{f,f}=\mathcal A_f G$。在酉流下，$P_{f,f}$ 变成 $P_{T_{-s} f,T_{-s}f}(T_{-s}Y)$。对 $Q_\Lambda\Phi$ 作换元，导数分别给两份 $-A_v f$ 及 $D_v\Phi-2U_\Lambda(v)\Phi$。这一步不要求对任意广义输入逐点微分。对增益，用
$$
       \partial_f^2 d\Gamma(w)p
                =d\Gamma(w)\partial_f^2 p+2\partial_f\partial_{wf}p .
$$
由 $d\Gamma(w)$ 的乘积法则，扣除分母导数后余下的算子是 $\mathcal N_w$，在 $Q_\Lambda$ 下对称，可移至 $\Phi$。对 $n(w)$ 直接微分得
$$
   \mathcal A_f n(w)
       =2\int w(y)J(f,y)^2\,dy+2\langle w m,D_Y P_{f,f}\rangle .
$$
最后一项移至 $\Phi$，用 [后验平方 (2)](square.md) 的散度伴随。这里省去的有限域下标均应还原。

固定域上对数密度及所需仪器微分可按混沌展开和倒数矩作柱逼近。空间速度与两枚额外仪器导数的相容性可由 [局部微分稿](../../20261211-conformal-locality/stress/local.md#微分) 的每阶界证明，增加次数的固定多项式不影响求和。对任意固定 $f,v,w$，将有限域各因子先作局部截断，再传至 $Q$。$P_{f,f}$、$J(f,\cdot)$ 在固定盒上的强逼近由 [核稿](kernel.md#一端保留为位置变量) 给出。尤其第三式首项在传递时是**一端已涂抹**的核的平方。由此得 (7)。

## 碰撞

在 (7) 一切带 $P_{u,f}$ 的项中，可将 $P_{u,f}$ 换成
$$
                \iint u(z)\kappa(z-z')f(z')\,dzdz'
$$
再加 $L^2(Q)$ 中 $O(r^\eta)$ 的误差。因为 $u=f,w f,A_v f$ 的一次范数一致有界，皆支在 $x$ 的 $r$ 邻域。特别在此附近 $v(y)=y-x$，一阶作用于窄窗并不产生额外 $r^{-1}$ 代价。故可用 [核稿 (1)](kernel.md)。这些确定项全部消去。两项 $E\Phi$ 为零，其余三项系数的均值为零，分别由酉换元、重权梯度伴随以及 $B(w)-n(w)$ 是散度伴随。系数的二次范数至多为 $C_\Phi R^4$，只需将速度和乘法逐单位片相加。于是 (6)–(7) 给出
$$
   \left|c\,E_Q\Phi\int w(y)J(f_{x,r},y)^2\,dy\right|
                \le C_{\Phi,N}\left(r^\eta R^4+r^{-3}R^{-N}\right).
                                                                    \tag{8}
$$
取 $R=r^{-\epsilon}$，$0<4\epsilon<\eta$，再取 $N>3/\epsilon$。先对 $x\in U$ 积分。按 [核稿 (1)、(3)](kernel.md)，$J$ 在 $Q\otimes dxdy$ 的二次范数局部平方可积，且第一槽限于固定盒时第二槽有全空间的有限二次范数。故在第一槽作这枚近似恒等卷积，所得强二次收敛到 $J(x,y)$。$w$ 的上确界至多一且逐点趋一，沿上面选取的 $R$ 可一并去掉。得到
$$
           c\, E_Q\Phi \int_U\int J(x,y)^2\,dy\,dx=0.
$$
$\Phi$ 是任意有界光滑中心化局部柱函数，足以判定一个可积变量为常数。由 [核稿 (2)](kernel.md)，只能 $c=0$。这证明 (3) 所需的断言，进而得到 (1)–(2) 的秩与等号判别。

**范围。** 此处用两枚额外仪器方向碰撞，是为了将 $n$ 与原有两份得分严格分开。若只知道单一剂量的 $S$ 或上述三个对角密度，尚不能迫使 $\mathcal M$ 降秩。

## 不限占据方差的两份读数

仍取 $t>0$，本节允许 $S=\infty$。保留 $L_z$ 和 $D_z=B_z-n_z$，二者的自协方差绝对可积，见 [完整积分 (1)](integral.md) 与 [后验平方 (2)](square.md)。$D$ 是局部散度，故和快速局部化读数的交叉协方差有任意负幂尾。配对 $\lambda=\tfrac23[x,n_0]$ 用 [谱稿 (6)](spectrum.md) 定义即可。由 [完整积分 (2)](integral.md)，两者的积分矩阵为
$$
         \begin{pmatrix}
               W&E-\lambda\\
               E-\lambda&E+h_0-2d_0
         \end{pmatrix}.
$$
它总是严格正定。确实，若有零向量，对应 $a\Theta+b'D$，在本页 (3) 中取 $c=-b'$，从 (3) 到 (8) 只需这个线性组合的协方差可积。故 $c=b'=0$。由 [尺度判别 (1)](strict.md) 和有尺度律时 $W=P>0$，还有 $a=0$。所以
$$
         \boxed{\qquad
                   E+h_0-2d_0>0,\qquad
                   W>\frac{(E-\lambda)^2}{E+h_0-2d_0}.
                \qquad}                                            \tag{9}
$$

另外有
$$
                        h_0>\int R^2,\qquad d_0>0 ,
                                                                    \tag{10}
$$
其中 $R(x)=E_Q J(0,x)$。第一式直接由 [核平方的识别](square.md#识别两位置平方) 和 [核稿 (2)](kernel.md)，否则 $J$ 在几乎处处位置为确定的核。对第二式，反设 $d_0=0$。对实光滑紧支 $f$，$f_z(y)=f(y-z)$，置平稳随机窗
$$
                          u(x)=\int f_z(x)Y(f_z)\,dz .
$$
在大立方 $I$ 内用 $J$ 作正半定 Cauchy，按每单位体积求期望。$m\mathbf1_I$ 与自身配对的密度趋于 $d_0=0$，$u\mathbf1_I$ 与自身配对的密度有界。确实 $u$ 各点有固定次矩，对 $E|u(x)J(x,y)u(y)|$ 及将一个 $u$ 换为 $m$ 的式子用 $C\sqrt{h(x-y)}$ 上盖，该核在全空间可积，由 [后验平方 (1)](square.md) 的任意次远尾矩。故混合配对密度趋零，按平移不变性及 Fubini，
$$
        E_Q Y(f)\iint f(x)J(x,y)m(y)\,dxdy=0 .
$$
取 (4) 中 $\Phi=1$。先对紧支 $w$，按一次分部积分有 $E_Q Z_f n(w)=2 E_Q Y(f)\int w(y)J(f,y)m(y)\,dy$，故取紧支截断 $w\uparrow1$ 时左边趋零。另一方面按 (7) 末式，此极限等于
$$
           2 E_Q\int J(f,y)^2dy +2 \lim_{w\uparrow1} E_Q P_{f,f}D(w).
$$
第二项在 $f$ 缩为概率窄窗时趋零。用 $D$ 的支撑外正交及 $P_{f,f}$ 的快速逼近，按 [非零频率稿 (5) 后](frequency.md#首项和统一误差) 的同一截断，取速度为零、乘法项恒一即可。这里 $P_{f,f}$ 在同窗也有 $O(r^\eta)$ 的接触误差，固定窗的信号绝对二次矩由 $C r^{-2\beta}$ 支付。第一项如 (8) 后的强二次极限趋于 $2h_0>0$，矛盾。于是 (10) 成立。因此 [后验平方 (4)](square.md) 的零频占据下盖还严格大于单用 $R$ 平方给出的总量。
