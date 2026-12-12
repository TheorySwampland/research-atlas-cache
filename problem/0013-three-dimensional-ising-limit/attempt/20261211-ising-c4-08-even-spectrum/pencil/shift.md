# 真长度截断与带号一阶自旋的消项

本端 Lacia。采用伸缩不变概率的内部空间和增广网，剪切质量系数有限。上游均按候选稿。取 [真长度联络](../ward/connection.md)、[三半阶约化](../ward/trace.md)、[换轴主项](../crest/phase.md)、[07 的乘子链式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)、[07 的转动估计 (2)–(6)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md)及其共同输入。这里不要求联络和角能量强对易。只对 $\lambda=\sqrt\kappa>0$ 写长度波。

## 结论

沿用[一槽配对](../rotation/radius.md)的物理方向。用 $m$ 表内部质量 $\mathsf M$ 的谱值，$S$ 是静止自旋，$J=\mathsf M S$，反射为 $\mathfrak r$。取 $\sigma=\sqrt{\pi/2}$，$G(g)=\mu(g)$ 为物理位置乘子，在真长度上它是 $\nu(g(\lambda y))$。设 $d=u_t(1)\ne0$，全体应力标签同除以 $\|d\|$，下文 $\|d\|=1$。用
$$
 \begin{gathered}
 Z=\sigma d/\lambda,\qquad Z_p=Z-v_p,\qquad
 v_p=J_t\frac{p^2}{m^2+p^2}-J_w\frac{mp}{m^2+p^2},\\
 N_p=G(1-e^{ipx})Z,\quad
 R_p(m)=\left(\frac{p-im}{p+im}\right)^S\mathfrak r,\quad
 E(m)=(1+m^2)R_1(m)N_1(m)-e .
 \end{gathered}
$$
设 $Cd=0$ 于角能量型域的反对偶。由三半阶约化，$d\mathcal H$ 在质量表示中为常单位向量 $e$。另设
$$
  \int |y|^3\,d\rho(y)<\infty,\qquad
  \sum_{j\in\mathbb Z}|j|\|\Pi_j e\|^2<\infty,\qquad
  \rho(dy)=(d,\nu(dy)d),\quad \Pi_j=\mathbf1_{\{S=j\}}.           \tag{1}
$$
[三阶矩 (1)](../crest/moment.md)在 $Cd=0,\ Cv_1\in L^2$ 的分支给出 (1)。本页本身可用 (1) 代替后一条联络正则性。

记 $e_R=\mathbf1_{\{|S|\le R\}}e$。对开质量半轴有
$$
 \boxed{\begin{aligned}
  \lim_{R\to\infty}\langle e_R,J\kappa Z_1(m)\rangle
      &=\frac{4i m^2(3-m^2)}{(1+m^2)^3},\\
  \lim_{R\to\infty}\langle S e_R,E(m)\rangle&=0
       \qquad\text{于 }\mathcal D'(0,\infty).
 \end{aligned}}                                                      \tag{2}
$$
两式均按分布。$J$ 逐质量取 $m S$，内积右线性。特别不需 $e\in\operatorname{Dom} S$。与[一槽配对 (2)](../rotation/radius.md)不同，本页把自旋作用在换轴后的波上。这里用的 $E$ 在 $dm/(1+m^2)$ 下平方可积，$e$ 是三半阶通道的质量重数向量。

证明的要点是先对 $Z_1$ 用真长度的有界函数。以短长度截断的真实 $t$ 波作测试，可以对 $J$ 移槽。取极限时将剖面截断与自旋截断选在同一尺度。

## 平台剖面

取 $R\ge1$，取非负光滑 $\chi\le1$ 在 $[0,1]$ 为一，在 $[4,\infty)$ 为零且非增。写
$$
   g_R(x)=R^2\int_0^{x^2/R^2}\chi(s)ds,\qquad X_R=G(g_R),
   \qquad B_R=G(x(g_R')^2-2g_Rg_R')+2G(g_R')X_R .
$$
于是 $\min(x^2,R^2)\le g_R(x)\le x^2$，$|g_R'|\le2|x|$，$|g_R'|^2\le4g_R$。记 $\mathcal V=\operatorname{Dom}\mathsf M$，图范数由 $(1+\mathsf M^2)^{1/2}$ 定义。则
$$
 \|J X_R Z_1\|_{\mathcal V^*}\le C\sqrt R,\qquad
 \|(X_R-\kappa)Z_1\|_{\mathcal V}\le C R^{-1/2}.                   \tag{3}
$$
第一式中 $g_R(x)=R^2(b-\psi(x/R))$，$\psi$ 光滑紧支，$\psi(0)=b$。按 Fourier 反演使用 $R^2\nu_{\rm phys}(q/R)Z_1$ 的 Schwartz 叠加，此处 $\nu_{\rm phys}(q)=G(1-e^{iqx})$。由 [07 转动 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md)，反对偶范数逐频率受 $C R^2(|q/R|^{3/2}+|q/R|^2)$ 控制。第二式用该稿 (2)–(3)，实剖面 $g_R-x^2$ 的导数模至多 $2|x|\mathbf1_{|x|>R}$。若 $dm_1=\langle Z_1,\mu(dx)Z_1\rangle$，则
$$
                         \int_{|x|>R} x^2\,dm_1\le C/R .
$$
可先比较 $g_R,g_L$，令 $L\to\infty$，普通范数用 $\kappa Z_1$ 作支配。

令 $H\in C^\infty([0,\infty))$，$H(0)=0$，$H'$ 紧支于开正轴。由 07 乘子链式及物理方向 $JZ_1$ 在已乘剖面处读为 $2i Z_1$，有
$$
 \begin{split}
   J H(X_R)Z_1={}&2i(H(X_R)-X_R H'(X_R))Z_1\\
       &+H'(X_R) J X_R Z_1-\tfrac12 H''(X_R) B_R Z_1
                               \qquad\text{于 }\mathcal V^* .      \tag{4}
 \end{split}
$$
说明向有界非紧剖面传递的细节。固定 $R$，把 $g_R$ 乘以 $\lambda_0(x/L)$，其中 $\lambda_0$ 光滑紧支，在 $[-1,1]$ 为一，$L>4R$。所弃部分是 $bR^2(1-\lambda_0(x/L))$。相应乘子作用在 $Z_1$ 后，其 $J$ 像由 (3) 首式所用 Fourier 估计在 $\mathcal V^*$ 中趋零，质量图误差由同一尾界趋零。对应乘子在 $\mathcal V$ 上一致有界并强收敛，这是因为差乘子普通范数强趋零，导数上界 $O_R(1/L)$，可在 $\operatorname{Dom}\mathsf M^2$ 上用质量型二重对易子，再由互补平方根的二次型估计作图逼近。固定阶的 $H$ 导函数作用于乘子也在 $\mathcal V$ 强收敛，可用该稿末节的光滑函数逼近。$B_R$ 的紧支近似乘子逐点收敛，模至多 $C_R\min(1,\lambda^2)$，由 $x=0$ 附近的二阶消失及大端 $|x|$ 乘剖面导数平方的一致界。因而 (4) 右边可逐项在弱配对中取极限。左边的 $H(X_R)Z_1$ 由原点消失和 $\kappa$ 上盖在普通范数强收敛，先配质量、自旋紧带的测试即识别 $J$ 像，解除谱截断得到 (4)。

## 短长度的测试

若 $H$ 在 $[0,\delta^2]$ 为零，则 (4) 右边支在 $\lambda\ge\delta$，因为 $X_R\le\kappa$。特别其与任何支在 $\lambda<\delta/2$ 的质量型域向量配对为零，反对偶项按 $H'(X_R)$ 乘到测试上理解。

取 [02 接触 (1)](../../20261211-ising-c4-02-entropy/contact.md)的 $J_t H_0(\epsilon m)$。当 $\epsilon$ 足够小时，它在 $\lambda\ge \delta/2$ 恰等于 $Z$。同时 $J J_t H_0(\epsilon m)=-2i J_w[m H_0(\epsilon m)]$ 支在 $\lambda\le C\epsilon$，因为 $mH_0(\epsilon m)$ 是同一紧支余弦窗导数的正弦变换，应用[截锥支撑 (7)](../parabola.md)。真实标签的零长度分量不影响此步。把前一枚向量配到 (4) 左边，移动 $J$ 后恰为零。由此有精确等式
$$
  \langle H'(X_R)Z,J X_R Z_1\rangle
   =2i\langle Z,(X_R H'(X_R)-H(X_R)) Z_1\rangle
       +\tfrac12\langle Z,H''(X_R) B_R Z_1\rangle .                 \tag{5}
$$
此处先取实 $H$。$H'(X_R)Z$ 在 $\mathcal V$ 中的解释可直接用上述真实波测试，或使用下一节的质量型计算。

## 二次截断的误差

以下证明
$$
 \|(H'(X_R)-H'(\kappa)) Z\|_{\mathcal V}=o(R^{-1/2}),\qquad
                  \langle Z,H''(X_R) B_R Z_1\rangle=o(1).          \tag{6}
$$
这两处均要使用 (1) 的第三绝对矩。为给末节换测试之用，设 $H'(t)=\sqrt t\,a(\sqrt t)/\sigma$，$a$ 实光滑，支在 $[L,2L]$，$L>0$。令 $K$ 为 $a$ 至二阶 Euler 导数的上确界之和。于是
$$
       |H^{(j)}|\le C K L^{3-2j}\qquad(0\le j\le3).
$$
在 (6) 第一项乘 $\sqrt R$ 后有一致上盖 $CK(1+L)$，第二项同样有 $CK(1+L)$ 上盖。常数不依赖 $L,R,a$。

以 $\mathbb E_\omega$ 表示无量纲各谱点的条件位置概率，$d\sigma_d(\omega)$ 是单位向量 $d$ 的谱分布，$\mathbb E$ 表先条件再对 $\sigma_d$ 平均。下文 $x=\lambda y$。令
$$
 \Delta=\lambda^2-X_R,\qquad Q_R=G(x^2\mathbf1_{\{R<|x|<2R\}}).
$$
有 $0\le\Delta,Q_R\le \mathbb E_\omega[x^2\mathbf1_{|x|>R}]$。若 $L\le\lambda\le4L$，则
$$
         \mathbb E[\Delta+Q_R]\le
             \frac{2\lambda^3}{R}
                 \int_{|y|>R/(4L)} |y|^3d\rho .
                                                                    \tag{7}
$$
若 $\lambda\ge4L$ 而 $X_R\le4L^2$，由 $\min(x^2,R^2)\le g_R$ 得
$$
 \mathbb P_\omega(|x|>R)\le4L^2/R^2,\qquad
           \mathbb E_\omega[y^2\mathbf1_{|x|>R}]\ge 3/4 .
$$
Hölder 给 $\mathbb E_\omega|y|^3\ge c R/L$。因此
$$
 \sigma_d\{X_R\le4L^2\}
       \le \frac{C L}R
          \int_{\{\mathbb E_\omega|y|^3\ge cR/L\}}
                                     \mathbb E_\omega|y|^3\,d\sigma_d .
                                                                    \tag{8}
$$
(7)–(8) 末端积分均有界，对固定 $L$ 还趋零。在 (8) 的事件上 $Q_R\le4 X_R\le16 L^2$。所以
$$
  \|\mathbf1_{\{L^2\le X_R\le4L^2\}} Q_R^{1/2}Z\|^2
        =o(L^2/R)
                                                                    \tag{9}
$$
按固定 $L$ 读，亦有一致 $O(L^2/R)$，用的权为 $\sigma^2 d\lambda/\lambda^2$。

对 (6) 第一项，普通范数就是乘子差在上述权下的平方积分。质量范数平方为同一权下
$$
 \operatorname{Var}_\omega
       \left(H''(X_R)g_R'(x)-2x H''(\lambda^2)\right)
$$
的积分。这里用[一槽稿的质量型链式](../rotation/radius.md#真长度极限)及其极化。具体地，先用紧剖面有界乘子和 $H'$ 的光滑逼近。$H'(0)=0$，剖面在原点二次消失，故 [02 调和波能量](../../20261211-ising-c4-02-entropy/harmonic.md)的短长度源在该型中消失，导数方差由速度饱和给等号。取平台极限时，对固定 $R$ 的紧支近似可用非负平方截断，导数平方受 $C g_R$ 控制，$\lambda\ge L$ 的大端以 $C_R$ 为上盖。再将另一平台半径趋于无穷，因 $|g_R'|^2\le4 g_R$、$H''$ 有紧支，可用 $C_L\mathbf1_{\lambda\ge L}$ 支配，对两份平台之差得到质量图收敛和所写的方差。

在 $[L,4L]$ 上，由 $\Delta^2\le\lambda^2\Delta$，普通平方差受 $CK^2\Delta$ 控制。方差由二阶矩上盖控制，使用 $H'''$ 界及 $|g_R'-2x|\le2|x|\mathbf1_{|x|>R}$，上界为
$$
     C K^2 L^{-2}\mathbb E_\omega[x^2\mathbf1_{|x|>R}].
$$
在 $\lambda\ge4L$ 上，仅有 (8) 的事件有贡献，两份被积式分别至多 $CK^2 L^2$ 与 $CK^2$。较小的 $\lambda<L$ 无贡献。按 (7)–(8) 积分得 (6) 首式及所述一致上盖。

对 (6) 第二项，$x(g_R')^2-2g_Rg_R'$ 支在 $R\le|x|\le2R$ 且模至多 $CRx^2$。故其配对按 (9) 和 (3) 后的真实位置尾，至多
$$
      C R (K/L)\|\mathbf1_{\{L^2\le X_R\le4L^2\}}Q_R^{1/2}Z\|
                      \|Q_R^{1/2}Z_1\|=o(1).
$$
剩下 $G(g_R') X_R$ 项在 $\lambda\ge L$ 上逐点趋零，因质心为零。乘 $H''(X_R)$ 后模至多 $C K L^2$，由 $|G(g_R')|^2\le4 X_R$。用 $\|\mathbf1_{\lambda\ge L}Z\|+\|\mathbf1_{\lambda\ge L}Z_1\|\le C L^{-1/2}$ 得支配收敛和所述一致上盖。证毕。

## 同尺度的自旋截断

据 (3)、(5)、(6)，对实紧支光滑 $a$，
$$
 \begin{split}
 \lim_{R\to\infty}\langle a d,J X_R Z_1\rangle
       &=2i\langle Z,(\kappa H'(\kappa)-H(\kappa))Z_1\rangle\\
       &=2i\sigma\int_0^\infty a(\lambda)(\lambda^2-\lambda)e^{-\lambda}d\lambda .
 \end{split}                                                       \tag{10}
$$
这里 $\kappa=\lambda^2$，$H(\lambda^2)=2\sigma^{-1}\int_0^\lambda r^2 a(r)dr$。第一项由普通支配收敛，第二行用三半阶约化后的
$(d,Z_1(\lambda))=\sigma(\lambda^{-1}+1)e^{-\lambda}$，以及
$\int_r^\infty (\lambda^{-1}+1)e^{-\lambda}d\lambda/\lambda=e^{-r}/r$。

由 (1) 的自旋条件，
$$
           \|S e_R\|=o(\sqrt R),\qquad \|e-e_R\|=o(R^{-1/2}) .
$$
第一式在平方后对每个 $j$ 用 $j^2\mathbf1_{|j|\le R}/R\le |j|$，第二式直接取尾。把 (10) 左边换为
$\langle e_R\mathcal H a,J\kappa Z_1\rangle$，误差至多
$$
    C\|a d\|_{\mathcal V}
       \big(\sqrt R\,\|e-e_R\|+R^{-1/2}\|S e_R\|\big)=o(1).          \tag{11}
$$
第一项把 $J$ 留在 $X_R Z_1$ 上，第二项把 $J$ 移到有限自旋的波，使用 (3)。这避免直接将 $J$ 作用于 $\kappa Z_1$ 后声称其在质量反对偶中。

还须允许 $a=\mathcal H\psi$，$\psi$ 是任意实正质量紧支光滑测试。在上述 $[L,2L]$ 的估计下，(5) 右侧第一项至多 $C K L^2$，(6) 的误差经 (3) 后至多 $C K(1+L)$，(11) 用 $\|a d\|_{\mathcal V}\le C K(L^{1/2}+L^{-1/2})$。故换过自旋截断的配对对 $R$ 一致受 $C K(1+L^2+L^{-1/2})$ 控制。用二幂光滑分割将 $\mathcal H\psi$ 分在固定倍率环上，环可稍宽，常数随之更改。其 $K$ 在零端为 $O(L^2)$，无穷端任意幂下降，故可先逐片用 (10)–(11) 再求和。对每个固定 $R$，求和回到原配对由三半阶质量图收敛可知。复数测试按反线性恢复。

最后用三半阶核直接积分，
$$
     \mathcal H\big[2i\sigma(\lambda^2-\lambda)e^{-\lambda}\big](m)
                =\frac{4i m^2(3-m^2)}{(1+m^2)^3} .
$$
例如将核拆成正弦除以 $m\lambda$ 与负余弦，去掉 $2i$ 后分别为 $2/(1+m^2)^2-1/(1+m^2)$ 与 $-2(1-3m^2)/(1+m^2)^3+(1-m^2)/(1+m^2)^2$。得 (2) 首式。由[换轴主项 (2) 的证明](../crest/phase.md#向量式)，
$$
     E=(1+\mathsf M^2)\kappa Z_1/2+v_1-2v'_1-e.
$$
对 $R\ge2$，$\langle e_R,J(v_1-2v'_1)\rangle=2i m^2(m^2-3)/(1+m^2)^2$，由 $J J_w=2i m J_t$、$\langle e,J_t\rangle=1$、$\langle e,J_w\rangle=0$ 直接微分。对 $e$ 本身的带号项按 $\mathfrak r e=e$ 为零。两项恰好抵消，再除以 $m$ 便是 (2) 次式。

**范围。** 此处只消去一枚带号投影，未主张整个 $C v_1$ 消失，未证明 $Cd=0$，也未覆盖剪切谱累计质量无穷的伸缩不变测度。
