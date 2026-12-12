# 正负扰动的标量磁谱

本端 ising-01，Lacia。候选。给[紧列稿 (7) 到 (9)](tight.md)的独立证明，只用[背景预算 (2)](tilt.md)、[实移相位 (4)][phase]、[单腿正分式][odd]和[删图正系数][delete]。因此紧列无原子结论可以省去共标矩阵的输入。下文对一个场列 $U_i$ 作，有限多个场列可共用一列参数。

## 两个方向的结论

设 $f_i=h_i+e_i$ 满足[背景预算 (1)](tilt.md)，$|f_i|\le M$，$|e_i|\le\eta$。假定
$$
       p_U=\lim_{t\uparrow1}\lim_i(1-t)J_{U_i}(t f_i)>\eta .
$$
取内极限沿全窗磁谱弱收敛的子列。存在进一步的子列、$s_i\downarrow0$ 与常数
$$
       0<\alpha_U\le1,\qquad
       0\le p_{0,U}\le\eta,\qquad p_{1,U}=p_U-p_{0,U}>0
$$
使对 $\zeta\in\{-1,1\}$、$u>0$、$u\ne\zeta\alpha_U$，
$$
  \boxed{\quad
       s_i J_{U_i}\left(\frac{f_i+\zeta s_i h_i}{1+s_i u}\right)
              \longrightarrow
          \frac{p_{0,U}}u+\frac{p_{1,U}}{u-\zeta\alpha_U}.
       \quad}                                                       \tag{1}
$$
此窗充分晚时非根，沿正射线已经越过的根数恰为 $\mathbf1_{u<\zeta\alpha_U}$。因而[紧列稿最后一节](tight.md#用两次相反的方向读相位)可直接接用。

## 实分式固定端点

令 $d>0$，
$$
       \theta_d(t)=\frac{t}{d+(1-d)t},\qquad
       L_{i,d}(t)=J_{U_i}(\theta_d(t)h_i+t e_i).
$$
按[实移相位 (4)][phase]，此为上半平面的 Pick 函数；两标均在上半平面，且可直接用有限图和 Hurwitz 传递。对 $0\le t<1$，$0\le\theta_d(t)<1$，首根前条件由对 $f_i$ 的正倍上盖成立。在依赖 $d$ 的共同小圆盘实全纯，因为当 $t$ 充分小时，两系数的模都小于 $1/2$。故 Herglotz 表示为
$$
       L_{i,d}(t)=\int_{[-C_d,1]}\frac{t}{1-t x}\,d\pi_{i,d}(x),
                 \qquad \|\pi_{i,d}\|=|e_i|+|h_i|/d .
$$
这里使用 $\theta'_d(0)=1/d$，正测度的零点质量包含线性项。对一切有理 $d>0$ 同时取弱极限 $\pi_d$。

在 $s>0$ 置
$$
             G_{i,s}(z)=s J_{U_i}
                   \left(\frac{f_i+s z h_i}{1+s}\right).
$$
$|z|<1$ 时对 $0<s\le1$ 是正规族。确实混合 Taylor 系数非负，按 $a f_i$ 作绝对值上盖，$a=(1+s|z|)/(1+s)$，从而 $|G_{i,s}(z)|\le s M a/(1-a^2)\le 2M/(1-|z|)$。固定实 $z=1-d<1$ 也可在充分小 $s$ 处读数。因
$$
         \theta_d(1/(1+s))=\frac1{1+d s},\qquad
         \frac{1+s z}{1+s}-\frac1{1+d s}
                    =\frac{d z s^2}{(1+s)(1+d s)},
$$
有
$$
         G_{i,s}(z)
           = s L_{i,d}(1/(1+s))+O_d(Ms)
           =\int\frac{s}{1+s-x}\,d\pi_{i,d}(x)+O_d(Ms).
$$
两读数间经过的窗均在 $[0,(1-c_d s)f_i]$ 中，沿 $h_i$ 的导数至多为沿全窗的导数，后者由单腿分式至多 $C_d M/s^2$，故误差一致。于是对每个有理 $z<1$，
$$
 \lim_{s\downarrow0}\limsup_i |G_{i,s}(z)-\psi(z)|=0,\qquad
     \psi(z)=\pi_{1-z}(\{1\})\le \eta+\frac{M}{1-z},\qquad
     \psi(0)=p_U .                                                  \tag{2}
$$
选 $s_i\downarrow0$ 足够慢，使 $G_{i,s_i}(z)$ 在这些有理点趋于 $\psi(z)$，并使 $G_{i,s_i/|z|}(z)$ 在其中的非零点趋于相同的值。逐个有限表应用 (2) 即可。由正规性，$\psi$ 在 $(-1,1)$ 的有理点上是某个单位圆盘全纯函数的限制，下文同记 $\psi$。

## 两份移动谱的有限部分相同

对每个符号取单腿测度 $\beta_i^\zeta$，
$$
       J_{U_i}(t(f_i+\zeta s_i h_i))
                   =\int\frac{t}{1-\lambda^2t^2}\,d\beta_i^\zeta(\lambda).
$$
正扰动的支撑在 $[0,1+s_i]$，负扰动在 $[0,1]$。它们在 $\lambda>0$ 处仅支于相应正根倒数，由亚纯性及正测度分式得到。将 $\beta_i^\zeta/2$ 按 $\rho=\zeta(\lambda-1)/s_i$ 推前，分别在 $[-\infty,1]$ 及 $[0,\infty]$ 取弱极限，记有限位置上的部分为 $\gamma_+,\gamma_-$。

固定 $z<1$ 非零有理，$\zeta=\operatorname{sgn}z$，令 $s=s_i/|z|$。此时
$$
        G_{i,s}(z)=\int
                  \frac{1+s}{1+s+\lambda}\frac1{1-z\rho}
                             \,d\beta_i^\zeta(\lambda).
$$
第一因子在有限位置局部一致趋于 $1/2$，在全段至多一，第二因子在无穷端趋零。因此
$$
     \psi(z)=\int\frac1{1-z\rho}\,d\gamma_{\operatorname{sgn}z}(\rho).
                                                                    \tag{3}
$$
在 $0<z<1$ 及 $-1<z<0$ 上各自由连续性传递。对任一正偶数 $n$，在相应开段内微分 $n$ 次后除以 $n!$，右端为 $\rho^n/(1-z\rho)^{n+1}$ 的非负积分。固定内点附近核及各所需导数在全支撑有界。令 $z$ 从相应一侧趋零，用 Fatou 与 Cauchy 得
$$
       \int |\rho|^n\,d\gamma_\pm(\rho)
            \le \psi^{(n)}(0)/n!
            \le C_r r^{-n}\qquad(0<r<1).
$$
故两份有限测度均支在 $[-1,1]$。这时 (3) 可在原点按幂展开，两份测度所有矩相同，因而相等。记共同的测度为 $\gamma$。由负扰动的支撑，它支在 $[0,1]$，总质量是 $\psi(0)=p_U$。

在 (3) 再取 $z$ 沿有理点趋负无穷，用 (2) 得
$$
                           \gamma(\{0\})\le\eta .
$$
另一方面[背景预算 (2)](tilt.md)使正扰动的第二枚倒根至多 $1+o(s_i)$，故 $\gamma$ 在正半轴上只能有一个支撑点。因 $p_U>\eta$，此点必存在。记为 $\alpha_U$，于是 $\gamma=p_{0,U}\delta_0+p_{1,U}\delta_{\alpha_U}$，且正扰动的第一枚倒根为 $1+s_i\alpha_U+o(s_i)$。这也给出了 (1) 的计数结论。末步在 (1) 用同一单腿分式，核为
$$
                 \frac{1+s_i u}{1+s_i u+\lambda}\,
                             \frac1{u-\zeta\rho}.
$$
由刚才的根位置，固定 $u>0$、$u\ne\zeta\alpha_U$ 时分母在实际支撑上最终有正的绝对值下界。无穷端仍无贡献，故得到 (1)。

[phase]: ../../20261211-scale-rigidity/zero/phase.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
