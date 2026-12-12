# 历史积分有界时的全重数调和性

Lacia，t16v。用[一次时间积分 (1)–(7)](dini.md)、[端点共旋角宽 (4)–(7)](endpoint.md)、10 [共同二次尾][moving]、05 [双楔二次尾 (1)][tail]及其候选输入。以下只要求同一物理识别下的局部入口，尤其保留[一次时间稿](dini.md#假设)两份局部输入。磁零点标定另见本端热源稿。本页不以局部弱极限的存在替代其识别。

## 结论

沿用一次时间稿的 $X_j\to X,\ Y=(X_j)_{[r]},\ R=r^2\to\infty$，
$W_j(q)=J_Y(R)m_Y(Rq)$，$\epsilon,s,G,Z_s,H_h$。若
$$
 \boxed{\qquad \sup_j\int_{3/R}^1\sqrt{W_j(q)}\,\frac{dq}{\sqrt q}
                              <\infty,\qquad}                       \tag{1}
$$
则每个所述局部初值 $C$ 在全内部空间上满足
$$
        (1+\Lambda)^{-1} C\in\mathcal K,\qquad
                  \cos(tM)C=C\qquad(t\in\mathbb R).                \tag{2}
$$
这里 $\Lambda$ 为光面真长度，$M$ 为质量。(1) 允许在趋零的历史段上留下非零的一次积分。由本端[时间与动量互换 (4)][history]，也可用虚移热源普通范数的有界时间积分。

## 动量环上的一次节省

在 $X_j$ 单位用 $D$ 表真面梯度，$p=p_Y/r$ 为水平动量模。下文 $z$ 是标记平移的真面位置，$\mathcal G(F)=\nabla_{\mathbf p}\widehat{D F}$。故在此单位中
$$
       Q_Y(F,Z)=r^{-1}\langle z D F,z D Z\rangle .
$$
设 $h\ge r^\kappa$，$v=h/r\le1$，$\ell\gtrsim1/h$ 为固定一档，$F=\phi_{h,\ell}$ 如端点稿 (4)，支在 $p\asymp h\ell$。以光滑稍宽的径向环窗 $\chi$ 截 $Z_s$ 得 $Z=\chi Z_s$，在 $F$ 支撑及其邻域取一。记 $L=rh\ell$，$\gamma>0$ 固定充分小。由端点稿 (6) 之前的高通界，换为环窗可用两份高通相减，
$$
 \begin{aligned}
   \frac{\|e^{\gamma p_Y\varphi^2}\mathcal G(Z)\|}{\sqrt r\,G}
                       &\le C(v\ell)^{-1/4}\sqrt{W_j(c v\ell)},\\
   \|D Z\|             &\le C\sqrt{v\ell}\,\|\mathcal G(Z)\| .
 \end{aligned}                                                       \tag{3}
$$
角 $\varphi\in[-\pi,\pi]$ 从第一轴起量。第二行只用真实虚移和旋转，允许带额外内部重数。确实在把标记平移回零点的 Fourier 标架中，
$$
       \widehat{D Z}(p,\varphi)
            =e^{(1-s)rp\cos\varphi}\,\mathscr U_\varphi V(p)
$$
其中 $\mathscr U$ 是标记内的转动酉群。故 $\partial_\varphi$ 微分的平方至少是模长微分的平方。由 Gaussian 比较，
$$
 \frac{\int_{-\pi}^{\pi}\sin^2\varphi\,e^{2u\cos\varphi}d\varphi}
      {\int_{-\pi}^{\pi}e^{2u\cos\varphi}d\varphi}
                         \ge c'/u\qquad(u\ge1).
$$
分子只保留 $u^{-1/2}\le\varphi\le2u^{-1/2}$ 即可。因此角梯度 $p^{-1}\partial_\varphi$ 的平方至少支付 $c' r/p$ 倍的零阶平方，先作角积分再按半径积分得到 (3)。不用对 $\mathscr U$ 的生成元取第二次导数。这里 $p_Y$ 在正高频环内，去低频操作不影响径向性。

## 在真面分成两段

只需对每个固定 $\ell$ 及固定共同测试 $\phi$ 证明，位置项在 $v\downarrow0,\ h\to\infty$ 时满足
$$
 \boxed{\qquad
   G^{-1}|Q_Y(F,Z_s)|\le
      o_{\ell,\phi}(1)\,\sqrt v\,\sqrt{W_j(c v\ell)} .
      \qquad}                                                      \tag{4}
$$
确实[一次时间稿 (4)](dini.md)已有不带小量的可和系数。按半径 $K\ge1$ 先将左端内积在真面分段。在 $|z|\le K$ 用
$$
      \frac{K}{rG}\|zD F\|\|D Z\|
          \le C_{\ell,\phi} K v^{3/4}\sqrt{W_j(c v\ell)} .
$$
此处 $\|zD F\|\le C_{\ell,\phi}\sqrt h$。这一步不付角宽费用。特别不在标记位置截断后继续假设 $F$ 仍有原来的动量支撑，截 $Z$ 已先完成。

在 $|z|>K$，令 $T_K=\mathbf1_{|z|>K} zD F$。固定 $\ell$ 时，
$$
 \begin{aligned}
   \|T_K\| &\le\sqrt h\,e_{\ell,\phi}(K,h),
       &\lim_{K\to\infty}\limsup_{j,\ h\to\infty}e_{\ell,\phi}(K,h)&=0,\\
   \|\mathcal R_{\rm m}T_K\|&\le C_{\ell,\phi} h^{3/2}.
 \end{aligned}                                                       \tag{5}
$$
$\mathcal R_{\rm m}$ 是同时旋转标记和向量指标的导数。首项在未切环的 $H_h\phi$ 上是 [10 共同二次尾][moving]，适用于固定紧局域共同词及所需群导数的 Gaussian 推进平均。切环后，标记 Fourier 乘子为 $p/h$ 的固定光滑紧支函数，物理位置核的一次范数一致，绝对一阶矩为 $O_\ell(h^{-1})$。把位置移过核，所生项范数至多 $C_\ell h^{-1}\|D H_h\phi\|=O_{\ell,\phi}(h^{-1/2})$。原项按卷积位移是否超过 $K/2$ 分割，位移大端的核一次范数为 $O_{\ell,n}((hK)^{-n})$，得首行。第二行因截断径向而与旋转交换，按端点稿 (4) 即得。若先在固定切线上使用 (4)，只要求 [05 普通二次尾][tail]。

对 $\widehat{T_K}$ 旋回后在角上用端点稿 (5) 的 Sobolev 估计，限制到 $Z$ 的稍宽环。角 Gaussian 平方积分至多 $C_\ell(rh)^{-1/2}$，故
$$
       \|\mathbf1_{\operatorname{supp}\chi}
                  e^{-\gamma p_Y\varphi^2}\widehat{T_K}\|
          \le C_{\ell,\phi}\sqrt h\,v^{1/4} e_{\ell,\phi}(K,h)^{1/2}.
$$
与 (3) 首项相乘，再除以 $rG$，得到所需右侧，系数至多
$C_{\ell,\phi} e_{\ell,\phi}(K,h)^{1/2}$。连同内段，先固定 $K$ 取上极限再送 $K\to\infty$，得 (4)。此处用的是大推进下**整个**二次尾，未要求第二槽也有一致消失的尾。

## 接回初值

沿用一次时间稿的 $I_r(h)=G^{-1}\langle H_h\phi,Z_s\rangle$。在 $r^\kappa\le h\le\rho/\epsilon$，$v\le C\rho$，对非中心片用 (4)。每个固定 $\ell$ 在 $q=c v\ell\le1$ 部分对 $dh/h$ 的总费用至多
$$
        o_{\ell,\phi}(1)\,(c\ell)^{-1/2}
            \int_{3/R}^1\sqrt{W_j(q)}\,\frac{dq}{\sqrt q},
$$
其中小量按先 $j\to\infty$ 后 $\rho\downarrow0$。能量项本有 $v^{3/4}$，故同样成立。将极限通过档和时用[一次时间稿 (4) 后](dini.md#中间推进的逐档积分)的可和上盖。$q>1$、中心片、源项和到 $r^\kappa$ 为止的部分均不依赖历史的一致消失。于是
$$
                  \lim_{\rho\downarrow0}\limsup_j
                             |I_r(\rho/\epsilon)|=0 .              \tag{6}
$$
(1) 已足以用 Fatou 得到 (2) 首项并保证固定 $\rho$ 时删去两端光动量窗。故保持[一次时间稿 (5)–(7)](dini.md)的取迹、零旋转平均及图稠密论证，得 (2)。

**适用范围。** 所列局部输入及各自上游均为候选。这里只核对 (3) 的归一、(5) 的位置截断与动量截断顺序及积分过档。无弱入口识别时，(4)–(6) 本身不标定磁零点。

[moving]: ../../../20261211-ising-c4-10-replica-coupling/orbit/moving.md#另一槽的二次尾
[tail]: ../../../20261211-ising-c4-05/energy/tail.md
[history]: ../../shell/stationary/source-history.md#径向密度的同一条件
