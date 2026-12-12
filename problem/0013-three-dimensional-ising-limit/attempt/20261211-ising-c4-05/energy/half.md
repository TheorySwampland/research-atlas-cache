# 仅分离一个光坐标的异槽位置矩

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 采用本端[扩张窗](wave.md)、[有限零线段](line.md)、[二阶矩尾](tail.md)、[单磁波 (1)–(3)](packet.md)及其候选前提，另用 t13t [单切线长度支撑及图上盖 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)。固定任一实际磁切线。$u=(s-x)/\sqrt2,\ v=(s+x)/\sqrt2$，光动量 $a,b>0$，实时间能量 $A=(a+b)/\sqrt2$。在本页两槽测试只须按 $u$ 分离，$v$ 不设符号条件。因而不要求对应的两个算子彼此对易。

## 结论

取 $F_\pm$ 为两个实时间 Schwartz 测试，
$$
      \operatorname{supp}F_-\subset\{u\ge0\},\qquad
      \operatorname{supp}F_+\subset\{u\le0\}.
$$
写 $\phi=\varphi(F_-)\Omega$，$\psi=\varphi(F_+)\Omega$，$\phi_\epsilon=B_\epsilon^*\phi$ 等。定义
$$
     N_\epsilon(l;\phi,\psi)=
          \sqrt2\epsilon\, E_\pi\!\int l(x,y)
              \overline{D_{x,y}\phi_\epsilon}\,D_{x,y}\psi_\epsilon\,M(dx\,dy).
$$
对任意固定 $\epsilon>0$，由[磁波粗界 (3)](packet.md)可作二次增长的测试。存在固定连续 Schwartz 半范数 $p$，使 $0<\epsilon\le1$ 时
$$
 \boxed{\begin{aligned}
   |N_\epsilon(y^2;\phi,\psi)|&\le p(F_-)p(F_+),\\
   \lim_{\epsilon\downarrow0}N_\epsilon(y^2;\phi,\psi)
       &=\int y^2\langle\phi,bG_{dy}\psi\rangle,\\
   |N_\epsilon(xy;\phi,\psi)|+|N_\epsilon(x^2;\phi,\psi)|
       &\le \epsilon^{-1/2}p(F_-)p(F_+).
 \end{aligned}}                                                     \tag{1}
$$
也可将两槽对调。上盖的半范数可对全部实际切线统一，极限逐切线取。此处允许复测试，量本身对第一槽共轭。没有给异槽复测度的二次权**全变差**作一致上盖。

## 紧支磁场的硬切

先取实紧支测试，支撑在相应开半空间内。记 $C=\varphi(F_-),J=\varphi(F_+)$，$Z_+=CJ\Omega,\ Z_-=JC\Omega$。$K$ 充分大，上盖两支撑上的 $1+|u|+|v|+|y|+1/|u|$ 的一个固定大倍数。常数至多依赖 $K$ 的固定多项式及两测试的固定连续半范数乘积。记 $\chi$ 为[尾稿](tail.md)的偶截断，窗半径 $L$ 取二幂。对 $l=y^2,xy,x^2$ 置
$$
       d_L(x,y)=L^{-2}l(x,y)
           [\chi(x/(2L))\chi(y/(2L))-\chi(x/L)\chi(y/L)] .
$$
这是一组固定形状的乘积窗的有限和。$L\le K$ 的部分直接用能量总量。对 $L>K$ 作[扩张窗 (1)](wave.md)同一计算，实时间图上两段的真空波此时给
$$
    \sqrt2\epsilon\,\langle\phi_\epsilon,T^M_{00}(d_L)\psi_\epsilon\rangle
        =\langle\Sigma_{\epsilon,L},Z_+\rangle+
               \langle Z_-,\mathscr T_{\epsilon,L}\Omega-
                                                   \Sigma_{\epsilon,L}\rangle ,
                                                                    \tag{2}
$$
其中 $\Sigma$ 为正半段硬切真空波，$\mathscr T$ 为全窗。确实图在 $v\ge0$ 的位置 $(-\epsilon^2 v,v,y)$ 与 $C$ 类空。若 $v$ 超过 $C$ 的全部 $v$ 坐标即由两光坐标次序成立。否则 $|v|\lesssim K$，而窗支在 $|(x,y)|_\infty\ge L$，$x=\sqrt2\epsilon v$。按所取的充分大倍数，$|y|$ 已大于 $C$ 的几何直径及离原点距离的固定大倍数，故仍类空。负半段与 $J$ 同理。两端采用[磁场图估计 (1)](packet.md)，足以在类空分离小片作时空涂抹与撤除。式中不得把两份 $Z$ 等同。

对 $l=y^2$，硬切主波按[同次推进 (5)–(6)](../boost/strong.md)为
$$
       i\widehat g_L(k)
           \left(t_{vv}/b-\epsilon^2 t_{uu}/a\right),
      \qquad g_L(y)=d_L(0,y).
$$
$g_L(y)=g(y/L)$，$g$ 紧支且远离零。第一项在 (2) 中正好给 $\langle\phi,H_{g_L}\psi\rangle$。对此只须保持 $L>K$ 固定，令推进参数另趋零，[弱极限 (1)、(4)](../boost/limit.md)识别左边的极限，硬切余项趋零。右侧光面配对满足
$$
           \sum_{L>K} L^2|\langle\phi,H_{g_L}\psi\rangle|
                                         \le p(F_-)p(F_+),          \tag{3}
$$
因为 $g_L\ge0$ 且 $\sum L^2 g_L\le C y^2$，并用[磁长度图上盖](../../20261211-conformal-locality/light/scalar.md)在磁波上控制 $b(Y^2+\kappa)$，$\kappa=\int z^2\mu(dz)\le h$。该上盖从 $\rho([0,M])$ 的统一界和质量窗支撑比较得到，可以对切线统一。

第二主波不能直接用相反楔荷。所需的较弱结论是
$$
   \left\langle Z_\pm,\,\widehat g_L(k)t_{uu}/a\right\rangle
                          =o(1)\quad (L\to\infty)                   \tag{4}
$$
且绝对值有固定的图上盖。用应力偏振内积，取纵动量 $n$、质量 $m$ 和横向快度 $\theta$，令 $P=\sqrt{n^2+m^2}$，$k=P\sinh\theta$，$A=P\cosh\theta$。偏振按横向推进平移选取，即由 $k=0$ 处的正交基用该推进搬运。应力生成的子空间和其正交投影保持这一酉作用。因 $dk/A=d\theta$，导数 $\partial_\theta$ 是横向推进的生成元乘一个相位。更具体地，偏振由静止系的迹和自旋二标签按张量变换给出，在每个 $m>0$ 用先纵推再横推的基，横推只移动最后一个参数。两份向量 $Z_\pm$ 在这个生成元及其任意固定时间能量幂的共同域中，由磁场协变后对两个测试同时微分及[磁场图界](packet.md)。用一维 Sobolev，
$$
       \int dn\,d\rho_j(m)\sup_\theta |Z_\pm(n,m,\theta)|
            \le C\sum_{d=0}^1
                 \|(1+P)^3\partial_\theta^d Z_\pm\|_2 .
$$
这里仅取相应应力分量，$j$ 是应力质量标签，积分权的 Cauchy 用 $\rho_j([0,M])\le CM$。改回 $dk$，$|t_{uu}/(a A)|\le C$，且每个 $n,m>0$ 的该系数沿 $k$ 连续，$n<0$ 时也同样成立。用上式支配，令 $k=q/L$ 即得 (4)，因为 $\int\widehat g(q)dq=2\pi g(0)=0$。

在 $K<L\le K/\epsilon$，$y^2$ 窗的其余真空波按[扩张窗 (2)](wave.md)及其后求和给 $O_K(\epsilon/L)$。当 $L\to\infty$ 且 $\epsilon L$ 在正紧段时，配对为 $o_K(\epsilon/L)$。若 $l=xy$ 或 $x^2$，则每个乘积窗的纵向因子在零点取零，硬切无主项。余波界可改成
$$
       C_j\epsilon(1+L|k|)^{-j}.
$$
事实上纵向系数的一阶导数未必在零点消失，硬切的 $w F(w)$ 只有 $C/(1+L|w|/\epsilon)$。乘 $|D|\le C(|w|+\epsilon|k|)$ 和横窗 Fourier 的 $L$ 因子得到该界，另一个 $k^2$ 项仍有[扩张窗 (2)](wave.md)的衰减。乘 $(1+A)^{-3}$ 后余波二次范数至多 $C\epsilon/\sqrt L$。用 $A=\sqrt{n^2+k^2+m^2}$，确实
$$
        \sup_k\int\frac{(1+A)^{-6}}A\,dn\,d\rho_j(m)<\infty
$$
由 $dn\,d\rho_j$ 在原点附近的半径 $s$ 盒质量 $O(s^2)$ 和大端的同一多项式上盖即知。于是这两种窗在此段乘 $L^2$ 后的配对总量至多 $C_K\epsilon^{-1/2}$。

## 真空乘法与过渡区

对同一批 $d_L$ 用[尾稿 (3)–(8)](tail.md)的证明。列出需要改变的几处。

1. $K<L\le K/\epsilon$，在 $x\ge0$ 处取 $C$，$x<0$ 取 $J$。$C$ 作用后的位置满足 $x_0=(\epsilon v_C-u_C/\epsilon)/\sqrt2$，$x_0^2-s_0^2=-2u_C v_C$。距离估计的分子中 $x^2+(y-y_0)^2\gtrsim L^2$，足以吸收 $O(\epsilon |x|\sup |v_C|+\sup|u_C v_C|)$，而 $u_C>0$ 仍留有 $c |x|/(K\epsilon)$。所以 $d\ge c_K(|x|+\epsilon L^2)$。另一侧同理。在该稿 (5) 上、下两份线性波分别用 $Z_+,Z_-$，均有该稿 (6) 的积分估计。各形状的二次面导数仍是 $L^{-2}$ 乘固定形状。故在本段各档的势配对乘 $\sqrt2\epsilon L^2$ 后至多为 $C_K\epsilon L(1+\log(1+C/(\epsilon L)))$。
2. $L>K/\epsilon$，两端的全部零时因果盘都在半宽 $c_0 K/\epsilon$ 的方片内，$c_0$ 小固定。将 $J$ 移到第一槽便与 $Z_-$ 在整个环带上的真空波相消，仍得尾稿 (8) 的 $C_K(\epsilon L)^{1-p}$，$p>1$。不必交换 $C,J$。
3. $L\to\infty$ 而 $\epsilon L$ 保持在正紧段，按[有限零线段](line.md)给零极限。其中 (2) 的论证不要求两端有 $v$ 次序，换元后两支撑仍收缩到同一条有限零线段。该稿 (3) 中对易性只需用于删缝后 $\pm x\ge\delta$ 的两份边际，这里使用换元后坐标。由于 $\epsilon v_C/L,\epsilon v_J/L\to0$，而两端 $u$ 符号正确，固定 $\delta>0$ 时这些读数最终分别与另一端严格类空。删缝误差本身是上确界误差。故有限零线段的结论仍成立，实磁场用固定谱截断后再撤掉。和尾稿 (6) 后的推导一样，势配对乘 $\sqrt2\epsilon L^2$ 后趋零。
4. 对 $y^2$，(2) 的第二主波在乘 $L^2$ 后用 (4) 给 $\epsilon^2 L^2 o(1)$，与其余误差有同样的二幂尾控制。在 $K<L\le K/\epsilon$ 先取 $\epsilon L$ 很小的部分，由几何级数统一消去。剩余正紧段仅有有界多档，用点态小量。远端若在 $K/\epsilon$ 以外，先用该稿 (8) 舍去 $\epsilon L$ 充分大的部分，再将前段的门槛增至余下的固定上端即可。第一主波用 (3)。因而
   $$
       \lim_{N\to\infty}\sup_{0<\epsilon\le1}
           \sum_{L\ge N} L^2 |N_\epsilon(d_L;\phi,\psi)|=0
                                    \qquad(l=y^2).
   $$
   对含 $x$ 的两种权只须绝对和 $O_K(\epsilon^{-1/2})$。这里绝对值是在每档先作配对后取。

有限截断窗的极限由[推进弱式 (1)–(2)](../boost/limit.md)给出，故 (1) 对紧支磁测试成立。一般 Schwartz 测试按 $|u|$ 的正半轴二幂段、$1+|v|+|y|$ 的大端分割，使用 $u=0$ 的任意阶消失和无穷远迅降吸收 $K$ 幂。固定 $\epsilon$ 下由[单磁粗界 (3)](packet.md)确认所得积分就是所写的二次权，再用可和上盖得到 (1)。复数按实虚分开。此处仅在固定 $\epsilon$ 用粗界重新拼合，没有把它当作一致可积上盖。
