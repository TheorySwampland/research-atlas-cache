# 弹性散射的光滑角核及其阈值分母

采用[完备性 (1)](complete.md)与[向量边缘 (1)–(6)](vector-edge.md)。实际场按该稿的热磁参数取值。使用两枚有序动量 $K-q,q$ 的约定，同[面窗 (3)](pair-space.md)。记
$$
    h(q)=h_K(q)=\omega(K-q)+\omega(q),
       \quad d(q)=e^{-Th(q)},\qquad
    v_2(K,q)=v(K-q)\otimes v(q).
$$
此页的 $d(q)$ 与[有限矩阵分母](opening.md)不同。小动量双粒子波包先用面窗归一，即每枚单粒子带 $\widehat l(p)\sqrt{Z/(2\omega(p))}$。有序测度为 $d\bar K\,d\bar q$，在对称波包上内积权为
$$
             2w(K,q)=
       2|\widehat l(K-q)\widehat l(q)|^2
                  \frac{Z^2}{4\omega(K-q)\omega(q)}.
$$
相位按平移约定固定，可取 $l$ 径向实非负窗。面窗物理归一与通常自由 Hilbert 空间在这些小片上连续可逆。将两槽均对称化，$\mathrm{Sym}$ 表对调后取平均。

## 一次传递的差有解析相对动量核

记 $J=\mathfrak J$ 为[双带映射 (4)](pair-space.md)，$P=e^{-TH}$。在紧支小动量波包上，
$$
          (P J-Jd)g
           =\int^\oplus\Phi_K
              \int B(K,q)v_2(K,q)g(K,q)\,d\bar q\, d\bar K .
 \tag{1}
$$
这是[独立传播与实际传播的差](couple.md)及[卷积 (2)–(3)](double.md)用于两个主带。先对光滑波包，Fourier 系数有各固定次幂可和的尾，可直接对每个相对位移用 (1) 的原式，$\mathcal T(p)v(p)=e^{-T\omega(p)}v(p)$。再由有界性传给二次均方输入。

取与[向量边缘稿](vector-edge.md)相同的 $I,B$，进一步缩小使所有用到的壳点均在截断 $\theta_K=1$ 的内区。固定入射与出射的两个能量均在 $I$，总动量在 $B$。为简记，置
$$
 \begin{split}
    \mathcal Y(K;q',q)=\mathrm{Sym}_{q',q}\big[
          e^{Th(q')}(l^*(K-q')\otimes l^*(q'))\,
              C(K,q')\, M_+(h(q'),K)^{-1}
                          B(K,q)v_2(K,q)\big] .
 \end{split}                                                       \tag{2}
$$
这里 $M_+(E,K)^{-1}$ 表 $M(e^{TE},K)^{-1}$ 的上边缘。分别对 $q'\leftrightarrow K-q'$ 和 $q\leftrightarrow K-q$ 平均。由[边缘 (6)](vector-edge.md)和[匹配 (1)](match.md)，对对称波包有
$$
          \langle W_+ f,(P J-Jd)g\rangle
             =\int d\bar K\,d\bar q'\,d\bar q\
                    2w(K,q')\,\overline{f(K,q')}\,
                               \mathcal Y(K;q',q) g(K,q).
 \tag{3}
$$
确实先把输出用在 $f$ 能量支撑上为一的光滑滤波 $\chi(H)$ 截住。将 (1) 的 $\mathcal A$ 值输入用于[边缘 (6)](vector-edge.md)得到该实际向量的出射波包。该稿先对固定 $K$ 测试乘固定支撑直和向量证明，此处可用简单张量逼近，因在紧小片上所有映射一致有界，或逐纤维使用同一估计。再用同侧内积即得 (3)。在此范围 $W_\pm$ 是从面窗加权的对称波包空间到实际空间的等距映射。

## 由入出时间差消除恒等项

记
$$
     I(t)=\langle W_+ e^{-it h} f,\ J e^{-it h}g\rangle .
$$
由[波包匹配](match.md)及交织，$I(-\infty)-I(+\infty)=
\langle W_+ f,W_-g\rangle-\langle W_+ f,W_+g\rangle$。取 $\mathcal L$ 为 $(f,g)\mapsto\langle W_+f,Jg\rangle$ 的分布核，限制在紧支小片。可以先各自对称化。两空间平移交织使两份 $K$ 相同，具体也可直接对 $K$ 纤维使用有界算子。由 (3)，
$$
          (d(q')-d(q))\mathcal L=2w(K,q')\,\mathcal Y .
$$
分布按所列三个动量测度归一。故
$(h(q')-h(q))\mathcal L$
为光滑核，将右边乘以光滑商 $(h(q')-h(q))/(d(q')-d(q))$ 即可，商在相等时为 $-1/(T d(q'))$。无需在对角处对分布作除法。

积分 $-I'(t)$，由 $q,q'$ 各自可光滑换成能量与角度，导数是上述光滑核乘 $-i$ 的能量差 Fourier 变换，固定光滑紧支波包下快速下降。得到
$$
   \boxed{\begin{aligned}
      \langle W_+ f,(W_--W_+)g\rangle
        =\int & d\bar K\,d\bar q'\, d\bar q\
             2w(K,q')\overline{f(K,q')}\,
             \frac{2\pi i}{T d(q')}\,
               \delta(h(q')-h(q))\mathcal Y(K;q',q)g(K,q).
   \end{aligned}}
 \tag{4}
$$
因此恒等项以外没有另留在严格前向或交换方向的奇异分布。单在互离动量片上使用截肢公式不能直接断言这一点。

## 静心系中的角核

改用 $q=K/2+r_K(E,e)e$，$e\in S^1$，Jacobian 为[能量波包稿](packet.md)的 $J_K(E,e)$。在 $K=0$，
$$
          r^2=E^2/4-m^2,\qquad
                         J_0(E,e)=\frac{E}{16\pi^2}.
$$
故 $S=W_+^*W_-$ 在 $K=0$、能量 $E$ 的圆上，以 $de/(2\pi)$ 为角测度，满足
$$
   \boxed{\qquad
      (S(E)-1)(e',e)
          =\frac{i E e^{TE}}{4T}
                        \,\mathcal Y(0;r e',r e) .
              \qquad}
 \tag{5}
$$
这里 $S(E)-1$ 用的是积分核，$1$ 是对称角波包上的恒等。取径向 $l$ 则 $w$ 在固定圆上为常数，故换成单粒子的纯动量归一不改该角算子。实际酉性先对几乎处处的 $(K,E)$ 成立，因为[完备 (1)](complete.md)及 Poincaré 交织给出两侧相同的整段像。所取小片可限到两枚动量整圈都在小球内，能量与连续总动量守恒不再通到其它动量片。Jacobian 及 $w$ 正且连续，(4) 是连续核，故酉性传到 $K=0$ 的每个这些 $E$。同理由空间正交群协变性可在该圆上按角差读数。反射由原场欧氏对称及重构时间不变的反射给出。两个角分别对反号不变。

式 (5) 是正实能量上方的一个解析芽。用 $u=2m-E$，上边缘 $\ell=\log|u|-i\pi$。代入[有限分母 (2)–(4)](opening.md)，得
$$
               S(E)-1=
        \frac{\sum_{j=0}^{J} \ell^j F_j(u,u\ell;e',e)}
                  {d_0(u,0,u\ell)+\ell\,d_1(u,0,u\ell)} .
 \tag{6}
$$
分子系数在两个小变量全纯，角度在固定复带中有界全纯。确实 (2) 各端在两个相对动量的小球上全纯，先各自对称化，再取 $r^2=E^2/4-m^2$，奇幂消失。由[该稿 (4)](opening.md)，分母在穿孔小域、沿上侧连至阈下均非零。只作局部的对数面延拓，不需要在阈值点取解析值。
