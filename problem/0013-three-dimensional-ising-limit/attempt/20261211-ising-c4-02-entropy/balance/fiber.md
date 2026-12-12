# 单枚切线的余弦尾和有限尺度平均

ising-c4-02，Lacia。沿用[截锥稿](cone.md)中 ising-c4-08 及上游候选假设。本页的单枚切线结论不使用[局部长度](length.md)或不变测度。

## 命题

固定任意实际切线 $X$。按[质量谱 (4)–(7)](../../20261211-conformal-locality/choice/comparison/mass.md)记 $\rho_X=\rho_{0,X}$，$\rho_X([0,L])\le C L$。在单个纤维的光向分解中，令 $J_X:L^2(d\rho_X)\to\mathcal K_X$ 是 $\ell=-M^{-2}\Theta_M$ 真空波的等距嵌入，$P_{R,X}=\mathbf1_{(R,\infty)}(\Lambda_X)$。使用 [ising-c4-08 的三半阶核和余弦核](../../20261211-ising-c4-08-even-spectrum/tail.md) $\mathcal H,\mathcal C$。

对每个 $R>0$，存在唯一向量 $d_X(R)$，使任意 $F\in C_c^\infty(0,R)$ 有
$$
        P_{R,X}J_X\mathcal H F=0,\qquad
        P_{R,X}J_X\mathcal C F=d_X(R)\int F(r)\,dr .                \tag{1}
$$
通过测试的光滑性，左右均有意义，不要求 $\rho_X$ 对 $dM$ 绝对连续。令 $D_X(R)=\|d_X(R)\|^2$。则
$$
 \begin{split}
 D_X(R)&\text{ 非增、右连续},\qquad 0\le D_X(R)\le C/R ,\\
 D_{\sigma_{\log a} X}(R)&=aD_X(aR),\\
 \big[D_X(R)=0\text{ 对一切 }R>0\big]
       &\ \Longleftrightarrow\quad X\in F_{\rm fix}.                \tag{2}
 \end{split}
$$
$F_{\rm fix}$ 即此前记为 $F$ 的伸缩不动点集。单枚切线还满足
$$
   \int_0^\infty D_X(R)\,dR
       \ \le\ \int_0^\infty \frac{d\rho_X(M)}M
       \ =\ \frac{\pi}{6}\int_{\mathbb R} b(\sigma_tX)\,dt .        \tag{3}
$$
允许无穷。若采用[截锥稿](cone.md)的 $m$，则 $q_m=\int_S D_X(1)\,dm(X)$。

## 只平均一个有限区间

记 $Y=\sigma_{\log a}X$。由 $b_Y(t)=a^6 b_X(at)$ 及上述质量谱换元，
$$
       \rho_Y=a\,(M\mapsto aM)_*\rho_X .
$$
在任意有界正长度区间 $I\subset\mathbb R$ 上以 $dt$ 平均 $Y=\sigma_tX$。用 $M=e^t u$ 得
$$
  \int_I d\rho_{\sigma_t X}(M)\,dt=w_I(M)dM,\qquad
         w_I(M)=\int_{\{u:\log(M/u)\in I\}}\frac{d\rho_X(u)}u
                                  \le C(1+|I|) .                   \tag{4}
$$
上盖由 $\rho_X([0,L])\le CL$ 按二幂区间求和。取直积分时保留 $t$ 为标签，允许同一切线出现多次。于是有一份有界交织算子
$$
             J_I:L^2(dM)\longrightarrow
                          \int_I^\oplus\mathcal K_{\sigma_t X}\,dt,
   \qquad \|J_I f\|^2=\int|f|^2 w_I\,dM.
$$
对光滑质量波，截面正是 $J_{\sigma_tX} f$。对一般 $dM$ 等价类只在直积分中定义。这里的单纤维及直积分 $\mathcal K$ 可由[三维截锥稿 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/parabola.md)的外部 Weyl 表示取得。也可先固定 $X$ 的表示，对其它 $t$ 以实际切线换单位的酉搬运，从而选择同一可测模型。$J_X$ 对 $L^2(d\rho_X)$ 的等距性按单纤维 Poincaré 谱及 $\ell$ 的定义给出。先在紧含正质量的动量窗上取波，按范数延拓。

该端截锥稿 (5)–(7) 的 $j=2$ 列只用 $J_I$ 有界。具体地，除以其算子范数，零情形直接成立。所得收缩交织推进，且把参考 $M^2$ 局域实波送到真实截锥实空间，由 $M^2\ell=-\Theta_M$。该稿条带法只要两条边的范数上盖，Tomita 图关系给另一边为同一个收缩夹两端的反酉。故
$$
           P_{R,I}J_I\mathcal H F=0
                     \qquad(\operatorname{supp}F\subset[0,R]),
$$
其中 $P_{R,I}$ 为逐纤维投影。不使用整体伸缩群，截锥几何和半边模包含只要求各自的 Poincaré 协变。

## 拆回指定的一枚切线

设 $U_a:\mathcal K_{\sigma_{\log a} X}\to\mathcal K_X$ 是单位换元的内部酉。由[标准实空间稿 (2)](../../20261211-ising-c4-08-even-spectrum/net.md)的逐纤维实现和截锥几何，
$$
        U_a P_{R,\sigma_{\log a}X} U_a^{-1}=P_{aR,X},\qquad
        U_aJ_{\sigma_{\log a}X} f=J_X[\sqrt a\,f(a\,\cdot)] .       \tag{5}
$$
第一式来自几何单位换元使 $Q$ 变成 $Q/a$、$b_{\rm null}$ 变成 $ab_{\rm null}$。第二式为该端截锥稿 (4) 的分量，范数按 (4) 前的 $\rho$ 变换核准。楔模共轭的相容性由单面复共轭及空间反射，乘 $M^{-2}$ 与之相容。

固定 $R>0$、$F\in C_c^\infty(0,R)$，取 $I=(0,1)$。上节给几乎每个 $a=e^t$ 上的三半阶零投影。经 (5) 搬回，得到
$$
             P_{aR,X}J_X[\sqrt a\,(\mathcal H F)(a\,\cdot)]=0 .
$$
取 $a\downarrow1$ 的一列，质量函数在 $L^2(d\rho_X)$ 中收敛，因其在零处有界、无穷远快降，且各估计对 $a$ 一致。投影强收敛至 $P_{R,X}$，即得 (1) 第一式。这一步使结论对指定的 $X$ 成立，不需再取几乎处处版本。

若 $\int F=0$，则 $r^{-1}\int_0^r F(z)dz-F(r)$ 仍属于 $C_c^\infty(0,R)$。用[余项稿 (5)](../../20261211-ising-c4-08-even-spectrum/tail.md)，其 $\mathcal H$ 变换正好是 $\mathcal C F$。两边连续，故在单纤维上也相等。由此得 (1) 第二式。取 $R'>R$，在 $[0,R]$ 内用同一积分一测试，得 $P_{R',X}d_X(R)=d_X(R')$，这给单调与右连续。由 (5) 再用 $a^{-1/2}F(\cdot/a)$ 的积分为 $\sqrt a\int F$，得到 (2) 的换元。

## 总积分和零值判据

在 (1) 中用光滑函数逼近 $F=R^{-1}\mathbf1_{[0,R]}$，逼近者仍积分一且有统一 $O(1/R)$ 变差。其余弦变换有上盖 $C\min(1,(MR)^{-1})$，由 $\rho_X$ 的增长界，此上盖在 $L^2(d\rho_X)$ 中平方范数至多 $C'/R$。因此
$$
       d_X(R)=P_{R,X}J_X\left[\sqrt{2/\pi}\,
                                      \frac{\sin(MR)}{MR}\right].
$$
这证明 (2) 的上界。取范数平方后对 $R$ 积分，使用余弦变换等距性或正弦积分得 (3) 的不等式。又由质量谱稿 (7) 在水平动量积分，
$$
          b_X(t)=\frac1{4\pi t}\int M^4 e^{-tM}\,d\rho_X(M),
$$
故 $\int_0^\infty t^5 b_X(t)dt=(6/\pi)\int M^{-1}d\rho_X(M)$。这就是 (3) 的等式。按截锥稿的 $\sigma$ 有限 $m$ 直积分时，以同一光滑积分一测试取 $R=1$，便有 $q_m=\int D_X(1)dm$。可测性用截锥实空间的可数表、模图的可测正交投影和有界谱演算。

若 $X$ 固定，迹为零，故 (1) 给全部 $D_X(R)=0$。反过来，若全部 $D_X(R)=0$，则按 (2) 换元和 (1)，$I=(0,1)$ 上的有界嵌入满足
$$
   P_{R,I}J_I\mathcal C F=0
       \qquad\big(F\in L^2(dr),\ \operatorname{supp}F\subset[0,R]\big).
$$
由内支撑光滑函数稠密及 (4) 的有界性即可推广。于是 [ising-c4-08 余弦支撑后的证明](../../20261211-ising-c4-08-even-spectrum/criterion.md)仍适用。阶梯逼近只用 $J_I$ 有界及楔模交织。用有限 $dt$ 直积分的极端配对、齐次波消去和可数表拆回单纤维，得到 $L_I(f_s)$ 在相应小菱形的局域实空间中。沿二幂 $s\downarrow0$，由[实空间投影 (5)](../../20261211-ising-c4-08-even-spectrum/screen.md)，
$$
       \|e^{-\widehat D}L_I(f_s)\|
                  \le C s^{p'}\|L_I(f_s)\|\le C_I s^{p'-1}
                         \longrightarrow0,\qquad p'>1.
$$
最后一个上盖只用 (4) 中 $w_I\le C_I$。若 $X$ 非固定，$\rho_X$ 非零，(4) 使 $w_I dM$ 非零。取实光滑概率窗，左侧平方的极限是把 $e^{-2p^0}$ 对 $w_I(M)dM\,d^2\mathbf p/((2\pi)^2 2p^0)$ 积分，严格为正。矛盾，得 (2)。

**界限。** 单距离 $D_X(R)=0$ 未在这里推出 $X$ 固定，只用了所有 $R$ 的共同零值。若 $\int_{\mathbb R} b(\sigma_tX)dt<\infty$，(3) 仅给 $d_X$ 的总平方范数可积。把这一结论当成所有尾均消失会遗漏可能的游走轨道。
