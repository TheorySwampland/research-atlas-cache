# 单条径向轨道的充分条件

ising-c4-02，Lacia。此页替代 [单边估计 (2)](flow.md#设定) 的全域要求。保留 $H=M^2/2,\ Q=\Lambda^2$、$U_t=e^{itD}$、$W_c=e^{icQ}$、$\mathcal E,\mathcal V$、$T=H+Q/2$、$F=e^{-Q/2}$，以及该稿的 $Q$ 伸缩关系和 [饱和式 (1)](flow.md#设定)。另需 $\mathcal V\cap\operatorname{Dom}D$ 是 $D$ 的算子核。无需假定任何非零 $t$ 的 $U_t$ 保持 $\mathcal E$。

## 磁场

沿用 [磁标量稿](../scalar.md) 的全部上游条件，$j=d-1,\ \delta=d-1/2$，
$$
                     v=J[M^j e^{-M^2/2}].
$$
只要有某个 $\alpha>\delta$ 满足
$$
        \boxed{\displaystyle
               \int_0^\infty e^{2\alpha t}
                     \|M U_{-t}v\|^2\,dt<\infty ,}                   \tag{1}
$$
则 $K_*=0$，加权概率支撑中的全部切线以 $d$ 伸缩协变。无须先证整锥标准性。这里若不属质量域则范数读作 $+\infty$。本页没有从 Ising 证明 (1) 或饱和及一阶域前件。

## 通用版本

取任意一族满足 (1) 的输入 $v$，共享同一 $\alpha>0$，常数可依赖 $v$。取 $0<\beta<\min(\alpha,1)$，则存在共同的正交分解 $\mathcal H=\mathcal H_<\oplus\mathcal H_>$，同时约化 $H,Q,U_t$。第一空间有 [慢谱带 (6)](slow.md#双重谱表示) 的 Gamma 表示，最低权 $K$ 的谱在 $[0,\beta]$ 且在 $\beta$ 无原子。第二空间满足
$$
                   \boxed{\displaystyle
       \|\mathbf1_{\{\Lambda\le\lambda\}} P_>v\|
                \le C_v\lambda^\beta,\qquad 0<\lambda\le1 .}        \tag{2}
$$
只对此输入族作 (2) 的结论。记号 $P_>$ 为第二空间投影。若另有 [几何酉](slow.md#几何伸缩)，可令这两个空间也同时约化几何酉，因而可以应用 [最低权选择式 (2)](spin.md#任意幂的选择式)。

**弱解。** 对每个输入 $v$，置 $u(t)=F U_{-t}v$，$r(t)=FH U_{-t}v$，后者按型几乎处处定义。由 [流稿 (3)](flow.md#Gaussian-的型恒等式)，
$$
       u\in L^2_{\rm loc}([0,\infty),\mathcal V)\cap
                C([0,\infty),\mathcal H),\qquad
       \int_0^\infty e^{2\alpha t}\|r(t)\|_{\mathcal V^*}^2dt<\infty .
$$
在分布意义仍有
$$
                u'+T u=r,\qquad L_-u=r,\quad L_-=T-Q-iD .           \tag{3}
$$
第二式由 (3) 的型恒等式。为证第一式，取 $w\in\operatorname{Dom}D\cap\mathcal V$，由
$u(t+s)=U_{-s}\exp(-(e^{2s}-1)Q/2)u(t)$ 及 $\|Qu(t)\|\le C\|v\|$，对 $\langle w,u(t)\rangle$ 求右导数得 $-i d(w,u(t))-q(w,u(t))$，在此配对中也可读作 $-i\langle Dw,u(t)\rangle-\langle w,Qu(t)\rangle$。后一个写法在 $t$ 上连续。为延拓到全部 $\mathcal V$，以下补充一个不依赖该交集在 $\mathcal V$ 型稠密性的论证。

有界连续型 $d$ 使差商 $(U_{-s}-I)/s$ 在 $\mathcal V\to\mathcal V^*$ 范数中局部一致有界，由 [饱和式 (1)](flow.md#设定) 的弱导数和两次一致有界原理即得。因 $u(t)\in\mathcal V$ 几乎处处，任意 $w\in\mathcal V$ 的同一右差商分为
$$
 \left\langle w,\frac{U_{-s}-I}s u(t)\right\rangle+
 \left\langle w,U_{-s}\frac{e^{-(e^{2s}-1)Q/2}-I}s u(t)\right\rangle.
$$
两项分别受 $C\|w\|_{\mathcal V}\|u(t)\|_{\mathcal V}$ 和 $C\|w\|\|Qu(t)\|$ 支配。对紧时间测试作支配收敛，得 $u'=-iD u-Q u$，即 (3)。

**谱提取。** 取 $P=\mathbf1_{[0,\beta)}(T)$。对每个输入仍由
$$
          a_v=P Fv+\int_0^\infty e^{sT}P r(s)\,ds
$$
在 Hilbert 范数定义。由 Cauchy–Schwarz 及 $\alpha>\beta$，低谱部分与 $e^{-tT}a_v$ 的差在 $\mathcal V$ 至多 $C_v e^{-\alpha t}$。高谱部分分成 $[\beta,\beta+1)$ 和 $[\beta+1,\infty)$。前段因谱有界，常数变易及 $\int e^{\beta s}\|r(s)\|_{\mathcal V^*}ds<\infty$ 给 $C_v e^{-\beta t}$ 的 $\mathcal V$ 范数界。后段对 $e^{\beta t}\mathbf1_{[\beta+1,\infty)}(T)u(t)$ 用能量等式，此时 $T-\beta\ge c_\beta(1+T)$，吸收一半后剩余受 $\int_0^\infty e^{2\beta t}\|r(t)\|_{\mathcal V^*}^2dt$ 上盖。可先在有限谱带积分再去上盖。故
$$
  \|u(t)-e^{-tT}a_v\|^2+
        \int_t^{t+1}\|u(s)-e^{-sT}a_v\|_{\mathcal V}^2ds
                                       \le C_v e^{-2\beta t}.       \tag{4}
$$
重复 [流稿 (8) 的矩唯一性](flow.md#取出缓慢的谱)，得到 $L_- E_T(I)a_v=0$ 对所有谱集 $I$ 成立。其谱投影张成的闭包（遍历全部输入）记为 $\mathcal P_0$。该空间自动约化 $T$，且 $L_-$ 在其上恒零。

**最低态与约化。** [慢谱带 (1)](slow.md#最低态公式) 的第一步原本用 $U_{-t}$ 保持 $\mathcal V$，这里改为直接对
$$
                  g(s)=e^{-(e^{2s}-1)Q/2}e^{sK}v_0,
                  \qquad v_0\in\mathcal P_0,\quad K=T|_{\mathcal P_0}
$$
用 $\mathcal V$ 上的等式 $g'=iDg$。对 $s>0$ 左边是 Hilbert 向量。对 $\mathcal V\cap\operatorname{Dom}D$ 测试，利用该交集为 $D$ 的算子核，得 $g(s)\in\operatorname{Dom}D$，导数等式强成立。将 $U_{-s}g(s)$ 微分，得 $g(s)=U_s v_0$。于是 [慢谱带 (2)–(6)](slow.md) 的证明全适用。$\mathcal H_<$ 由 $\mathcal P_0$ 的 $Q$ 谱演算生成，约化 $H,Q,U_t$，且有 Gamma 变换。由 $P_>u(t)=F U_{-t}P_>v$，(4) 即给 (2)。

**几何伸缩。** 若有 $V_s H V_s^{-1}=s^2 H,\ V_s Q V_s^{-1}=s^{-2}Q$，它与 $U_t$ 对易。这是因为比较 (1) 的一次项（此处指 [饱和式 (1)](flow.md#设定)），$d(V_s v,V_s w)=d(v,w)$。用 $\mathcal V\cap\operatorname{Dom}D$ 作核，两槽测试即可传到算子共轭。置 $Z_t=V_{e^t}U_t$。它与 $Q,D$ 对易，而在已经得到的 $\mathcal H_<$ 上还有
$$
                      H Z_t v=Z_t H v\qquad
                          (v\in\mathcal H_<\cap\operatorname{Dom}H).
$$
这是因为 [慢谱带 (6)](slow.md#双重谱表示) 已在该处给出 $U_t H U_t^*=e^{-2t}H$，再用几何伸缩抵消。于是 $Z_t\mathcal P_0$ 仍然约化 $T$，满足 $L_-=0$，最低权仍在 $[0,\beta)$。具体对 $v_0\in\mathcal P_0$，$H,Q,D$ 都有算子意义，$T Z_t v_0=Z_t T v_0$，以 $T$ 的自伴性和有界限制得约化。将 $\mathcal P_0$ 换成全部 $Z_t\mathcal P_0$ 的闭张成，重做上段，仍有 (2)。这样得到的 $\mathcal H_<$ 也约化 $V_s$，$\mathcal P_0$ 上 $Z_t$ 与 $K$ 对易，故 [角因子式 (5)](mass.md#几何酉的角向部分) 成立。

## 一枚波覆盖整个磁通道

在 (1) 下取 $\delta<\beta<\min(\alpha,1)$。只用 [磁场应用](application.md#磁点波) 的分段估计，将其中的测试换成 $P_>v$，以 (2) 替换全域上界，即得
$$
       \Phi(P_>v)=0,\qquad
           \Phi(w)=\int_0^\infty M^{d-1}(J^*w)(M)\,dM .
$$
这里 $v$ 已在 $\mathcal E$，而 $P_>$ 约化 $H$，所以 $\Phi(P_>v)$ 有限。由质量谱交织，
$$
           \Phi(P_> v)
             =\|P_>J[M^{d-1}e^{-M^2/4}]\|^2 .
$$
可先把 $\Phi$ 加质量截断再移出两份指数。因此 $P_>J=0$，只需用 $M$ 的全部谱乘法作用于右边的 Gaussian。由 [最低权选择式 (2)](spin.md#任意幂的选择式)，在几何约化后的最低带上 $K=\delta$、$B=0$ 于磁波方向，故由 [慢谱带 (6)](slow.md#双重谱表示) 得 $\Lambda L=LR$。再由 [Mellin 精确式 (4) 后](../mellin.md#复核后的精确式) 和 [点波判据](../charge.md#判据) 即得结论。

## 偶扇区

若 (1) 对 [接触项 (7)](../contact.md#大动量剩下的极限) 中的测试族成立，取 $\alpha>1/2$ 且 $\beta=1/2$，则最低带没有 $K=1/2$，由 [选择式 (2)](spin.md#任意幂的选择式) 两个通道的最低带投影皆为零。因此 (2) 直接给出所需 $O(\sqrt\lambda)$。每个输入可单独选择 $\alpha>1/2$ 及其最低带。这里仍需 $Q$ 是所测长度的平方，若使用 $h$ 与光面二阶矩的识别，要保留相应上游条件。
