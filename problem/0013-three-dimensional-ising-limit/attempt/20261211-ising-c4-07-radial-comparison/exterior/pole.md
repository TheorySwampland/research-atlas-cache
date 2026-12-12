# 无穷远预解像的物理时间与两次推进

Lacia，ising-07。采用[无穷远点 (1)–(4)](infinity.md)、本端[球面坐标 (1)](../ground/coordinate.md)、[各环跳核 (4)–(6)](../ground/frequency.md)、t16v [封顶稿 (2)、(4)](../../20261211-tangent-uniqueness/shell/stationary/cap.md)、[二次位置图 (1)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)及各自候选输入。固定任一实际切线，去常数空间取 $A=D^*D$，$B=Q+A$，$Q=L_{|y|^2}$，$J_i=L_{y_i}$ 为刚体推进。下文两次推进指两个方向各一次。

## 结论

设 $U=B^{-1}\Lambda_X$，即[无穷远磁点](infinity.md)的有界递增预解像。存在一致的
$$
 \boxed{\begin{aligned}
      U&\in\operatorname{Dom}A\cap\operatorname{Dom}J_1
                                    \cap\operatorname{Dom}J_2,\qquad
      \|AU\|_2+\sum_i\|J_iU\|_2\le C,\\
      (AU,\xi(f))&=\int\frac{f(y)}{1+|y|^2}\,d^2y,\qquad
      (J_iU,\xi(f))=\int\frac{y_i f(y)}{1+|y|^2}\,d^2y .
 \end{aligned}}                                                     \tag{1}
$$
$f$ 为任意光滑紧支面窗。特别原点附近的磁窗读数给 $\|AU\|_2$ 一致正下盖。这里 $U$ **没有**有限的 $B$ 型能量，不能预设对 $B^{-1}\Lambda_X$ 使用一般图估计。下面使三份图极限均为二次强收敛。

## 用磁环逼近

取非负光滑面概率窗 $\varphi$，支在 $1<|z|<2$，$\varphi_l(y)=l^{-2}\varphi(y/l)$。记
$$
       c_l=\int K(|y|)\varphi_l(y)\,d^2y\asymp g(l)^2,\qquad
       Z_l=\xi(\varphi_l)/c_l,\qquad
       W_{r,l}=(Q+r^2 A)^{-1}Z_l,\quad W_l=W_{1,l}.
$$
$W_l\to U$ 于上确界范数，由无穷远点 (1) 在磁环上作概率平均。对全部 $l>0$ 有
$$
       \|Z_l\|_2\le C/g(l),\qquad \|W_l\|_\infty\le C,\qquad
         0\le (A W_l,Z_l)\le \frac{C}{(1+l^2)K(l)}\le C .          \tag{2}
$$
前式用面上二点可积，次式在 $l\ge1$ 用[远点热流 (1)](far.md)，在 $l\le1$ 用[近点热流 (5)](point.md)。末式由[坐标作用 (1)](../ground/coordinate.md)，
$$
        (A W_l,\xi(f))=(Z_l,\xi(f/(1+|y|^2))) .                    \tag{3}
$$
以 $\varphi_l/c_l$ 作 $f$，用磁二点正性即得。该配对在 $l\to\infty$ 时趋零。用 $J_i$ 时右端另乘 $y_i$。

对 $L\ge1$，令 $M_L\ge1$ 为一和全部实际切线、$0<l\le L$ 上 $\|A W_l\|_2$ 的上确界的较大者。由一般二次位置图及 $\|Z_l\|_2$ 上盖，它在每个有限 $L$ 有限。以下缩写为 $M_*$，目标是去掉 $L$ 依赖。

## 在每一环恢复位置能量

置 $w(y)=\sqrt{1+|y|^2}$，$F=DW_l$，$G=w F$，$J_R=\{R\le1+|y|<2R\}$，$R\ge1$ 为二幂。下面的 $J_R$ 只表环带。对 $1\le r$，把 $r$ 作长度单位时，$Q+r^2 A$ 变成新单位中的 $rB$，$Z_l$ 变成新单位中 $Z_{l/r}/g(r)$，且 $l/r\le L$。故
$$
   \|W_{r,l}\|_2\le\frac C{r g(r)},\qquad
   \|A W_{r,l}\|_2\le\frac {M_*}{r^2 g(r)},\qquad
   \|D W_{r,l}\|_2^2\le \frac{C M_*}{r^3 g(r)^2}.
$$
最后一步用二次 Cauchy。$Q+r^2 A$ 作用在 $W_{r,l}-W_{2r,l}$ 上等于 $3r^2 A W_{2r,l}$，同该差互测得
$$
 \|\sqrt{r^2+|y|^2}\,D(W_{r,l}-W_{2r,l})\|_2
                     \le 3r \|D W_{2r,l}\|_2 .
$$
从 $r=1$ 到 $R$ 沿二幂求和，末项 $W_{R,l}$ 在 $J_R$ 上直接使用 $w\lesssim R$。因为 $1/(\sqrt r\,g(r))$ 往小半径按 $O((r/R)^{\alpha-1/2})$ 缩减，得到
$$
   \boxed{\qquad
       \int_{J_R}|G|^2d\mu\le C M_*/(R g(R)^2)
                              \le C M_* R^{2\beta-1} .
          \qquad}                                                   \tag{4}
$$
此处 $\mu=\pi(d\xi)M_\xi(dy)$。各环的平方和允许发散。

## 只付一次距离分母

对任意各阶矩一致有界的非负面记录量 $Y$ 和每个 $\epsilon>0$，有
$$
      E\!\left[Y\int_{J_R}|G|^2dM_\xi\right]
                     \le C_\epsilon M_*^{1+\epsilon}R^{2\beta-1+\epsilon}.
                                                                    \tag{5}
$$
常数可依赖给定的各阶矩上盖。核对 $M_*$ 的幂。由 (2) 直接取 $F_d=D e^{-dA}W_l$，$0<d<1/2$，有 $\|F-F_d\|_{2,\mu}\le\sqrt d M_*$。由[谱窗 (4)](../ground/window.md)，在 $J_R$ 上 $\|w F_d\|_\infty\le C(R/d)^{C_0}$，如[轻微加权 (4)](../ground/frequency.md)。故高于 $2 C(R/d)^{C_0}$ 的 $|G|$ 平方尾至多 $C R^2 d M_*^2$。按二幂阈求和并用 (4)，得某个 $\sigma>0$ 和固定 $C_1$ 使 $\int_{J_R}|G|^{2+\sigma}d\mu\le C R^{C_1} M_*^2$。任意固定 $m$ 可用 Hölder 给 $Y^m$ 所乘的平方上盖 $C_m R^{C_1} M_*^2$，由 $M_\xi$ 总质量的高矩。再与 (4) 插值，取 $m$ 充分大即证 (5)。

定义
$$
 \mathcal I(G)= E\iint k(y,z)
          \frac{|y-z|^2}{w(y)w(z)}|G(y)G(z)|\,M_\xi(dy)M_\xi(dz).
$$
对每个 $0<\epsilon<2-2\beta$，
$$
                 \mathcal I(G)\le C_\epsilon M_*^{1+\epsilon}.
                                                                    \tag{6}
$$
确实在半径可比的两环，$|y-z|\asymp \ell R$，$\ell\le C$，乘核的系数为 $O(\ell^2)$。按[跳核 (5)](../ground/frequency.md)，两侧行和均至多 $C\ell R^{-1}(1+|\log\ell|)^{\beta_*}Y_R$。在固定面上先用 Schur，再用 (5)，求和 $\ell$ 后本半径共至多 $C_\epsilon M_*^{1+\epsilon}R^{2\beta-2+\epsilon}$。在分离环 $R\ge8S$，系数至多 $C R/S$，按同稿 (6) 中**未乘位置系数**的核与质量上盖，
$$
     \sup_{J_R\times J_S} k \sqrt{M_\xi(J_R)M_\xi(J_S)}
               \le C(S/R)^p\sqrt{Y_R Y_S}/\sqrt{RS}.
$$
由 $p>1$，两次 Cauchy 及 (5)，费用至多
$C_\epsilon M_*^{1+\epsilon} (RS)^{\beta-1+\epsilon/2}$。两幂均严格为负，证 (6)。

## 标记型上的有界乘法

记 $\mathfrak h$ 为标记生成元的非负型。$W_l\in\operatorname{Dom}B$，故 $F,G$ 在标记型域。由 t16v [封顶 (2)、(4)](../../20261211-tangent-uniqueness/shell/stationary/cap.md) 中的对角恒等式，
$$
 \mathfrak h(G)
    =(A W_l,Z_l)+ E\iint k(y,z)
           \frac{(w(y)-w(z))^2}{w(y)w(z)}G(y)G(z)\,M_\xi(dy)M_\xi(dz)
     \le (A W_l,Z_l)+\mathcal I(G).                                 \tag{7}
$$
这里用 $|w(y)-w(z)|\le |y-z|$。为消去 $G$ 的未加型二次范数，取 $\phi=1/w$ 或 $y_i/w$。它满足
$$
          |\phi|\le1,\qquad
      |\phi(y)-\phi(z)|^2\le C |y-z|^2/(w(y)w(z)).
$$
确实 $(y,1)/w(y)$ 是单位向量，弦长平方等于 $(|y-z|^2-(w(y)-w(z))^2)/(w(y)w(z))$。由[标记乘法 (3)](../../20261211-tangent-uniqueness/harnack/rotation/axis.md)的展开和 Cauchy，对每个 $m=2^j$，
$$
     \mathfrak h(\phi^mG)
       \le \sqrt{\mathfrak h(G)}\sqrt{\mathfrak h(\phi^{2m}G)}
                                      +Cm^2\mathcal I(G).
$$
因此
$$
          \mathfrak h(\phi G)
                  \le C'(\mathfrak h(G)+\mathcal I(G)).             \tag{8}
$$
具体将上式首项用 Young 改为 $\mathfrak h(\phi^{2m}G)/8+2\mathfrak h(G)$ 后迭代。对每个固定 $l$，该乘法稿给 $\mathfrak h(\phi^mG)\lesssim\mathfrak h(G)+m\|G\|^2$。乘上 $8^{-j}$ 后趋零即可，未把 $\|G\|^2$ 纳入最后上盖。

按[标记投影 (1) 后的极分解](../../20261211-tangent-uniqueness/harnack/rotation/projection.md)，$\|A W_l\|^2=\mathfrak h(F)$，$\|J_i W_l\|^2\le\mathfrak h(y_iF)$，刚体作用的图识别同[坐标稿](../ground/coordinate.md)。故 (2)、(6)–(8) 给
$$
          \|A W_l\|^2+\sum_i\|J_i W_l\|^2
                                \le C_\epsilon(1+M_*^{1+\epsilon}).
$$
取所有实际切线及 $0<l\le L$ 的上确界。选固定 $\epsilon<1$，得 $M_L\le C$ 一致于 $L$，因而以上各环估计均无 $L$ 依赖。

## 强图极限

令 $l,m\to\infty$，在 (7)、(8) 取 $W_l-W_m$，$F,G$ 也相应取差。由二次收敛和物理图的一致上盖，$\|F\|_{2,\mu}\to0$。因而 $G$ 在每个固定环上二次趋零。由 (5) 的高阶插值证明，所用任一 $Y$ 乘 $|G|^2$ 后在该环上积分仍趋零。由 (6) 中共同可和的二幂上盖，$\mathcal I(G)\to0$。由 (3) 和非负窗，
$$
    0\le(AW_l,Z_m)
          \le \frac{C}{(1+m^2) g(l\wedge m)^2}\longrightarrow0 .
$$
当两半径相差大倍数时直接用两窗间的距离，否则用面上奇性可积性。故 (7) 右侧改为差以后趋零，(8) 遂给 $A W_l,J_i W_l$ 的二次 Cauchy 性。由闭性得到 (1) 首行。最后在 (3) 及其推进版本中送 $l\to\infty$，$E[Z_l\xi(y)]\to1$ 在紧集上一致，故得 (1) 末行。以上极限对切线一致。

特别，$y_i DU$ 本身未必二次可积。最后的 $J_iU$ 是真二次空间上**推进闭算子**的作用，不能在尚未验证收敛的测试上直接解读为两个无界梯度的配对。
