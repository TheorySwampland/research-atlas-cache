# 实位置测试读出零参数调和波

Lacia，ising-c4-06。使用 [02 单枚切线完整式 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[单纤维长度上盖](../../20261211-ising-c4-02-entropy/balance/zero.md)、[单纤维调和能量](../../20261211-ising-c4-02-entropy/balance/energy.md)及[内部型 (3)](../../20261211-ising-c4-02-entropy/harmonic.md)。这些仍是候选输入。本页的自旋图估计只用二阶速度上界，不使用逆向零旋转的物理双对易子。[几何插入](localization.md)另接后者。比较 [07 边界 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/commutator/boundary.md)，这里直接允许实位置紧支测试，其 Fourier 系数不必避开零动量，并在更强的图中取极限。

## 结论

固定任一实际切线。令 $D=(1+M^2)^{1/2},\ J_*=jM$，换轴乘子方向如[换轴微分稿](rotation.md)，$J=\pm J_*$ 是物理转动。定义
$$
            \|u\|_{\mathcal V}^2
                =\|D u\|^2+\|J D^{-1}u\|^2 .
$$
这是联合谱的闭图，控制 $|J|^{1/2}$ 型域。对实或复 Schwartz 函数 $f$，$Y\in\mathbb R$，记
$$
     f_Y(x)=f(Y+x)-f(Y),\qquad F_r(Y)=G(f_Y)Z_r .
$$
则对所有实 $r$，包括 $r=0$，$F_r(Y)$ 存在于 $\mathcal V$，在 $(r,Y)$ 上强连续，并且
$$
 \boxed{\quad
    \sup_{r,Y,X}\frac{\|F_r(Y)\|_{\mathcal V}}{1+|Y|}\le C_f,\qquad
     \|F_r(Y)\|+\||J|^{1/2}F_r(Y)\|
                   \le C_f |r|^{-3/4}\quad (|r|\ge1).
 \quad}                                                            \tag{1}
$$
此处 $X$ 是实际切线，$C_f$ 只需固定有限个 Schwartz 半范数。另有 $r\mapsto F_r(Y)$ 在每个非零实参数附近按 $D$ 图范数全纯延拓，上盖对 $Y,X$ 一致。与 $\mu$ 对易的算子 $\min(1,\Lambda)$ 作用于 $Z_r$ 也有相同的局部全纯性，且其在全部实轴上强连续及一致有界。以下不声称 $N_p=\nu(p)Z$ 在固定非零 $p$ 属于 $|J|^{1/2}$ 的域。

## 两个输入

记 $f(y)=\int\varphi(p)e^{ipy}dp$，$\phi(p)=\varphi(p)e^{ipY}$。则
$$
       F_r(Y)=-\int\phi(p) W_{p,r}\,dp,\qquad W_{p,r}=\nu(p)Z_r .
$$
在正长度段先作普通范数积分。对所有 $r$，
$$
       \|W_{p,r}\|\le C |p|^{1/2},\qquad
             \|M W_{p,r}\|\le C |p|^{3/2}.                         \tag{2}
$$
前者见 [02 长度上盖 (2)](../../20261211-ising-c4-02-entropy/balance/zero.md)。后者由调和式分开 $1-\cos(px)$ 与 $\sin(px)$ 的导数方差，其和由 $C p^2\min(1,p^2\Lambda^2)$ 控制，再用 $\|\mathbf1_{\Lambda>l}Z_r\|^2\le C/l$ 逐段求和。$W_{p,r}$ 在 $r=0$ 的质量图连续性也可直接从调和式得出。对 $r\to0$，普通范数的差由 $\|v_r\|\le C\sqrt{|r|}$ 控制。对每枚实剖面，质量范数平方的右端由固定 $\Gamma_f\le C\min(1,\Lambda^2)$ 得到连续性，因为在其平方根后 $Z_r-Z=-v_r$，且 $r^2$ 乘普通范数平方趋零。闭性与弱极限唯一再用范数收敛即得强图收敛。对非零 $r$ 同理。因而 (2) 足以在 $D$ 图中作上式积分和取极限。

对 $p\ne0,\ r\ne0$，再令
$$
   X_{p,r}=p^2\,\nu(r)Z_p/r^2,\qquad
                 X_{p,0}=(p^2/2)\kappa Z_p .
$$
则
$$
 \begin{aligned}
      \|X_{p,r}\|+\||p|\partial_p X_{p,r}\|
                                      &\le C|p|^{1/2},\\
      \|M X_{p,r}\|+\||p|M\partial_p X_{p,r}\|
                                      &\le C|p|^{3/2}.              \tag{3}
 \end{aligned}
$$
普通范数由 $|\nu(r)/r^2|\le\kappa/2$ 和 $\|\kappa\partial_p^l Z_p\|\le C |p|^{-3/2-l}$，$l=0,1$。图估计用[能量差](audit.md#能量差)及[二阶参数图上盖](moment.md#两阶参数图上盖)的相同近似，令 $g$ 为 $\nu(r)/r^2$ 的实部或虚部剖面，$\|g''\|_\infty\le1$。具体
$$
 \begin{aligned}
  \|(M^2+p^2)^{1/2}G(g)Z_p\|^2&\le\|\Lambda Z_p\|^2,\\
  \|(M^2+p^2)^{1/2}G(g)\partial_p Z_p\|^2
       &\le \|\Lambda\partial_p Z_p\|^2+
               2|p|\|G(g)\partial_pZ_p\|\|G(g)Z_p\| .
 \end{aligned}
$$
右侧分别为 $O(|p|^{-1})$ 和 $O(|p|^{-3})$。这也给 $p$ 的正、负紧段上的强图微分。

在 $r\to0$ 处，$G(g)Z_p$ 及 $G(g)\partial_p Z_p$ 均在质量图中强收敛。确实对 $r,s$ 之差的剖面 $\tilde g$，导数扣原点值后逐 $x$ 趋零，模至多 $2|x|$，故 $\Gamma_{\tilde g}$ 在上述二式的首项分别由 $4\Lambda^2$ 支配且二次配对趋零。普通乘子之差模至多 $\kappa$ 且逐共同谱点趋零，普通范数和交叉项也趋零。得到图 Cauchy 及 (3) 的零参数版本。在任意其他 $r$ 处按同样的差使用支配收敛即可。对 $r=0$，可把 $\partial_p X_{p,0}$ 定义为上述图极限；对后面的分部积分只需固定 $p\ne0$ 的极限。其作为强导数的识别亦可在每个正负参数紧段上先过积分基本定理，再用图差商的连续性。

## 对动量分部积分

记 $P=\mathbf1_{|j|\ge3}$。有
$$
              P W_{p,r}=\mathscr R(p+r)P X_{p,r}
$$
在 $p\ne0$ 成立，$r=0$ 由 (2)–(3) 取极限。先在任意正紧质量带及有限自旋上，利用
$\mathscr R'(p+r)=2iJ_* (M^2+(p+r)^2)^{-1}\mathscr R(p+r)$。于是
$$
 \begin{split}
   2iJ_*\int\phi(p)P W_{p,r}\,dp
       ={}&-\int\partial_p\big[(M^2+(p+r)^2)\phi(p)\big]P W_{p,r}\,dp\\
          &-\int\phi(p)(M^2+(p+r)^2)
                         \mathscr R(p+r)P\partial_p X_{p,r}\,dp .
 \end{split}                                                       \tag{4}
$$
由 (2)，$p=0$ 所留边项为零。对右端乘 $D^{-1}$，用 $(M^2+(p+r)^2)D^{-1}\le (1+(p+r)^2)D$，各项按 (2)–(3) 由 $C_r(1+|p|)^m(1+|p|^{-1/2})(|\phi|+|\phi'|)$ 支配。故可以解除谱带，且在 $r$ 的紧段及 $Y$ 的紧段中连续。低自旋由 $|J_*|\le2M$ 处理。注意 $\phi'$ 可含 $Y$，这一步直接给的图上盖是 $C_f(1+|Y|)$，下节说明何时可去掉该损失。

## 参数两端及全纯性

对于 $|r|\ge1$，直接用[换轴稿 (4)](rotation.md#固定一根轴并微分总动量)的逐 Fourier 参数估计，横向移位不改变 $\|\varphi\|$ 的积分权，故
$$
  \|J_*(M^2+r^2)^{-1/2}F_r(Y)\|\le C_f |r|^{-1},\quad
  \|(M^2+r^2)^{1/2}F_r(Y)\|\le C_f |r|^{-1/2}.
$$
第二式直接由调和上盖。又 $\|F_r(Y)\|\le C_f |r|^{-3/2}$。因而 $J_*D^{-1}$ 上盖一致，且 $|J_*|^{1/2}$ 的范数按几何均值至多 $C_f |r|^{-3/4}$。上述证明对负实 $r$ 用横反射。

对任意非零实点附近，以 $Z_z=Z-v_z$ 的有理质量波定义复参数。取一枚离虚轴有正距的紧圆盘，普通 $v_z$ 是有界全纯向量，因为高质量端为 $O((1+M)^{-1})$，其余区域一致有界。故 $\min(1,\Lambda)Z_z$ 有界全纯；$Z$ 由正长度带读，零长度不计。对实 $f$ 的调和截断，$(M^2+z^2)Z_{z,\epsilon}$ 仍支在短长度上。质量能量等式改用 $\Re z^2$ 后由 $\Gamma_{f_Y}\le C_f\min(1,\Lambda^2)$ 及普通范数上盖得一致的 $D$ 图估计。右边普通乘子模同样由 $C_f\min(1,\Lambda^2)$ 控制，所有常数独立于 $Y$。闭算子 $M$ 的有界谱截断测试及图范数局部有界即给图全纯。复窗分解为两份实窗。

**界限。** 上面 (4) 在 $|r|\le1$ 需要 $\phi'$ 的积分权。这一线性损失在位置局部化时由外部 Schwartz 函数支付。该图收敛是对实位置测试及其平移成立，不对未磨光的固定 $N_p$ 断言半阶自旋可积。
