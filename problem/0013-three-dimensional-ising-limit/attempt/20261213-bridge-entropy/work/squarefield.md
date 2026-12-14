# 在一张通常面上同时观察全部单站解

## 1　结论

用[单站稿](solverange.md)的原格、符号、全部候选输入与收敛版本。另用[层距 (7)](spacing.md)的实际切线标定。以下仍为纸面候选。把单站稿 (1) 在 $q=1$ 的随机变量平移到各站 $i$，记为 $Z_i$。不再在平方前截高。设
$$
 Q_0=[0,1)^2,\qquad
 d_R=E_\pi Z_{\lfloor R\rfloor}^2,\qquad
 \mathcal L_R(f)=R^{-2}\sum_{i\in\mathbb Z^2}
                f(i/R)(Z_i^2-d_R).
 \tag{1}
$$
$d_R$ 内无位置下标，按单站稿指高度截在 $R$ 的原点读数。以下写 $Z_{i,\le R}$ 回避混淆。取 $d_R=0$ 若 $R<2$。允许 $f$ 为有界支撑的方片指示，或光滑测试函数。主要结论如下。

1. 对任意 $0<p<1$，
$$
 \boxed{\quad
   \sup_{R\ge2}\sup_{|f|\le1_{Q_0}}
                E_\pi|\mathcal L_R(f)|^p<\infty .
 \quad}                                                          \tag{2}
$$
   上确界取确定测试。由单站稿 (4)、(11)，若 C 失败，$d_R$ 趋于无穷，而左边每份未中心化方片平均的期望都已经无穷。**在同一张通常面上仅有有界概率误差**，对数尺度的总增长可以任意慢。
2. 取实际磁切线 $X_R\to X$。有原格常数 $c_*>0$，置 $b_X(v)=\langle\Theta(0)\Theta(ve_3)\rangle_X$，则
$$
 \begin{split}
 K_X(u,v)&=c_*(uv)^{3/2}(u+v)b_X(u+v),\\
 h_X(a,b)&=\int_{a<\max(u,v)\le b,\ u,v>0}K_X(u,v)\,du\,dv,\\
 \lim_{R\to\infty}(d_{bR}-d_{aR})&=h_X(a,b)\qquad(0<a<b<\infty).
 \end{split}                                                     \tag{3}
$$
   $d_R$ 在原格上不要求单调。极限增量对非固定 $X$ 严格正，对固定 $X$ 恒零。若 $X$ 固定，$\mathcal L_R(f)\to0$ 依概率成立，即使沿其它格列有非固定切线。
3. [下一稿](singularsquare.md)证明对每条非固定切线，(1) 的任何联合极限都保留随机性。短距总增量有限时，加回一份确定面积项后，得到非平凡、正、与面积奇异的随机测度。短距总增量无限时，极限甚至局部不能用有号测度表示。还给出奇异维数界和只用两个相邻方片、无确定中心项的检验。

## 2　同一方片上的臂

以下 $s,t,L$ 在求和中走二幂，最小为一，$s$ 档取 $s\le n<2s$，可以任意截断，$|c_n|\le C n^{3/2}$。记 $Q_{i,s}$ 为该档单站和，$W_{i,s}$ 为单站稿 (7) 的半壁振幅。用其第 2 节的[中段分解][mix]、[固定倍率清洁比较][wall]及[贴壁臂][arm]，缩小 $\kappa,\gamma>0$ 后，
$$
 \begin{split}
 W_{i,t}&\le C(t/s)^{1/2-\kappa}W_{i,s},\qquad t\ge s,\\
 |Q_{i,s}|&\le C W_{i,s},\\
 \|Q_{i,s}-Q^{(L)}_{i,s}\|_2&\le C(s/L)^\delta,\qquad L\ge s .
 \end{split}                                                     \tag{4}
$$
$Q^{(L)}$ 只读以 $i$ 为心半宽 $L$ 的面片，也满足第二行。首式在 $t\gg s$ 时来自 $(t/s)^{3/2}b_i(s,t)$ 的上盖，这里 $b_i$ 表在 $i$ 上方两清洁点间的归一化条件协方差。切在固定倍 $s$ 处用中段分解，第二段由自由臂至多 $C(s/t)^{1+\kappa}$。固定倍率用振幅可比。第二行用单站稿 (8) 对水平档 $m\ge s$ 求和，$(s/m)^{1/2+\kappa}(m/s)^{1/2-\kappa}$ 可和。

为证第三行，$L/s$ 有界时取零。否则保留 $m\le\sqrt{sL}$，其余按 (8) 的二次范数可删。对保留项在半宽 $L$ 的正半盒固定侧顶壁。先把第一端投到半宽 $cm$ 的半壁，减去它振幅区间的中点，所得模至多 $C m^{-3/2}W_{i,\lfloor cm\rfloor}$。第二端按单站稿第 3 节用 $O(s^{-3})$ 的清洁壳代表。两次替换的内部不交。两代表只读半宽 $C_0 m$ 内，给定底面后，改变 $L$ 处远壁引起该区域联合律的全变差至多 $C(m/L)^{1+\kappa}$，用[涨落 (6)](axisdet.md)证明中整盒接线的赔率界。于是协方差改变的二次范数在计数并乘权后至多
$$
              C(m/s)^{1/2}(m/L)^{1+\kappa}.
$$
求和有严格余幂。取原和给定半宽 $L$ 面片后的条件均值即得同样的二次逼近，并因 $W_{i,s}$ 在片内可读而保留逐图样上盖。固定的小 $m$ 可直接取第一端本身。

给边长 $r\ge1$ 的任一格方片 $P$，写 $\fint_P$ 为格站算术平均，$\|Y\|_{P,2}=(\fint_P Y_i^2)^{1/2}$。有
$$
 \boxed{\quad
 E_\pi\|W_{\cdot,s}\|_{P,2}
          \le C\min(1,(r/s)^\gamma),\qquad
 E_\pi\|W_{\cdot,s}\|_{P,2}^4
          \le C\max(1,(s/r)^{1-2\kappa}) .
 \quad}                                                          \tag{5}
$$
首式在 $s\gg r$ 时的要点是所有站共用外臂。以片中一站为原点，取 $l$ 为 $r$ 的充分大固定倍。对 $i\in P$，
$$
 W_{i,s}\le C W_{i,l}(s/l)^{3/2} b_0(l,s).
$$
确实由中段分解先有 $b_i(l,s)$，再将两个清洁端各沿水平方向移动至中心上方，用保持远离底面与对端的有限次 Harnack。将 $b_0(l,s)$ 在更大固定倍 $A l$ 的壁分解，内端振幅有常数上盖，外端振幅读半宽 $Al$ 之外，且与 $b_0(l,s)$ 可比。后一个比较用固定倍率内振幅的正下盖，正是单站稿第 2 节的分解。由分离赔率，此外端给定全片所用的 $W_{i,l}$ 后的一次矩仍至多 $C(l/s)g_s/g_l$。乘 $(s/l)^{3/2}$，再用 $E\|W_{\cdot,l}\|_{P,2}\le C$ 即证。$s\lesssim r$ 直接用二次矩。

次式先证，$D=1+|i-j|_\infty$，
$$
        E_\pi W_{i,s}^2 W_{j,s}^2\le C\max(1,(s/D)^{1-2\kappa}).
                                                                    \tag{6}
$$
$D\gg s$ 用分离赔率。$1\ll D\lesssim s$ 时取 $l$ 为 $D$ 的小固定倍。先将第二因子依 (4) 降到 $l$，付 $(s/D)^{1-2\kappa}$。若 $s\gg D$，给定以 $i$ 为心半宽 $2D$ 的面，第一因子条件均值由单站稿 (7) 至多 $C W_{i,2D}^2\le C'W_{i,l}^2$。若 $s\asymp D$ 直接作固定倍率比较。现在两小片可用分离赔率。$D$ 有界时只对一个因子用确定上盖。求和即给 (5)。

## 3　小档自平均，大档只在罕见面上可见

取任意确定 $|f_i|\le1$。存在 $\rho>0$，使 $1\le s\le t\le r$ 时
$$
 E_\pi\left|\fint_P f_i
            (Q_{i,s}Q_{i,t}-E_\pi Q_{i,s}Q_{i,t})\right|
        \le C(s/t)^\rho(t/r)^\rho .                              \tag{7}
$$
先由单站稿 (12) 得 $C(s/t)^\gamma$。为得另一界，取 $L\asymp\sqrt{rt}$，用 (4) 替换两项，代价 $C(t/L)^\delta$。两站距离 $D\lesssim L$ 时，乘积间协方差绝对值由 (4)、(6) 及 Cauchy–Schwarz 至多 $C\max(1,(t/D)^{1-2\kappa})$。计入方片平均的方差至多 $C(L/r)^2$。远对由[相对混合][mix]的 $k=0$ 或[分离赔率][bare]的幂余量，上盖 $C(L/D)^\epsilon$ 乘两个一次绝对矩，两矩均有界。此处可取 $\epsilon<1$。相对混合中辅助两端可选在面片以内与两站距离的充分大倍以外。求和再开方得到 $(t/r)$ 的正幂。与第一界取几何平均得 (7)。

记 $A_{i,a}=Z_{i,\le a}$，$B_{i,a}=Z_i-A_{i,a}$。由 (7)、(5) 与单站稿 (12) 分别得到
$$
 \begin{aligned}
 E\left|\fint_P f_i(A_{i,a}^2-d_a)\right|&\le C(a/r)^\rho
                                                &&(1\le a\le r),\\
 E\|B_{\cdot,b}\|_{P,2}&\le C(r/b)^\gamma &&(b\ge r),\\
 E\fint_P |A_{i,a}B_{i,b}|&\le C(a/b)^\gamma &&(b\ge a\ge1).
 \end{aligned}                                                    \tag{8}
$$
最后一式在切口同档时用二次上盖。第二式还可对每档先取模，由二次矩一致有界与一次矩的几何衰减插值得
$$
       E\left(\sum_{s\ge b/2}\|Q_{\cdot,s}\|_{P,2}\right)^{2p}
                   \le C_p(r/b)^{\gamma_p}\quad (b\ge r,\ 0<p<1)
                                                                    \tag{9}
$$
其中 $\gamma_p>0$。$2p<1$ 时可直接用 Jensen。故在 $a=b=r$ 处分开小档、交叉、大档平方即证 (2)。一般有界支撑用有限个单位方片。

## 4　精确的密度与增量

取单站稿的 $k_0,U_0,\nu$，令 $\lambda=U_0 k_0^2$。有一个 $0<\lambda_*<\infty$，使任意可比大档 $s,t\to\infty$ 有
$$
        E_\pi[(\lambda-\lambda_*)Q_{0,s}Q_{0,t}]\longrightarrow0 . \tag{10}
$$
对固定面柱，取 $\nu$ 均值即由单站稿第 5 节的可和误差得到，允许档内系数变化。对 $\lambda$，由[精确边权 (3)][metric]，$U_0$ 有一列固定连续逼近，在所有 $W_{0,s}^2\pi$ 下二次误差一致趋零，因为这些密度与该稿平方重权一致可比。$k_0$ 由单站稿 (9) 及远壁影响界为有界连续函数并离零有距。再一致逼近为面柱。$\nu$ 是与 $W_{0,s}^2\pi$ 一致可比的测度的局部弱极限，故各面柱逼近的 $\nu$ 均值有极限，记作 $\lambda_*$。亦即 $E_{\nu_s}\lambda\to\lambda_*$，其中 $\nu_s$ 取单站稿第 5 节的归一化。正反矩上盖保证严格正且有限。此处不必在奇异律下任选 $U_0$ 的版本。由 (4) 和 Cauchy–Schwarz 传到 (10)。

给两个正的有限高度区间 $I,J\Subset(0,\infty)$，记 $Z_{i,RI}$ 为按 $n/R\in I$ 求和。由单站稿 (10)、(15)，用极化和 $\mathcal Q_0$ 半范数不等式，并用 (10)，
$$
 \begin{split}
 \lambda_* E_\pi Z_{0,RI}Z_{0,RJ}
  &=\sum_{n/R\in I,\ m/R\in J}a_n(1)a_m(1)
             [S(n+m)-S(n+m+2)]+o(1).
 \end{split}                                                       \tag{11}
$$
由卷积 $a_n(1)/n^{3/2}\to A=1/(\sqrt{2}\,\Gamma(5/2))$，也可将 $(1-x^2)^{-1/2}$ 的中心二项系数作 Riemann 和。用层距 (7) 的 Laplace 极限并在任意正紧区间用半参数控制导数尾，
$$
 R^5[S(k)-S(k+2)]\longrightarrow
      -2\frac{d}{dw}\frac{\pi l_D^2}{2}\int_w^\infty v b_X(v)\,dv
      =\pi l_D^2 w b_X(w),\qquad k/R\to w>0.
$$
故 (11) 除以 $\lambda_*$ 的极限是 $\int_{I\times J} K_X$，其中
$c_*=\pi l_D^2 A^2/\lambda_*$。同一计算允许区间内再乘连续的有号权。对 $d_{bR}-d_{aR}$，先去掉较小端在 $\epsilon R$ 以下的交叉项，由 (8) 损失至多 $C(\epsilon/a)^\gamma$。再送 $\epsilon\downarrow0$ 得 (3)。$b_X$ 的正谱和[迹判据](spacing.md)给出严格性。交换 $R$ 与 $cR$ 得
$h_{\sigma_{\log c} X}(a,b)=h_X(ca,cb)$。

最后，若 $X$ 固定，(11) 说明每个固定倍率带的单站二次矩趋零。取 $a=\epsilon R$，在 (8) 第一行留下 $O(\epsilon^\rho)$。交叉 $A_a B_a$ 只在切口两侧固定倍率内需保留，其余由末行一致可删，保留部分按 (11) 消失。$B_a^2$ 先截至 $M R$ 用 (11)，更高的部分由 (9) 在概率中一致小。确定中心差按 (3) 消失。依次送 $M\to\infty,\epsilon\downarrow0$ 即得第 1 节末的固定切线断言。

[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
[wall]: ../../20261211-ising-c4-05/wall.md
[arm]: ../../20261211-conformal-locality/surface/arm.md
[bare]: ../../20261211-tangent-uniqueness/fk/mixing.md
[metric]: ../../20261211-ising-c4-07-radial-comparison/shell/metric.md
