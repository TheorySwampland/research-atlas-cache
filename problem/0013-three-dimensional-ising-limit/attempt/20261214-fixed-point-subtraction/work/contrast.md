# 有限整锥期望仍允许预解二幂尾恰为磁幂

本篇用 02 [周期广义自由标量 (2)–(7)][period] 的同一对照族检验[预解上界 (6)](coherent.md)。沿用其参考实子空间识别、整未来锥模算子和[参考磁波 (2)–(4)][scalar]。本篇的新计算是有限截面趋向无穷的**单个有界图块**，并取两相邻尺度之差。预解不取导，因而对照无需满足[预解正平方](flow.md)中有关真实 Ising 质量型的假设。

## 1　结论

取 $0<\delta<1/4,\ d=1/2+\delta$。在 02 的对照中取实频率 $n>0$，不局限于整数。令调制振幅 $0<\eta<1$，
$$
 \begin{aligned}
       w(x)&=1+\eta\cos x,\\
       Z_\theta&=1+\eta\Re\left[
          e^{i\theta}\Gamma(2\delta+in)/\Gamma(2\delta)\right],\\
       T_\theta(m)&=\sqrt{w(\theta+n\log m)/Z_\theta}.
 \end{aligned}
$$
只须在原稿的 Fourier 计算把第 $j$ 次谐波频率改成 $jn$。在 $L^2(db\,dk\,dm/b)$，记 $4ab=k^2+m^2$，$E=a+b$，
$$
          \psi=c_d m^{d-1}e^{-E/2},\qquad
          \psi_\theta=T_\theta\psi .
$$
范数均为一。令 $\mathsf P_\theta(R)$ 为实子空间 $H_\theta(C_R)$ 的 Tomita 图第一投影块在 $\psi_\theta$ 上的期望，即[有界读数](flow.md)取 $\nu=0$，$\mathsf P_\theta(\infty)$ 取 $V_+$。存在严格正的连续双周期函数 $D(\theta,\varphi)$，两参数的周期都是 $2\pi$，使
$$
 \boxed{\qquad
      \mathsf P_\theta(\infty)-\mathsf P_\theta(R)
         = R^{-\delta}\left[
                  D(\theta,\theta-\tfrac n2\log R)+o(1)\right] .
       \qquad}                                                       \tag{1}
$$
误差对 $\theta$ 一致。取 $n=4\pi/\log 2$ 时，
$$
 \boxed{\qquad
       \mathsf P_\theta(2R)-\mathsf P_\theta(R)
         = R^{-\delta}\left[
           (1-2^{-\delta})D(\theta,\theta-\tfrac n2\log R)+o(1)\right]
                         \ \asymp\ R^{-\delta}.
       \qquad}                                                       \tag{2}
$$
对照的整锥模生成元在每枚点波上有有限期望，由[周期稿 (5)–(6)][period]；虚高度换为 $1/2$ 只改磁单位并移动 $\theta$。该族按实际二点规则换单位是 $\theta\mapsto\theta-nt$，$\sqrt\epsilon K_\theta(\sqrt\epsilon)\asymp\epsilon^{-\delta}$。故即便沿[预解稿 (1)](coherent.md)的移动轨道，这个慢幂在对照中也是真实的。这里不主张存在这样的 Ising 切线。

## 2　换回同一张参考图

用 $D_0$ 表参考伸缩生成元，
$$
       (e^{itD_0}f)(b,k,m)=e^t f(e^t b,e^t k,e^t m).
$$
用 $\mathscr G$ 表参考整未来锥图。在双空间中以复共轭后的坐标表示第二分量，即两分量写作 $(f,\overline{S f})$，$S=e^{i\pi d}C e^{-\pi D_0}$，$C$ 是普通复共轭。算子 $U$ 同时作用于两槽时记 $\mathbf U=U\oplus\bar U$。参考图投影写作 $P$，有
$$
       P(f,0)=\left(r(D_0)f,\ e^{-i\pi d}j(D_0)f\right),\qquad
       r(x)=\frac1{1+e^{-2\pi x}},\quad j(x)=\frac1{2\cosh\pi x}.
$$
沿用[周期稿的条带乘法][period]。取 $p(x)$ 为实边界上无零点的解析周期函数，在 $0\le\Im x\le n\pi$ 上用
$$
       p(x)=\exp\left(\sum_{j\in\mathbb Z}
                       \frac{2u_j}{1+e^{-\pi nj}} e^{ijx}\right),
       \qquad u(x)=\tfrac12\log w(x) .
$$
有 $|p(x)|^2=w(x)$ 于实边界，$p(x+in\pi)=\overline{p(x)}$。令 $p_\theta=p(\theta+n\log m)/\sqrt{Z_\theta}$。则 $\mathbf p_\theta$ 将 $\mathscr G$ 双射到自身，$m_\theta=T_\theta/p_\theta$ 为酉乘子。故投影到调制后的整锥图 $\mathbf T_\theta\mathscr G=\mathbf m_\theta\mathscr G$ 后，结果为 $\mathbf T_\theta y_\theta$，其中
$$
          y_\theta=\mathbf p_\theta^{-1} P (p_\theta\psi,0)
                             \ \in\mathscr G.                       \tag{3}
$$

记 $Q$ 为[参考 Hankel 变换 (3)][scalar]中的长度平方 $h_0$，$Y=i\partial_k$。定义
$$
       U_s=e^{-is bQ},\qquad V_s=e^{-is bY^2}.
$$
两族强对易。由[参考分式变换 (4)][scalar]，参数 $-1/R$ 把 $V_+$ 双射到 $C_R$。确实 $u\mapsto u/(1+u/R)$，横坐标除以同一分母，$v-y^2/u$ 不变。两边的紧支测试按光滑换元互换。因此调制后的截锥图是
$$
                \mathbf T_\theta\mathbf U_{1/R}
                                  \mathbf V_{1/R}\mathscr G .
$$
利用图包含及正交勾股，(1) 左边恰为 $\mathbf T_\theta y_\theta$ 到这份闭子空间的距离平方。

对 $s\ge0$，$\mathbf U_s,\mathbf V_s$ 各自把参考图送入自身。以 $U_s$ 为例，伸缩共轭将 $bQ$ 乘 $e^{-t}$，故 $e^{itD_0}U_s f=e^{-is e^{-t} bQ}e^{itD_0} f$。对 $\operatorname{Dom}e^{-\pi D_0}$ 的 $f$，右侧可延拓到 $0<\Im t<\pi$，第一个因子为压缩。由谱紧窗唯一性得 $e^{-\pi D_0} U_s f=U_{-s}e^{-\pi D_0} f$。再用 $C$ 即得 $S U_s f=U_s S f$。$V_s$ 相同。还需
$$
                 \bigcap_{s>0}\mathbf U_s\mathscr G=0 .             \tag{4}
$$
交空间对整群约化，故也被生成元的正、负谱投影保持。$b Q$ 无零本征向量，因 Hankel 变换把 $Q$ 化为正半轴上的长度平方。两投影恰分出两槽。$\mathscr G$ 是闭单射的图，不含非零的单槽向量，故 (4) 成立。

## 3　只伸缩质量坐标

令 $h=R^{-1/2}$，$S_h f(b,k,m)=\sqrt h f(b,k,hm)$。$\mathbf S_h$ 保持 $\mathscr G$，因为 $S_h$ 为实且与 $D_0$ 强对易。另有 $S_h Q S_h^{-1}=h^{-2}Q$，$S_h$ 与 $b,Y$ 强对易。记
$$
       \varphi=\theta+n\log h \pmod {2\pi},\qquad
       L_{h,\theta}=h^{-\delta}\mathbf S_h y_\theta,\qquad
       W_{h,\theta}=(1-\mathbf U_1)L_{h,\theta}.
$$
$L_{h,\theta}$ 本身的范数不需有界。用 $S_h T_\theta S_h^{-1}=\sqrt{Z_\varphi/Z_\theta}\,T_\varphi$，上节的距离变成
$$
 \begin{aligned}
 & R^{\delta/2}
     \sqrt{\mathsf P_\theta(\infty)-\mathsf P_\theta(R)}\\
 &\quad=\sqrt{\frac{Z_\varphi}{Z_\theta}}\,
     \operatorname{dist}\big(\mathbf T_\varphi\mathbf V_{-h^2}L_{h,\theta},
                           \mathbf T_\varphi\mathbf U_1\mathscr G\big)\\
 &\quad=\sqrt{\frac{Z_\varphi}{Z_\theta}}\,
     \operatorname{dist}\big(\mathbf T_\varphi W_{h,\theta},
                           \mathbf T_\varphi\mathbf U_1\mathscr G\big)+o(1).
                                                                    \tag{5}
 \end{aligned}
$$
第一步撤去 $\mathbf V_{h^2}$，因它和 $\mathbf T_\varphi$ 对易。第二步用了 $L_{h,\theta}\in\mathscr G$ 以及
$$
       \sup_\theta\|(1-\mathbf V_{h^2}) y_\theta\|
                                      = O(h^\sigma)
                        \qquad(\delta<\sigma<1).                    \tag{6}
$$
为证 (6)，设 $A=bY^2$。由 Gaussian 直接积分，$\|A^{\sigma/2}\psi\|<\infty$。因为 $k$ 的 Fourier 宽度为 $b^{-1/2}$，乘 $bY^2$ 不损失 $b$ 的幂。$p_\theta$ 及逆与 $A$ 对易。把 $A^{\sigma/2}$ 换过 $r(D_0),j(D_0)$，在伸缩积分中只多出 $e^{\sigma t/2}$。两核为
$$
       \tfrac12\delta_0-\frac i{4\pi}\operatorname{pv}
                           \frac1{\sinh(t/2)},\qquad
                   \frac1{4\pi\cosh(t/2)}
                                                                    \tag{7}
$$
（积分乘 $e^{itD_0}$），可按[预解核 (5)][kernel]及 $\cosh$ 的 Fourier 公式，后一式亦由 $x=e^t$ 的 Beta 积分得到。多出的差因子在原点消去主值，在两端与核相乘可积。先对截断积分再用闭性得共同 $A^{\sigma/2}$ 图上盖，故有 (6)。

[边界向量稿](profile.md)证明有连续向量 $W(\theta,\varphi)$，对任意 $h\downarrow0$ 及任意移动的 $\theta$ 都有
$$
            W_{h,\theta}=W(\theta,\theta+n\log h)+o(1),
                  \qquad W(\theta,\varphi)\ne0 .                    \tag{8}
$$

## 4　不能把正量搬出第一档

还需证明 (5) 中的极限距离严格为正。若某对 $(\theta,\varphi)$ 给零，固定 $\theta$，取 $h_j\downarrow0$ 使 $\theta+n\log h_j=\varphi$ 模 $2\pi$。由 (8)、乘子的有界可逆性及 $L_{h,\theta}\in\mathscr G$，
$$
             \operatorname{dist}
               (L_{h_j,\theta},\mathbf U_1\mathscr G)\to0.
$$
取任意 $s=e^{-2\pi k/n}$，$k$ 为正整数。因 $\mathbf S_s L_{h_j,\theta}=s^\delta L_{s h_j,\theta}$，$\mathbf S_s$ 保图，故
$$
             \operatorname{dist}
               (L_{s h_j,\theta},\mathbf U_{s^{-2}}\mathscr G)\to0 .
$$
$1-\mathbf U_1$ 将后一闭空间送入自身。又 $s h_j$ 对应的相位仍为 $\varphi$，由 (8) 得 $W(\theta,\varphi)\in\mathbf U_{s^{-2}}\mathscr G$。令 $k$ 任意，用 (4) 得该向量为零，矛盾。

因此
$$
       D(\theta,\varphi)=\frac{Z_\varphi}{Z_\theta}
           \operatorname{dist}
            \big(\mathbf T_\varphi W(\theta,\varphi),
                         \mathbf T_\varphi\mathbf U_1\mathscr G\big)^2
$$
严格正。它连续，因为 $\mathbf T_\varphi$ 范数连续且逆有共同上盖，取距离下确界时可把待减去的向量限在共同有界球。由紧性和 (5)、(8) 得 (1)，再按周期相减即为 (2)。

例子的限制很明确。[周期稿末节][period]给出整张 Euclidean 零时面条件下两侧仍有严格正的高斯条件协方差。它失去了题定 Ising 候选的锐面分隔。本篇没有把单场实子空间添成具有全部 Ising 输入的局域网。它排除只靠周期伸缩、整锥标准性和有限模期望在这份对照层面取得预解的四分之一次上盖。也没有对它假设真实的应力内部二次型。因此本篇不能否定[正平方稿 (1)](flow.md)结合额外物理输入可能给出的改进。

[period]: ../../20261211-ising-c4-02-entropy/periodic.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[kernel]: ../../20261211-ising-c4-07-radial-comparison/cone/modular.md
