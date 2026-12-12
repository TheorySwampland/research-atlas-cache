# 在稠密磁质量窗上撤去角频率截断

**ising-05，Lacia 第二批，2026-12-12 UTC，条件证明。** 采用[两楔磁波 (1)–(4)](packet.md)、[二阶矩尾 (1)–(8)](tail.md)、[单磁角分解 (1)–(6)](../boost/spin.md)及其候选输入。固定任一实际磁切线，始终用光坐标 $u=(s-x)/\sqrt2,\ v=(s+x)/\sqrt2$。$\rho$ 为磁质量测度，$J$ 为单磁内部等距嵌入。$W_r,\Pi_j$ 为单磁角分解稿定义的真面角频率标架与投影，$\Lambda^2=\int z^2\mu(dz)$。本页的 $R$ 为大纵动量尺度。

## 结论

取[磁波稿 (4)](packet.md)的固定 $0<\gamma<1/2$ 和偶 Schwartz 稠密子空间 $\mathscr F$。对每一 $f\in\mathscr F$，$\alpha\in C_c^\infty(0,\infty)$ 非负，$\int\alpha=1$，有
$$
 \boxed{\begin{aligned}
   &\lim_{L\to\infty}\limsup_{R\to\infty}
      \int\alpha(s)
          \sum_{|j|>LRs}\frac{j^2}{R^2s^2}\|\Pi_j W_{Rs}f\|^2\,ds=0,\\
   &\lim_{R\to\infty}
      \int\alpha(s)
          \sum_{j\in\mathbb Z}\frac{j^2}{R^2s^2}\|\Pi_j W_{Rs}f\|^2\,ds
            =\|\Lambda J f\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
因此对[单线选择判据 (2)](../../20261211-conformal-locality/light/selection.md)，只需在 $\mathscr F$ 上证明第二行左侧的极限大于等于 $\int |f'(m)|^2 d\rho(m)$。由[质量支撑与连续性 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)，这两个待比较的二次型都在偶 Schwartz 空间连续。此处没有把第一行的一致可积性本身从 $\mathscr F$ 延伸至其闭包。

## 从真实位置矩计算角导数

写 $R=1/(\sqrt2\epsilon)$。定义等距归一的梯度像
$$
       P_R[\zeta](n,k)=R^{-1/2}\widehat{\nabla B_\epsilon^*\zeta}(n,k).
$$
其逆 Fourier 向量场的范数平方测度就是 $\nu_{\epsilon,\zeta}$。动量 $n,k$ 与平移的相位为 $e^{inx-iky}$。若 $\zeta(b,k,m)=h(b)h_0(k)f(m)$ 取磁波稿 (4) 的函数，$\|h_0\|_2=1$，则
$$
 P_R[\zeta](n,k)=
      R^{-1/2} W(n,k)
         \left[h\left(\frac{E+n}{2R}\right)h_0(k) f(m)\right],
      \qquad E=\sqrt{n^2+k^2+m^2}.
$$
方括号表示送入 $W(n,k)$ 的一枚质量函数。记 $\mathcal L=n\partial_k-k\partial_n$。由推进和平移关系，
$$
 \begin{split}
    (n/R)P_R[\zeta]&=P_R[(b-\epsilon^2a)\zeta],
           \qquad kP_R[\zeta]=P_R[k\zeta],\\
   R^{-1}\mathcal L P_R[\zeta]
       &=\partial_k P_R[b\zeta]
                 -\epsilon^2\partial_k P_R[a\zeta]
                 -R^{-1}\partial_n P_R[k\zeta] .
 \end{split}                                                       \tag{2}
$$
等式起初在分布意义。$a\zeta,b\zeta,k\zeta$ 都有两楔磁波表示，故由磁波稿 (2) 及推进弱极限，末行右边每项都有二次范数，后两项随 $R\to\infty$ 趋零，第一项的范数平方趋于
$$
 \begin{split}
     \int y^2\langle b\zeta,bG_{dy}\,b\zeta\rangle
          &= \mathcal B_h
                \left(\|h'_0\|_2^2\|f\|_{L^2(\rho)}^2
                                   +\|\Lambda Jf\|^2\right),\\
     \mathcal B_h&=\int_0^\infty b^2 |h(b)|^2\,db .
 \end{split}                                                       \tag{3}
$$
确实外测度为 $db\,dk/b$，$Y=i\partial_k$，$G$ 是 $Y$ 加内部概率 $\mu$ 的平移，内部一阶矩为零。可在标量乘积窗上用普通测度的二阶矩相加，内部二阶矩有限性用质量支撑稿。

## 去掉包络对质量的微弱依赖

定义
$$
          F_R(n,k)=R^{-1/2} h(n/R)h_0(k) W(n,k)f .
$$
角分解稿 (6) 的无权二次误差不足以在 (2) 中换成 $F_R$。此处有更强的
$$
            \big\|R^{-1}\mathcal L(F_R-P_R[\zeta])\big\|_2=o(1).
                                                                    \tag{4}
$$
在推进前把 $h(b)$ 换为 $h(b-\epsilon^2a)$ 恰得 $F_R$。写 $\delta=\epsilon^2$。差除以 $\delta$ 后，所得单磁波有一致 Schwartz 测试族。具体取 $\tilde f(q)$ 为 $f(\sqrt q)$ 在 $q\ge0$ 上的光滑延拓，在 $q<-1$ 处为零。取 $\chi_1(a)$ 在 $a\ge0$ 处为一，在 $a\le-1$ 处为零。用以下实频率空间的函数，
$$
      -\chi_1(a)\,a\,h_0(k)\,\tilde f(2ab-k^2)
                     \int_0^1 h'(b-\theta\delta a)\,d\theta .       \tag{5}
$$
它在前向质量壳上即为所需差商。对 $a\ge0$，非零时 $b>0$。$0<b\le1$ 时，任意阶 $h$ 的导数可压住 $b$ 的任意负幂，因 $0<b-\theta\delta a\le b$。$a$ 的额外幂由 $ab$ 与 $1/b$ 吸收。$b>1$ 时，若 $a\ge1$，则 $ab$ 同时控制 $a,b$，若 $a<1$ 则 $h$ 在大 $b$ 端迅降。$-1<a<0$ 时也由 $h$ 的两端上盖处理。横频有固定紧支。对任意固定导数以上界仍成立，故 (5) 及乘以 $a,b,k$ 后均为有界 Schwartz 族。以其 Fourier 逆变换应用[单侧粗界 (3)](packet.md)，(2) 的末行对该差商有 $O(1/\epsilon)$ 的二次范数上盖。再乘 $\delta$ 即证 (4)。

## 标架与标量包络的正交

记 $r=(n^2+k^2)^{1/2}$，$\vartheta=\arg(n+ik)$，$d_R=R^{-1/2} h(n/R)h_0(k)$。由旋转标架
$$
     \Pi_j F_R(n,k)=d_R(n,k)e^{ij\vartheta}\Pi_j W_r f .
$$
$\mathcal L$ 就是 $\partial_\vartheta$。在每个固定 $j$ 上求导无需任何径向正则性。由纵轴反射，$\|\Pi_{-j}W_r f\|=\|\Pi_jW_r f\|$，因此将 $j$ 和 $-j$ 成对相加时交叉项严格消失。由 (2)–(4) 左侧有能量上盖，故先取有限对再单调求和，得到
$$
 \begin{split}
  \|R^{-1}\mathcal L F_R\|_2^2
        &=\|R^{-1}\mathcal L d_R\|_2^2\|f\|_{L^2(\rho)}^2\\
        &\quad+\int |h(s)|^2|h_0(k)|^2
                \sum_j\frac{j^2}{R^2}
                      \|\Pi_j W_{\sqrt{R^2s^2+k^2}} f\|^2\,ds\,dk .
 \end{split}                                                       \tag{6}
$$
第一行标量因子趋于 $\mathcal B_h\|h'_0\|_2^2$，直接换 $n=Rs$ 计算，$h$ 的导数项另带 $k/R^2$。故第二行趋于 $\mathcal B_h\|\Lambda J f\|^2$。这一等式还未把 $W_{\sqrt{R^2s^2+k^2}}$ 换成 $W_{Rs}$。

## 从平移后的平均移回任意紧支平均

令
$$
     \lambda_{R,t}=\sum_j\|\Pi_j W_{Rt} f\|^2\,\delta_{j/(Rt)},
                \qquad \lambda_\infty=\langle Jf,\mu(\,\cdot\,)Jf\rangle .
$$
在 (6) 第二行对每个 $k$ 作 $t=\sqrt{s^2+(k/R)^2}$ 代换。所得积分是
$$
     \int_0^\infty \omega_R(t)\int z^2\,d\lambda_{R,t}(z)\,dt ,
$$
其中
$$
     \omega_R(t)=
        t^2\int_{|k|<Rt}|h_0(k)|^2
                |h(\sqrt{t^2-(k/R)^2})|^2\,
                    \frac{t}{\sqrt{t^2-(k/R)^2}}\,dk .
$$
这个非负权在正半轴紧区间上一致趋于 $\omega(t)=t^2|h(t)|^2>0$。其总质量趋于 $\mathcal B_h$，因为原变量中多出的权是 $s^2+(k/R)^2$。故还有一次范数收敛。每份 $\lambda_{R,t}$ 质量均为 $\|f\|^2$，对固定有界连续测试，按[单磁角分解 (1)](../boost/spin.md)及一次逼近，得
$$
    \int_0^\infty\omega_R(t)\lambda_{R,t}\,dt
                       \ \Longrightarrow\ \mathcal B_h \lambda_\infty .
$$
由 (6) 已有该平均测度二阶矩收敛到极限二阶矩，故二阶矩一致可积。具体先减去有界连续的 $\min(z^2,L^2)$，余项在 $|z|>2L$ 上至少为 $3z^2/4$。而 $\omega_R$ 在 $\operatorname{supp}\alpha$ 上有一致正下界，故 $\alpha$ 给出的平均也有同一尾部结论。再用角分解稿的原弱收敛即得 (1)。

## 径向平移和转角微分

同一证明还能得到几乎处处代表的径向弱导数。$f\in\mathscr F$，$I\Subset(0,\infty)$ 为紧区间，$\mathcal J=\sum_j j\Pi_j$。在充分大的 $r$ 上 $W_r f$ 属于局部一阶 Sobolev 空间，而且
$$
      \int_I\|(\partial_r W_r f)|_{r=Rs}\|^2\,ds\longrightarrow0.
                                                                    \tag{7}
$$
确实对 $F_R$，由磁波稿 (4) 的两楔表示、位置矩极限和 (5) 的误差，$\|\partial_n F_R\|\to0$，$\|\partial_k F_R\|$ 一致有界。限在 $\sqrt{n^2+k^2}\in RI$、$n>0$、$k$ 在 $h_0$ 非零的一枚小紧区间内。此处 $\partial_r=(n/r)\partial_n+(k/r)\partial_k$，$k/r=O_I(1/R)$，故径向导数范数也趋零。包络 $d_R$ 在这片有 $c_I R^{-1/2}$ 下盖，且 $|\partial_r d_R|\le C_I R^{-3/2}$。用极坐标先沿角度固定的射线取弱导数，除去包络和只依赖角的酉旋转。每个内点都有一个乘积小邻域可这样做，故 $W_r f$ 有局部一阶径向弱导数。积分回原来的区域时，$dn\,dk$ 与 $dr\,dk$ 一致可比，用 $dr/R=ds$ 即得 (7)。

对任意固定 $D>0$，还可在 $|d|\le D$ 一致地得到
$$
       \int_I\left\|
               \frac{\mathcal J}{Rs}
                    (W_{Rs+d} f-W_{Rs}f)\right\|^2\,ds
                           \longrightarrow0 .                       \tag{8}
$$
无角权的同式由 (7) 和一维积分 Cauchy 给出。先限 $|j|\le LR$ 乘上固定的角权上盖，再对两份余项分别用 (1) 第一行，在稍大的正紧段选一枚有正下盖的光滑概率窗即可。这里先取 $R\to\infty$，再取 $L\to\infty$，没有对角导数直接求径向导数。

**边界。** 未假设 $r\mapsto W_r$ 可微，不需任何固定 $r$ 上的角动量一致界。这里消除的是一项二阶矩截断的困难。质量导数下界仍未证明。
