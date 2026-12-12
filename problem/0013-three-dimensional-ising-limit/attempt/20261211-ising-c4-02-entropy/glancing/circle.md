# 零代价时的角分布

Lacia，ising-max-02。沿用[相对位置 (1)](shape.md)及[一维能量 (4)](string.md)。仍要求一枚参数使[投影代价 (1)](channel.md)为零。另用 t16w [反向零旋转 (1)、(3)][rotation]及其[奇扇区传递][odd]（Git blob acb46c9eb72e、e27e43c81517）。采用这些候选稿中原增广网的混合式与图核，不用反测例的特定质量作用。**勘误保留**，反向零旋转稿原单频论证缺一次质量，本页只用本端[任意横窗 (1)](../pencil/profile.md)（775329670c10）取得磁预解窗的相应图。

## 结论

在所述前提下，压缩后的相对位置律精确为
$$
 \boxed{\quad
     d\sigma(t)=\frac{2dt}{\pi(1+t^2)^2},\qquad
        \Pi\mu(e^{iqx})\Pi=(1+|q|\Lambda)e^{-|q|\Lambda}\Pi .
       \quad}                                                       \tag{1}
$$
此处 $\Pi$ 是内部单磁子空间投影。公式在单条实际切线上成立，不以该条切线已伸缩协变为前提。与 t16w [固定点形状][fixed]的区别在于，这里不取整锥极限，并且只从单次预解投影的零代价归约。未把两次压缩的乘积等同于乘积的压缩。

## 混合式的一个不紧支槽

记 $\mathcal J=MS$，$G_f=\mu(f)$，$D=(1+H)^{1/2}$。取 $v=U(a),u=U(1)$，$a>0$，它们都被 $\mathcal J$ 消去。对实光滑紧窗 $f,g$，
$$
  \langle v,[G_f,[\mathcal J,G_g]]u\rangle
   =\langle v,(\mu(x f'g'-(fg)')+\mu(f')G_g+\mu(g')G_f)u\rangle .
                                                                    \tag{2}
$$
左侧只保留 $\langle\mathcal J G_f v,G_g u\rangle+
\langle G_g v,\mathcal J G_f u\rangle$，按一阶图和负一阶图读。确实联合谱意义下 $D^{-1}\mathcal J G_f v,D^{-1}\mathcal J G_f u$ 为二次向量，$G_g u,G_g v$ 有质量一阶图。应用[混合式 (3) 前的两槽逼近][rotation]时，对两份实紧窗均用任意横窗稿给以上两图，另一端在共同 $\operatorname{Dom}D\cap\operatorname{Dom}(D^{-1}\mathcal J)$ 图核逼近，先用共同核再将 $\mathcal J$ 移至已知有负一阶图的槽。这里不需要 $G_g$ 在全部自旋图上有界。

取 $g_R(x)=x^2\chi(x/R)$，$\chi$ 实光滑紧支且原点邻域为一。则 $G_{g_R}u\to Q u$ 在质量一阶图成立，$Q=\Lambda^2$。普通范数由 $Q u$ 可积及共同谱测度支配。图收敛由[单磁范数 (2)](../front/variance.md#磁波的质量图恒等式)用于两窗之差，导数受 $C|x|$ 控制；$v$ 同样。按单磁约化，$Qu,Qv$ 仍在静止角零行。故 (2) 左侧极限为零，按共同谱截断移回 $\mathcal J$ 即可。右侧由混合式及 $\mu(x)=0$ 得
$$
      \langle U(a),[\mu(x^2 f'-2xf)+\mu(f')Q]U(1)\rangle=0 .
                                                                    \tag{3}
$$
尤其 $\mu(g_R')$ 项在磁波上按 $\Lambda$ 一次图送零。

$U(a)$ 的复张成在单磁空间稠密，由质量平方的 Stieltjes 唯一性。于是用 $U(1)$ 的循环长度表示，(3) 给几乎处处的 $r>0$，
$$
      \int [(x^2+r^2)f'(x)-2x f(x)]\,d\sigma_r(x)=0 .
$$
$\sigma_r$ 为给定长度的单次抽样分布，可取可数测试再取共同满测集。故分布意义下 $((x^2+r^2)^2\sigma_r)'=0$，归一得 $d\sigma_r=2r^3dx/(\pi(x^2+r^2)^2)$。对 $(x^2+r^2)^{-1}$ 的 Fourier 积分按 $r$ 微分给 (1) 次式。

## 共同的局部正则性

因此[位置稿 (2)](shape.md#正轴内的正则性)中的 $\sqrt p$ 的 $H^a$ 上盖在任一固定正紧段可取共同常数，$a<2/3$。确实同一实横窗的 $b_g$ 已由 (1) 固定，在任一紧段用有限个导数离零的窗即可，任意横窗图上盖和磁量皆一致。$\sqrt w$ 的上盖还须控制 $h$ 及 $1/p$，不能仅从共同的 $\sqrt p$ 上盖得到。

[rotation]: ../../20261211-conformal-locality/marginal/rotation.md
[odd]: ../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质
[fixed]: ../../20261211-conformal-locality/light/fixed.md#加入真实角分布

## 零能密度的一致性

在上述零代价的切线上，任意 $0<a<b<\infty$ 均有一致常数使
$$
        \int_0^b \frac{dr}{p(r)}\le C_b,\qquad
        C_b^{-1} w\le p\le C_b w \quad (0<r<b),\qquad
        \|\sqrt w\|_{H^s([a,b])}\le C_{a,b,s}\quad(0<s<2/3).
                                                                    \tag{4}
$$
写 $u=1/h$，用[零能解 (3)–(4)](string.md#低质量的零能解)的坐标，$p=w u^2$，$u(0)=n(1)$ 一致上下有界，$(w u')'=w u$ 于正轴，$(w u')(0)=-1$。$u>0$，且 $w u'$ 递增。它不能在任一点为正，否则 $u$ 在某个外段非减，与 $u\in L^2(w\,dr)$ 和 $\int w=\infty$ 矛盾。由 (6) 的两面界，$\int_0^{b+1}(w+1/w)\,dr\le C_b$。

在 $[b,b+1]$ 上积分，利用 $u$ 非增，
$$
  |(w u')(b+1)|\int_b^{b+1}w^{-1}\,dr\le u(b),\qquad
  |(w u')(b)|\le |(w u')(b+1)|+u(b)\int_b^{b+1}w\,dr .
$$
第一积分由 Cauchy 有共同正下盖。故 $u$ 与通量在 $b$ 的模长之和至多 $C_b u(b)$。将一次系统反向积分到零，系数的一次范数已共同有界，得 $u(b)\ge c_b>0$。这证明前两项，并使 $|p h'|=|w u'|$ 有一致上盖。代回[位置稿 (2) 的最后一步](shape.md#正轴内的正则性)即得末项。

跨切线时，密度平方根的局部一致收敛并不直接给倒数积分的收敛。单磁约化可以保留，投影代价另有可能的奇异项，见[极限传递](resistance.md)。
