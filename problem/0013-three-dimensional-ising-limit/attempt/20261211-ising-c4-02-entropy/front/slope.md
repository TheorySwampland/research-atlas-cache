# 真长度带内的静止自旋上尾

Lacia，`ising-02`。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，增广网。采用[共同谱带的角表示 (1)–(5)](hankel.md)、12 [单向低侧稠密性 (1)](../../20261212-ising-12-scale-flow/sharp.md)与[双向上端 (1)–(2)](../../20261212-ising-12-scale-flow/cone/triangle.md)、[真实长度 (1)](../review/orbit.md)、[内部质量型 (1)–(3)](../review/internal.md)、t16y [余弦传播 (2)](../../20261211-scale-rigidity/sphere/rest.md)的证明和各自候选输入。采用 07 [全空间非真空零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。以下可逐翻号扇区使用。质量重数不要求有限。

## 结论

内部质量 $M$ 与整数静止自旋 $S$ 强对易。对任意 $r>0$，写 $\mathcal L_r=\mathbf1_{\Lambda\le r}\mathcal K$。有线性稠密子空间 $\mathcal T_r\subset\mathcal L_r$，其向量 $w$ 都可取在 $M$ 和 $MS$ 的所有次幂域，且逐个向量满足
$$
   \boxed{\begin{aligned}
     \|e^{c_w |S|}\mathbf1_{2|S|\ge r M}w\|&<\infty
                                            &&\text{某个 }c_w>0,\\
     \|e^{a |S|}\mathbf1_{2|S|\ge C_a r M}w\|&<\infty
                                            &&\text{每个 }a>0 .
   \end{aligned}}                                                     \tag{1}
$$
$C_a$ 只依赖 $a$。每份 $w$ 的第一行还可将 $r$ 略减。另有
$$
    \boxed{\quad
       \|\mathbf1_{M\le L,\,|S|\ge m}w\|
                 \le\frac{(C_w(1+L))^{2m+1}}{(2m)!}
                         \quad(m\ge1,\ L>0).
           \quad}                                                    \tag{2}
$$
上式可对 $\mathcal T_r$ 中的单向量取 $C_w$，不对单位球一致。$r/2$ 来自下面的推进优化和 Bessel 核，未证明是最小可能斜率。未声称真长度带投影保持各图。

## 双向预算在内部质量上的读数

按 $4ab=M^2+k^2$，$E=a+b$。先取同时满足 $Q_+\le A$ 和 $Q_-\le B$ 谱支撑的 $v$，$A,B>0$。在本轴适配分解中取 $0<b_0<b_1$、$|k|\le K$ 的二次可积测试 $\eta$，
$$
          w=\int \overline{\eta(b,k)}v(b,k)\,\frac{db\,dk}b,
                      \qquad \sigma=\sqrt{A/b_0}.
$$
$Q_+=b(Y^2+\Lambda^2)$ 给 $\Lambda\le\sigma$，因内部投影穿过末端的积分。在不推进时，$M\le L$ 及所用外带有 $E\le C(1+L)^2$，由双向上端 $P\le A+B$ 和角表示 (1) 得 (2)。具体在角频 $q=2\max(|J|,|S|)\ge2m$ 对该式取上确界后用正交和。若 $(2m)$ 小于式中底数，可放大常数使右侧大于普通范数；否则序列由首项控制。$J$ 是绕原点空间转动。

现用轴向推进使 $b$ 变为 $\tau b$，$Q_+$ 的预算变为 $\tau A$，$Q_-$ 的预算为 $B/\tau$。内部 $M,S$ 不变。变换后的外带、$M\le L$ 对应
$$
       P\le\lambda=\tau A+B/\tau,\qquad
       E\le E_*=\tau b_1+(L^2+K^2)/(4\tau b_0).
$$
第一份是整个输入的谱上端，第二份用在输出投影，二者不作交换。取 $\tau=\sqrt L$，$L\to\infty$，则
$$
          L/E_*\to0,\qquad 2\sqrt{\lambda(E_*+2L)}/L\to\sigma .      \tag{3}
$$
故第二份预算的大小不进入极限斜率。

## Bessel 的轮廓

沿用角表示的 $q=l+n$，令 $d=E-M$，$D_*=E_*+2L$。由该稿 (3) 的第 $n$ 份逆变换，只须上盖
$$
            J_q(2\sqrt{hd})\left(\frac{d+2M}{d}\right)^{n/2},
                       \qquad 0<h\le\lambda,\quad 0<d\le E_*.
$$
把 $J_q$ 写成 $d^{q/2}$ 乘 $\exp(\sqrt h(z-d/z))$ 的 $z^q$ Laurent 系数，直接展开指数即得。在 $|z|=\sqrt{D_*}\,e^s$，$s>0$，用 $\log x\le x-1$，上式模的对数至多
$$
    -qs-\frac q2\left(1-\frac{d+2M}{D_*}\right)
       +\sqrt{\lambda D_*}\big(2\sinh s+(1-d/D_*)e^{-s}\big).
$$
任取 $\epsilon>0$。若 $q\ge (1+\epsilon)\,2\sqrt{\lambda D_*}$，先选 $s$ 充分小使 $\sinh s/(1+\epsilon)<s$，再用 $L/D_*\to0$，得 $-c_\epsilon q$ 上盖。确实 $1-(d+2M)/D_*$ 项系数非正，未被吸收的一项至多 $q L/D_*$。若把 $1+\epsilon$ 换成充分大的 $C_a'$，先选 $s>a+2$，衰减指数可大于 $a$。

逆变换用 Cauchy，积分 $h\le\lambda,E\le E_*$ 只多付 $\sqrt{\lambda E_*}$，角与质量平方和不增加常数。撤去推进，再用外测的 $\|\eta\|$。对任何 $r'>\sigma$，把 $L=2m/r'$ 代入，所有 $|S|\ge m$ 的输出 $q\ge2m$，故
$$
     \|\mathbf1_{M\le 2m/r',\, |S|\ge m} w\|
                       \le C_{v,\eta,r'} e^{-c_{\sigma,r'} m}.       \tag{4}
$$
类同加大 $r'$ 为 $C_a r'$ 后可将指数取为 $2a+1$。按单个 $|S|=m$ 求平方和得到 (1) 对 $r'$ 的版本。此处对联合谱的高于斜线部分积分，未导出 $e^{a|S|}$ 的无截断上盖。

## 稠密性

先说明 $\Lambda$ 在正轴没有本征值。对 $r>0$ 取 $F_\epsilon(l)=(l-r)\chi((l-r)/\epsilon)$，$\chi$ 光滑紧支、零点邻域为一。由内部型，$[F,[M^2,F]]/2=F'(\Lambda)^2$ 于正长度紧支窗成立，可用有界二阶矩逼近，或用余弦传播稿 (2) 中的剖面和支配收敛。对 $v\in\operatorname{Dom} M^2$，
$$
    \|M F_\epsilon(\Lambda)v\|^2
      =\Re\langle M^2v,F_\epsilon^2 v\rangle+\|F_\epsilon' v\|^2 .
$$
$F_\epsilon\to0$ 一致，$F_\epsilon'(\Lambda)\to\mathbf1_{\Lambda=r}$ 强。对两个窗之差用同一式，知 $M F_\epsilon v$ 是 Cauchy 列，故由闭性其极限为零。于是 $\mathbf1_{\Lambda=r}v=0$，得断言。

给定 $r_0<r$ 与 $h\in\mathcal L_{r_0}$。选窄的 $[b_0,b_1]$、小的 $Y_0>0$ 和 $A$ 使
$$
                 b_1(Y_0^2+r_0^2)< A < b_0 r^2 .
$$
把 $h$ 乘以 $b,Y$ 上这个矩形内的普通单位波 $\xi$。真长度式给 $Q_+<A$ 的谱支撑。用 12 低侧稠密性取 $Q_+\le A$ 且各有有限 $Q_-$ 预算的波逼近，始终可去真空。再取 $\eta$ 为 $\xi$ 在 $b,k$ 表示的横频截断，充分大 $K$ 使 $\langle\eta,\xi\rangle\ne0$。沿逼近列用同一个外收缩除回此数，故 (4) 所给向量在 $\mathcal L_r$ 中可逼近 $h$。$r_0\uparrow r$ 用无正原子。

每份逼近项按 $\sqrt{A/b_0}<r$ 留有长度余量。可再乘 $\varphi(\epsilon M)$，其中 $\varphi$ 偶 Schwartz，$\varphi(0)=1$，时间 Fourier 支在 $[-1,1]$。这至多增加 $\epsilon$ 的长度，保留 (1)–(2)，且强趋原向量。由 (1) 及余下扇形 $2|S|\le r M$ 得各次质量与转动图。取此类波的有限线性张成完成证明。
