# 高横频投到小角窗只读近质心位置

Lacia。采用[调制与反向速度](carrier.md)的模型、带与候选上游，尤其是 02 [有界近似 (3)–(4)][tally] 和[参数恢复][magnetic]。取 $q\ge2$，
$$
          u=J_X[(m^2+z)^{-j}],\qquad
          P=\mathbf1_{\{M\le C q,\ |B_q|\le t\}},\qquad
          B_q=\frac{2MS}{q^2+M^2}.
$$
整数 $j\ge1$，$z$ 在固定正紧段。$G(f)=p(f)$ 仍为内部位置乘子。取固定偶光滑窗 $0\le\theta\le1$，在 $[-8,8]$ 等于一，支在 $[-16,16]$。

## 结论

对 $0<\epsilon<1,\ q^{-1+\epsilon}\le t\le1$，在全部实际切线上有
$$
 \boxed{\quad
    \|P G(e^{iqx}(1-\theta(x/t)))u\|
               \le C_{\epsilon,j} q^{-j+\delta_+/2}.
       \quad}                                                       \tag{1}
$$
幂取自最后的参数补偿尾。在固定消矩窗上可取任意预定逆幂。这里保留整个 $M\asymp q$ 主质量带，角窗只对输出使用。亦可在 $P$ 中放宽 $M$ 上端为 $q^d$，$d\ge1$ 固定，见下文。事实上可以完全撤掉该质量限制。结合[抛物线四次权 (1)](parabola.md)得对任意 $w=Pw,\ Q^{-1}w$ 普通有界，
$$
 \boxed{\quad
     |\langle w,G(e^{iqx})u\rangle|
        \le C_{\epsilon,j,\gamma}
              \big(t^{\gamma/2}\|Q^{-1}w\|
                          +q^{-j+\delta_+/2}\|w\|\big),
                  \qquad 0<\gamma<1/2 .
        \quad}                                                      \tag{2}
$$
$Q=\Lambda^2$，$Q^{-1}$ 按 $w\in\operatorname{ran}Q$ 读。确实先按 (1) 删远片，近片用概率 Cauchy
$\|QG(e^{iqx}\theta(x/t))u\|^2\le E[Q^2 P_{16t}]$。不需要 $Q$ 与角窗对易。对固定 $|S|$ 可取 $t=q^{-1+\epsilon}$，故衰减指数可大于 $\delta_+$。

## 外部横频整个积分

先用[调制稿 (3)](carrier.md)中的单位变化中心窗和同一对楔的 $u_0(b,k)=B_+(b)\chi(k)J f_\omega$，$\chi(0)=1$。$\omega$ 有充足消矩。改用 $\chi_0(Y)$ 表 $\chi$ 的逆变换，取 $\chi$ 积分非零，即 $\chi_0(0)\ne0$。对 $H_f=b\int f(Y+x)\mu(dx)$ 的输出在 $k$ 全轴作逆变换求 $Y=0$，在 $1<b<2$ 用一份固定光滑窗配对，除去固定非零系数后恰读
$$
                       G(f)J f_\omega .
$$
这是 02 [外横频积分][trace]，不在输出上直接对 $k$ 作微分。令
$$
       f(y)=e^{iqy}(1-\theta(y/t))\zeta(y/R),\qquad
                            1\le R\le q^{d_0},
$$
$\zeta$ 光滑紧支、零附近为一，$d_0$ 固定任意大。先将输出积分乘 $\psi(k/q)$，$\psi=1$ 在一的小邻域且支在 $(3/4,5/4)$。误差在普通范数中为任意预定逆幂。确实先积分 $b$，用 $H_f$ 的横卷积式和 $\chi$ 的紧支，只需控制 $\widehat f$ 在 $|k-q|\gtrsim q$ 上的一次尾，按 $qt\ge q^\epsilon$ 分部即得。下文也允许固定倍改动 $q,t$ 以及任意固定幂的大端。

按调制稿 (4)，在 $M\le q^d$ 与上述外盒上将 $H_fu_0$ 换为 $D_n j_0(f)$。$n=q^\rho$，$\rho$ 稍后取，$D_n$ 的平移转移已截到 $|\Delta a|+|\Delta b|+|\Delta k|\le Cn$。外部积分再付 $C\sqrt q$。要取得 $q^{-J}$，先定所需普通误差阶和上端半光线截断，再取足够高的近似阶和消矩阶，因 $f$ 的固定阶代价及输出能量都至多为固定幂。对 $D_n$ 用到的任意固定次数 $m$ 的 Lorentz 和平移导数仍至多 $C_m n^{C_m}$，只需将该稿一次群磨光的核求 $m$ 次导数，截频的误差按同样多的半范数处理。**近似误差本身不求导。**

## 固定横位置的非驻相

现在按 $a_{\rm out}$ 的二幂带 $A\gtrsim q^2$ 作光滑分片，$A\lesssim 1+q^{2d}$。先把 $j_0(f)$ 写成 $\int f(y) j_y\,dy$，$j_y$ 的偏振是
$$
           b'\exp(-ik'y)c_T
$$
乘固定常数，采用调制稿中 $b',k',M'$ 的坐标。计算某一带时可先对 $j_y$ 乘光滑截断
$$
          a'\asymp A,\quad k'\asymp q,\quad
          c q^2/A\le b'\le C n,\quad M'\le C\sqrt{An},
                                                                    \tag{3}
$$
在可贡献的区域恒一。前三项由平移转移截断及 $2a'b'\ge(k')^2$，末项由壳关系。低端的 $b'$ 截断只在 $k'$ 不属所需区域才可能碰界。可只用 $a'/A,k'/q,b'/n$ 三个光滑因子，余下两界自动。$\mathcal J'=M'S'$，$|S'|\le2$。反向零旋转为
$$
  N'=i(k'\partial_{b'}+a'\partial_{k'})+\mathcal J'/b'.
$$
对第 (3) 带截断后的 $j_y$ 有
$$
       \|(N'-a'y)^l j_y\|\le C_l q^{C_d} n^{C_l}(A/q)^l .
                                                                    \tag{4}
$$
$C_d$ 可不依赖 $l$。因为指数因子精确消去，$N'$ 不改 $a'$，每次微分新增至多 $C_l A/q$，其中 $|k'|/b'\le CA/q$，$M'/b'\le C\sqrt{A/b'}\le CA/q$，再微分 $1/b'$ 仍有该种上盖。初始真空波体积只付 $q^{C_d}n^C$，用同一中心窗的 $C\,dM'$ 上盖。由乘积法则及 $[N,a]=0$，
$$
     \|(N-ay)^l D_n j_y\|
           \le C_l q^{C_d} n^{C_l}(A/q+|y|)^l .                  \tag{5}
$$
这里 $N,a$ 在输出作用，交换通过 $D_n$ 时使用相应的平移和群导数。

在输出配投影 $P$ 中任意单位内部波乘上述外部光滑窗，含 $A$ 的分片。$N-ay=iV+a(B_k-y)$，其中
$$
           V=k\partial_b+a\partial_k,\qquad B_k=2MS/(M^2+k^2).
$$
在积分区域 $|y|\ge8t$，$|B_k|\le2t$。因而可除以 $a(B_k-y)$。更精确地，每次配对用
$$
     w=\frac{1}{a(B_k-y)}\big((N-ay)w-iVw\big)
$$
把第一项作用到被测向量，第二项把 $V$ 分部到系数与外测试。$V$ 对 $db\,dk/b$ 无散度。$V a=0$，$V^m B_k$ 的模至多 $C_m t(A/q)^m$，这由固定 $M,S$ 对 $k$ 直接微分得出。外测试的 $m$ 阶导数也只多付 $(A/q)^m$，因为 $A/q\gtrsim q$。因此每个分母及其 $m$ 阶导数至多付
$$
                 C_m(A|y|)^{-1}(A/q)^m .
$$
可先将 $M,S$ 限在内部紧段、有限行再解除。迭代 $l$ 次，用 (5)，配对绝对值至多
$$
         C_l q^{C'_d} n^{C_l}
                    \left(\frac1{q|y|}+\frac1A\right)^l.           \tag{6}
$$
$C'_d$ 含外窗体积，不随 $l$ 变。给定 $d,d_0,J,\epsilon$，先增大 $l$ 使 (6) 足够支付大端 $R$、所有二幂段和所求误差，再取 $\rho$ 足够小。由此得到消矩波上的 $O(q^{-J})$。截断 (3) 已在 $N$ 的每次使用之前加入，不对真空分布在 $b'=0$ 求普通导数。
## 固定切线和原预解

上段允许在有限中心窗上将 $q,t,R$ 乘互相适配的有界正函数，保持 $qt$。取 $q_\tau=e^\tau q,\ t_\tau=e^{-\tau}t,\ R_\tau=e^{-\tau}R$。$j_y$ 的估计保持一致，按 $y$ 积分时 $f_\tau(y)$ 只用上确界和支撑，$|B_{q_\tau}|\le t_\tau$ 是原谱窗的准确换元。$\omega_\tau$ 作[调制稿](carrier.md)中的中心 Fourier 展开。由此去掉中心积分，只有固定阶 $\omega$ 半范数损失。

选 $R=q^{d_0}$，$d_0$ 足够大，原波的截断尾由 $G(\mathbf1_{|x|\ge R})\le Q/R^2$ 及 $Qu$ 的范数支付。预解参数的近似单位和消矩补偿依调制稿末段。先对固定消矩波将 $J$ 留出一份余量，再按已用到的 $\omega$ 半范数阶数选宽度 $q^{-\rho'}$，$\rho'$ 充分小，最后增大近似单位的零矩数。误差只用普通范数。补偿的第 $L=2^i$ 档代价 $L^{-2j+\delta_+}$，在 $L\le\sqrt q$ 时 $q'=q/L\ge\sqrt q,\ t'=Lt,\ R'=LR$，故 $q't'=qt$，$R'$ 和新的上端 $q^d/L$ 都是 $q'$ 的固定幂以内。若 $t'>1$，上述证明原样可用，因 $t'\le |y|/8$，且横窗改用更大的支撑并不增加 Fourier 尾。取上面的 $J$ 充分大仍有任意所需上盖。在 $L>\sqrt q$ 时直接按普通范数求和得 (1)。横反射给负 $q$ 版本。

最后 $G(e^{iqx}(1-\theta(x/t)))$ 在 $D=(1+M^2)^{1/2}$ 图上的范数至多 $C(1+q+t^{-1})$。实虚部分别用[内部质量型 (1)–(2)][mass]的相位和一个在 $[-1,1]$ 上等于恒等的光滑紧窗作函数演算即可。故 $M>q^d$ 部分至多 $C q^{1-d}$，选 $d>j+2$ 后得到无质量限制的 (1) 和 (2)。

[tally]: ../../20261211-ising-c4-02-entropy/pencil/tally.md
[magnetic]: ../../20261211-ising-c4-02-entropy/pencil/magnetic.md
[trace]: ../../20261211-ising-c4-02-entropy/pencil/trace.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
