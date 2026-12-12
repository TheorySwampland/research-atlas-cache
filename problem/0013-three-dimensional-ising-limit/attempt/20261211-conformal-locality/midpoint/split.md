# 折线剖面的分离极限

采用[支撑代数](../horizon/algebra.md)、[真空积](../horizon/product.md)与[同侧对易](tilt.md)的单切线候选前提。沿用 $2du\,dv-dy^2$ 和平移生成元 $(a,b,-k)$。$a,b$ 非负，$Y=i\partial_k$，写 $U_y(h)=e^{-ihk}$。$\mathcal M$ 是右楔 $\{u<0,\ v>0\}$ 的代数。$P_F$ 是全部横位置支撑在 $F$ 的投影，含真空。$H_f=b\,p(f)$ 在真空上为零。取
$$
             f(y)=|y|,\qquad H=H_f .
$$
其他折点可横移。允许任意有界、无界的两份闭窗 $F\subset(-\infty,0]$、$G\subset[0,\infty)$。

## 分离

对 $t\ne0,\ s\in\mathbb R$ 置
$$
        W_s(t)=e^{-it H}\, e^{-i(s/t)a}\, e^{itH}\, e^{ist b/2}.
$$
固定 $t$ 时是保真空酉群。若 $s\ge0$，则
$$
 \boxed{\quad
  \begin{aligned}
     \operatorname{Ad}W_s(t)\mathcal M&\subset\mathcal M
                                                    &&(t>0),\\
     \operatorname{Ad}W_s(t)\mathcal M'&\subset\mathcal M'
                                                    &&(t<0).
  \end{aligned} \quad}                                               \tag{1}
$$
记 $I_{F,G}$ 为两份真空空间的[乘积等距 (2)](../horizon/product.md)。则 $s\ge0$ 时
$$
 \boxed{\quad
   W_s(t) I_{F,G}(\xi\otimes\eta)
      \xrightarrow[t\to\pm\infty]{\ \text{强}\ }
      I_{F-s,G+s}\big(U_y(-s)\xi\otimes U_y(s)\eta\big),
       \qquad \xi\in P_F\mathcal H,\ \eta\in P_G\mathcal H .
       \quad}                                                       \tag{2}
$$
收敛在 $0\le s\le S$ 一致。若 $s<0$ 但两窗在向内移动 $|s|$ 后仍各留在本半轴，则相应的强极限也成立。结论没有用到 $P_F$ 保持 $a$ 的任何正阶图域。

## 几何和算子

对 $t>0$，在[剖面域](../../20261211-ising-c4-08-even-spectrum/cut.md)中先用 $e^{itH}$。将 $W_{tf}$ 中的点移 $(-s/t,st/2,0)$ 后仍在 $W_{tf}$。确实写
$$
       \mathcal L_r h(y)=\sup_z\big\{h(z)-(y-z)^2/(2r)\big\} ,
$$
则 $\mathcal L_{r+d}=\mathcal L_r\mathcal L_d$ 及 $\mathcal L_{s/t}(tf)\le tf+st/2$。前者对中间位置完成平方即得，后者只用 $f$ 的 Lipschitz 常数一。用 08 [剖面域的代数公式 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)得 (1) 首行。模共轭 $J_W W_s(t)J_W=W_s(-t)$ 给次行。

在某个闭半轴 $d y\ge0$ 上取 $d=1$ 或 $-1$。取该半轴内闭窗 $E$ 并写
$$
       \ell_d(y)=d y,\qquad \delta_d(y)=|y|-dy,\qquad
                             E_s=E+sd .
$$
$V_{t\ell_d}$ 的几何是 $(u,v,y)\mapsto(u,v+td y+t^2u/2,y+td u)$。因此对任何 $\xi\in P_E\mathcal H$，
$$
       \boxed{\quad
        W_s(t)\xi=e^{-itH_{\delta_d}} e^{-i(s/t)a} U_y(sd)\xi .
        \quad}                                                      \tag{3}
$$
在右边进入 $e^{itH}$ 之前的纵移与 $H$ 对易，且 $V_{t\delta_d}$ 在 $P_E$ 上恒等，故可把中间的 $H$ 换成 $H_{\ell_d}$。再在左边分出仿射逆变换，$v$ 上的两项恰消。这也证明 (3) 对 $A\in N_E^\pm$ 有相应的共轭等式，由[支撑代数 (1)](../horizon/algebra.md)。只要 $E_s$ 仍在原半轴，$U_y(sd)\xi\in P_{E_s}\mathcal H$，因而
$$
          \|W_s(t)\xi-U_y(sd)\xi\|
                        =\|(e^{-i(s/t)a}-1)\xi\| .                  \tag{4}
$$

当 $s\ge0,\ t\to+\infty$ 时，(1) 保证 $A\in N_E^+$ 的两个共轭算子都在 $\mathcal M$，以 (4) 用于 $A\Omega,A^*\Omega$，在 $\mathcal M'\Omega$ 上即有强星收敛，并且一致于 $0\le s\le S$。由一致有界性可扩至全部向量。两个算子相乘时，右算子的极限作用于任一固定向量，在 $s\in[0,S]$ 上是紧集，一致收敛仍成立。取 $E=F,G$ 两份算子相乘作用真空，再由 $N_E^+\Omega$ 的稠密性即得正向 (2)。对 $t\to-\infty$ 用负侧，乘积像与侧别无关。对 $s<0$，先从移后的窗用正参数 $-s$，再用 $W_s(t)=W_{-s}(t)^*$。这给指定两窗下的反向强收敛。若移动量在闭区间内变化且未越过折点，也可用两窗所走区间的固定较大半轴及算子平移的强连续性取得一致性。

## 一阶项

以下更强结论要求真空腿的法向正则性。设 $A\in N_F^+,\ B\in N_G^+$，$B$ 对楔模群是整解析元，且 $\xi=A\Omega,\eta=B\Omega$ 均在 $\operatorname{Dom}a$。写
$$
          \xi_s=U_y(-s)\xi,\qquad \eta_s=U_y(s)\eta,\qquad
                     I_s=I_{F-s,G+s}.
$$
对固定 $s\ge0$，
$$
 \boxed{\quad
   \lim_{t\to+\infty} t\left[ W_s(t) I_0(\xi\otimes\eta)
                              - I_s(\xi_s\otimes\eta_s)\right]
       =-is\, I_s(a\xi_s\otimes\eta_s+\xi_s\otimes a\eta_s) .
       \quad}                                                       \tag{5}
$$
这里不先要求乘积向量有法向导数。

先证 $a(P_E\mathcal H\cap\operatorname{Dom}a)\subset P_E\mathcal H$。可先截 $b$ 的正紧带。给定实光滑有界 $g$，各阶导数有界，且在 $E$ 上 $g=g'=0$。[二阶速度式 (1)](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)按型给
$$
                   [H_g,[a,H_g]]=H_{(g')^2}.
$$
在 $\xi\in P_E\mathcal H\cap\operatorname{Dom}a$ 这一槽，$H_g\xi$ 和右边均为零，故 $H_g^2 a\xi=0$。这里 $H_g$ 在所用 $b$ 带有界且保持法向半阶域，由[点型稿的图估计](../shellflux/point.md#剖面保持的域)在该带对有界频率取导即可，例如把 $H_g$ 写成 $e^{itH_g}$ 的 Schwartz 加权积分。取非负紧支光滑 $g$ 的可数表覆盖 $E$ 的开补即得断言，最后可解除 $b$ 截断。

于是由 (3) 对两枚单腿有 (5) 型的一阶强极限，因导数也落在移后的支撑内。记 $A_t=\operatorname{Ad}W_s(t)A$，$B_t$ 类同。写 $A^{(s)},B^{(s)}$ 表横移后的两者。取模群 $\sigma_r=\operatorname{Ad}\Delta^{ir}$，则
$$
         B_s'=J_W\sigma_{-i/2}((B^{(s)})^*)J_W\in N_{G+s}^-,
                    \qquad B_s'\Omega=\eta_s .
$$
这用到支撑代数保于推进和模共轭换侧，复参数由整解析延拓。$B_s'$ 与 $A_t$ 对易，故
$$
    A_t B_t\Omega-A^{(s)}B^{(s)}\Omega
      = A_t(B_t\Omega-\eta_s)+B_s'(A_t\Omega-\xi_s).
$$
用两枚单腿的一阶公式及 $A_t\to A^{(s)}$ 强收敛，得到 (5)。若两元均模整，则还可由模共轭得到负 $t$ 的同一公式。

## 适用范围

(2) 也适用于[横向白噪声](../horizon/weyl.md)中分居两侧的 Fock 因子。每一固定有限粒子层上可先留开折点，按各粒子的位置分段使用 (2)，再用等距逼近。每个粒子横移 $s\,\operatorname{sgn}Y$，其余一粒子变量不变。这只给该子空间上的单侧等距极限，未证它在整个空间为满射。(5) 的附加正则性在 $\ker\Lambda$ 上也未自动给出。

## 法向平移在乘积上的导数

还有一个不需模整的推论。直接取 $A\in N_F^+$、$B'\in N_G^-$，令 $\xi=A\Omega$、$\eta=B'\Omega$。若 $\xi,\eta\in\operatorname{Dom}a$，则
$$
 \boxed{\quad
     I_0(\xi\otimes\eta)\in\operatorname{Dom}a,\qquad
     a I_0(\xi\otimes\eta)=I_0(a\xi\otimes\eta+\xi\otimes a\eta).
             \quad}                                                 \tag{6}
$$
事实上 $\tau>0$ 时 $A_\tau=\operatorname{Ad}e^{-i\tau a} A\in\mathcal M$，故与 $B'$ 对易。于是
$$
       (e^{-i\tau a}-1) A B'\Omega
            = A_\tau(e^{-i\tau a}-1)\eta+B'(e^{-i\tau a}-1)\xi .
$$
在零处作右强导数，$\tau\downarrow0$ 时 $A_\tau\to A$ 强收敛，右导数存在即给左边入域。前面已证 $a\xi,a\eta$ 保留各自的支撑，故两项分别由 (2) 所用的乘积等距给出。这里并非对任意代数元作形式的乘积微分。

同一恒等式还给 $0<r<1$ 时
$$
        \|a^r I_0(\xi\otimes\eta)\|
            \le\|A\|\|a^r\eta\|+\|B'\|\|a^r\xi\|,
                                                                    \tag{7}
$$
只要求右侧两份幂有限。用 $d\tau/\tau^{1+2r}$ 在正半轴对增量取二次范数即可，由谱定理每项都带同一常数。该估计依赖所选算子范数，没有用它把 (6) 延至任意只知真空波图范数的乘积。
