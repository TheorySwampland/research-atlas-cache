# 迹波质量窗的角动量和小水平动量

采用 05 [应力标架 (1)–(4)](../../../20261211-ising-c4-05/evolution/frame.md)、[角频率 (1)–(9)](../../../20261211-ising-c4-05/boost/spin.md)、[双楔磁波 (1)–(5)](../../../20261211-ising-c4-05/energy/packet.md)、[去截断 (2)–(6)](../../../20261211-ising-c4-05/energy/angle.md)、08 [实时间应力 (1)–(5)](../../../20261211-ising-c4-08-even-spectrum/operator.md)及下文所列候选前提。固定实际磁切线。以下只用 05 双楔论证的二阶矩**上盖**，不用其尾极限。

在 05 的单点能量空间写 $U_p=U_{p,\mathrm{tr}}$，只取迹槽，$p$ 是二维水平动量，$m$ 是质量。因此
$$
    U_p:L^2(d\rho_0/2)\longrightarrow\mathcal H_0
           \text{ 等距},\quad U_p[m^2e^{-t\sqrt{m^2+|p|^2}}]=V_\Theta(p,t).
$$
用 $\Pi_j$ 表单点角动量 $j\in\mathbb Z$ 的投影，写 $U_r=U_{r e}$，$e$ 固定单位向量。$J_\ell$ 是 t16w [线段配对 (1) 前](../../../20261211-conformal-locality/shellflux/bridge.md)的内部标量迹标签，范数用 $d\rho_0$，其内部位置概率写为 $\mu_{\rm int}$。

## 测试窗和结论

固定 $0<\gamma<1/2$，取 $w\ge0$ 光滑紧支于 $(16,32)$，规范为下式的 $F(0)=1$，
$$
     F(m)=\int w(c)e^{-(m^2+c)^\gamma}\,dc,\qquad
     h(m)=F(m)-F(2m),\qquad \varphi(m^2)=h(m)/m^2 .
$$
$\varphi$ 在零点取去奇值。则存在与切线无关的 $C$ 使
$$
 \boxed{\begin{aligned}
   &\int_1^2 \sum_j j^2\|\Pi_j U_{Rs} h\|^2ds\le C R^2
                                       &&(R\ge1),\\
   &\|\partial_{p_i} U_p[h(m)e^{-a\sqrt{m^2+|p|^2}}]\|\le C
                                       &&(|p|\le2,\ a\ge0).
 \end{aligned}}                                                    \tag{1}
$$
第二式允许在加正高度后使用。还用以下弱极限。若 $l\in L^2(d\rho_0)$，$\alpha$ 光滑紧支于正半轴，$\phi$ 有界连续，则
$$
 \boxed{\quad
  \lim_{R\to\infty}\int\alpha(s)\sum_j
               \phi(j/(Rs))\|\Pi_j U_{Rs}l\|^2ds
       =\frac12\int\alpha(s)ds\
                      \langle J_\ell l,\mu_{\rm int}(\phi)J_\ell l\rangle .
 \quad}                                                            \tag{2}
$$
这里 $s$ 平均不可在现有证明中直接删去。式 (2) 是 05 角频率 (1) 的标量迹槽版本。该证明中的 (3)–(9) 只需标量质量壳的等距、真面旋转及大推进的弱极限，均可由应力标架和 05 [大推进 (1)](../../../20261211-ising-c4-05/boost/limit.md)取到。具体对 $dn\,dk\,d\rho_0/(2E)$ 写梯度后，壳上 $E$ 消去，$U_p$ 的输入测度正是 $d\rho_0/2$。空间 Fourier 常数在两边相同。故若右边用等距输入 $d\rho_0$ 的 $J_\ell$，须保留 $1/2$。对非负 $\alpha$ 先用平方窗，再作一次范数逼近和线性组合。角方向符号可反转，因为标量槽关于纵轴反射不变。

## 左右楔的共同迹波

写 $E=\sqrt{n^2+k^2+m^2}$，时间和空间的相位为 $Et+nx-ky$。在光向表示取 $b=(E+n)/\sqrt2,\ a=(E-n)/\sqrt2$，以下 $a$ 与 (1) 的高度无关。取 $H(b)=e^{-b^\gamma-b^{-\gamma}}$ 于 $b>0$，其余置零。$H_0(k)$ 是非零光滑窗，紧支于 $(-1,1)$。则
$$
                   \psi=H(b)H_0(k)J_\ell h
$$
同时由左右闭楔中的两枚 Schwartz 迹测试生成。确实在 $\Im a<0,\Im b>0$ 与相反管内，分别取
$$
      e^{-b^\gamma-b^{-\gamma}}H_0(k)\,\varphi(2ab-k^2).
                                                                    \tag{3}
$$
实时间迹按 $J_\ell$ 的约定取负号。$\varphi(q)$ 由 $q$ 的主支定义，即将 $F(m),F(2m)$ 分别取 $q,4q$ 后相减除以 $q$。两管中 $2ab$ 避开非正实轴，$c>16$ 留出共同缓冲，分母在零可去。管内有任意阶 $1+|a|+|b|$ 的迅降上盖，因为大 $|ab|$ 时 $\cos(\pi\gamma)>0$，$|b|$ 的两端由第一因子控制。负实轴上的边值经 $c$ 卷积光滑，靠近 $q=0$ 直接用解析延拓。故两个边值为 Schwartz 测试。按 05 双楔磁波稿 (4) 的移线，逆变换分别支在闭右、左楔，而在正向质量壳上相同。真空迹标签含因子 $m^2$，乘回即得所给 $\psi$。乘 $a,b,k$ 的固定多项式时仍成立。

核对替换局域算子后要用的矩上盖。记 $B_\epsilon$ 为[双楔误差稿](boost.md)的推进，$\epsilon=(\sqrt2 R)^{-1}$。有
$$
 \begin{aligned}
    & R^{-1}\int |z|^2\|\nabla B_\epsilon^*\psi(z)\|^2\,d^2z
                                                  \le C_\psi,\\
    & R^{-1}\int |z|^2\|\nabla B_\epsilon^*\Theta_M(G)\Omega(z)\|^2\,d^2z
                                                  \le C R^2 p(G)^2 .
 \end{aligned}                                                      \tag{4}
$$
梯度括号表示先对向量取真面梯度，再在位置 $z$ 读出，范数含记录平均。首行允许上述多项式。次行只需任意一枚实时间 Schwartz 迹窗，$p$ 为某个固定半范数。两式均对切线一致。

以下具体说明 (4) 所用的 05 [二阶矩尾 (2)–(8)](../../../20261211-ising-c4-05/energy/tail.md)和双楔磁波稿 (2)–(3) 的移用。将双楔 Schwartz 窗在 $|u|,|v|$ 的两端和横向无穷处分片，先取紧含在左右开楔的两枚实窗。08 实时间应力 (1) 给平移光滑域的不变性，乘积至任何固定有限能量图的费用由两窗的固定 Schwartz 半范数相乘控制。局域从属关系给实窗真空腿的闭实空间归属及以下交换。若 $\widehat U$ 属于对侧的有界代数，则它保一端闭算子 $C$ 的定义域且与它交换。在两端应力和硬切应力之间，先在真空光滑域使用严格类空分离的涂抹窗。两个从属算子的乘积在这个域上可交换，例如先对一端作有界极分解截断，再用另一端的闭性。实时间硬切撤涂抹时使用 08 的固定有限阶图型上盖。这里不需要迹的本质自伴性。

因而 05 [扩张面窗 (1)、(4)–(5)](../../../20261211-ising-c4-05/energy/wave.md)的两份真空波配对和光面矩上盖仍适用。硬切只需乘积作用在真空的有限能量图，光面矩只需实窗真空腿的 Tomita 图和一次推进导数。后一导数直接由标量协变对测试微分。势项用二阶矩尾稿 (5)、(7) 将乘子先投影到对侧可交换的真面区域。其上确界误差乘
$\|C\Omega\|\|J\Omega\|+\|CJ\Omega\|$ 即可，$C,J$ 是这两端的实迹算子。于是该稿 (4)、(6)、(8) 给所有环的二次矩和上盖，常数对支撑大小及到楔边距离倒数至多固定多项式。这里不用有限零线段极限。分片的多项式费用由 Schwartz 大端及在楔边无限阶消失吸收。一般单枚 Schwartz 窗先取半径 $L$ 紧支，$|z|\lesssim LR$ 用全能量，外部只用同一稿 (7)–(8) 的大环消去，两槽取同一算子。再按大端分片，给 (4) 次行。这也是 05 双楔磁波稿 (3) 中的粗界。复窗分成实虚部使用。

## 由两份真面矩得到角上盖

在 $(n,k)$ 动量表示取
$$
 \begin{gathered}
  P_R[\psi]=R^{-1/2}\widehat{\nabla B_\epsilon^*\psi},\qquad
  W_R(n,k)=R^{-1/2}H(n/R)H_0(k)U_{\mathbf p} h,\qquad
  \mathcal L=n\partial_k-k\partial_n ,
 \end{gathered}
$$
其中 $\mathbf p$ 的两坐标按 $nx-ky$ 取号，空间 Fourier 常数按 $U_{\mathbf p}$ 取同一份。按 05 去截断稿 (2)，
$$
        R^{-1}\mathcal L P_R[\psi]
             =\partial_k P_R[b\psi]-\epsilon^2\partial_k P_R[a\psi]
                               -R^{-1}\partial_n P_R[k\psi].
$$
(4) 首行使其二次范数有界。把 $H(b)$ 改为 $H(b-\epsilon^2a)$ 恰得 $W_R$。差除以 $\epsilon^2$ 按 05 去截断稿 (5) 为一致 Schwartz 族，此处把该式的 $\tilde f$ 换成 $\varphi(q)$ 在 $q\ge0$ 的光滑延拓，负端截断，另一个 $m^2$ 因子来自实际迹。用 (4) 次行即得
$$
                    \|R^{-1}\mathcal L(W_R-P_R[\psi])\|\le C/R .
                                                                    \tag{5}
$$
直接用总能量另有 $\|W_R-P_R[\psi]\|\le C/R^2$。对每个 $j$，$\Pi_j W_R$ 沿角度旋转时除标量窗外只多纯角相位。将 $j,-j$ 成对相加，导数交叉项严格消失。如 05 去截断稿 (6)，留下
$$
       \int |H(s)H_0(k)|^2\sum_j\frac{j^2}{R^2}
                        \|\Pi_j U_{\sqrt{R^2s^2+k^2}}h\|^2ds\,dk\le C .
$$
可令 $H_0$ 在零附近非零。$H$ 在 $[1/2,3]$ 有正下界，故对 $|k|$ 小固定段换元到半径即得 (1) 首行。

## 小水平动量的统一界

下述实变量表示免去在 $R<1$ 使用推进。令 $\mathcal F(q)=F(\sqrt q)$。割线反演给
$$
       \mathcal F(q)=\int_{16}^\infty \frac{\omega(c)}{q+c}dc,\qquad
       \omega(c)=-\pi^{-1}\Im\mathcal F(-c+i0).
$$
确实绕割线用 Cauchy 公式，大端由 $\cos(\pi\gamma)>0$ 舍去。边值的 $c$ 卷积使 $\omega$ 光滑，支在远离 $16$ 的右侧，各阶导数在无穷远迅降。因此
$$
   \varphi(m^2)=\int\frac{\omega(c)}{c}
        \left(\frac1{m^2+c/4}-\frac1{m^2+c}\right)dc .
$$
为保留严格余量，可从一开始取 $w$ 支在 $(20,32)$。这使 $|p|\le2$ 时 $\sqrt{c/4-|p|^2}$ 在积分支撑上有正下界。把两个分式分别写作对 $e^{-t\sqrt{m^2+|p|^2}}$ 的 Laplace 积分，第一份核为
$\sin(t\sqrt{c/4-|p|^2})/\sqrt{c/4-|p|^2}$，另一份将 $c/4$ 换成 $c$。对 $c$ 积分后的差核 $K_p(t)$ 连同一阶 $p$ 导数在 $t\le1$ 时为 $O(t^3)$，在 $t\ge1$ 时任意幂快降，后者由换变量至两份正弦频率再分部。于是
$$
          U_p[h(m)e^{-a\sqrt{m^2+|p|^2}}]
                         =\int_0^\infty K_p(t)V_\Theta(p,t+a)\,dt .
$$
05 标架及 06 [迹速度 (4)](../../../20261211-c4-06-exterior-response/posterior/velocity.md)给 $V_\Theta(p,l)$ 和其一阶动量导数分别至多 $Cl^{-5/2},Cl^{-3/2}$，故范数积分和导数积分对 $a\ge0$ 共同受控。这证明 (1) 末行。
