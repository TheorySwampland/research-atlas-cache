# 由单锥态差经重叠区得到双锥逐积上盖

Lacia，t16x。逐题定实际切线，在 07 [局部正规表示][local]中用[单锥 (1)–(2)](lorentz.md)、本端[几何楔模群][wedge]及其全部候选输入。采用 t16v [交换子收缩 (1)][motion] 和 08 [双锥 (5)–(8)][pair] 的矩形积分思路。本稿不用调制波的两份有侧表示。$\pi$ 只要求局部正规；下面的 $V$ 都从目标真空空间映到 $\pi$ 的表示空间。

## 结论

沿用 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$U_s$ 为真空推进酉，$v$ 乘 $e^s$。以 $D$ 表目标真空物理能量。设 $\|\xi\|\le1$ 满足单锥稿的前件，$\Phi=\omega_\xi-\|\xi\|^2\omega_\Omega$。对 $T\ge L\ge2$，取两组内菱形代数的收缩 $A,B$，分别定位在
$$
     \{u>L,\ -v>L,\ |(t,x,y)|<T\},\qquad
     \{-u>L,\ v>L,\ |(t,x,y)|<T\}.
$$
可用任意有限组菱形及局部正规闭包。则存在 $c>0$ 使
$$
    \boxed{\qquad
           |\Phi(AB)|\le C_\xi\exp(-c(L/T)\log L).
           \qquad}                                                 \tag{1}
$$
在 $T/L$ 比 $\log L$ 大时只需平凡上盖。以下假设 $T/L\le\log L$ 且 $L$ 充分大。常数可减小固定次数。定位角度可任意旋转。

## 单锥上的交织

取 $S=c_0\log L$，$c_0=1/1000$。令 $B_s=U_s B U_s^*$，$B_s^\sharp=J B_s^*J$，$J$ 为右楔模共轭。对 $|s|\le S$，全部 $B_s$ 同在一枚略放宽的右锥中，全部 $B_s^\sharp$ 和 $A$ 同在左锥中。可取单锥稿的 $L'=Le^{-S}/100,\ K'=1000(1+T/L)e^{2S}\le (L')^{1/100}$。这两枚锥还可容纳轴向右、左的任一固定开度小锥经 $|s|\le S$ 推进后的区域，只需小锥有距原点 $C L$ 的两根余量，开度常数取在 $10$ 以内。

在任一这样的锥代数 $\mathcal M$ 上，单锥稿 (1) 给 $\|\Phi\|_{\mathcal M^*}\le C L^{-c_1}$。故有收缩 $V$，满足
$$
     V C=\pi(C)V\quad(C\in\mathcal M),\qquad
                  \|V\Omega-\xi\|\le C L^{-c_1/2}.                \tag{2}
$$
确实取 $\chi=(\Phi|_{\mathcal M})_+$，在
$(\|\xi\|C\Omega,\pi_\chi(C)\xi_\chi)\mapsto\pi(C)\xi$ 上由范数比较得收缩。按 t16v 交换子收缩稿的证明在起始约化空间外延零，限制到第一项乘 $\|\xi\|$ 即得 (2)。只需有限大范围可用同一大盘中的正规版本。记左右所得为 $V_-,V_+$。

### 中间的新方向

对每个固定 $|s|\le S$，在**先撤去 $s$ 推进的坐标**选一条从右到左的有限角链。具体取空间角 $0,\pi/4,\pi/2,3\pi/4,\pi$，各取一枚开度参数 $K=8$ 的平衡锥，轴向余量 $2L$。相邻两锥的交容纳一个关于两轴平分线的小锥。把各区域共同用 $\alpha_s$ 推回。每一份的态差仍为 $O(L^{-c_2})$。因为在推进前用单锥稿 (1)，推进中各点离光锥的余量至少 $c L e^{-|s|}$，故用单锥稿 (2) 的积分上盖。此步对任意大但有界的联合支撑成立，常数与上端半径无关。取中间三份的 (2) 为 $V_1,V_2,V_3$，首尾两份用已经固定的 $V_0=V_+, V_4=V_-$。中间收缩允许依赖 $s$。于是对 $X_j=(V_j-V_{j+1})U_s$，
$$
            \|X_j C\Omega\|\le C L^{-c_3} \quad(\|C\|\le1)           \tag{3}
$$
只要 $C$ 位于推进前相邻两锥的交中。这里把 $U_s C\Omega$ 看成 $\alpha_s(C)\Omega$ 即可。

## 空间大平移的解析盘

下证对每个 $X=X_j$ 都有
$$
           \boxed{\quad
             \|X U_{i\pi/2} B\Omega\|
                   \le C\exp(-c(L/T)\log L).
                       \quad}                                      \tag{4}
$$
设 $e$ 为对应两轴平分线的空间单位向量。存在固定 $K_0\gg1$ 和 $\varepsilon>0$，使将 $B_t$（$|t|\le1$）平移至以 $(0,K_0 T e)$ 为心、半径 $\varepsilon K_0 T$ 的任一平移量后，仍在上述交区。因原支撑总大小至多 $C T$，而交锥在平分线附近有固定开度和接纳余量。

取固定小正 $\tau$，也允许其在固定正紧段中变化。以沿 $e$ 的零坐标 $\tilde u,\tilde v$ 记平移量，横量为零。在单位圆盘令
$$
     h_\pm(z)= \frac{i\tau L}{\sqrt2}
              \frac{1+z e^{\mp i\alpha}}{1-z e^{\mp i\alpha}},
             \qquad \cot(\alpha/2)=K_0 T/(\tau L).
$$
两份虚部为正，圆心对应纯虚时间 $i\tau L$。在圆周 $z=1$ 处，两值为 $\pm K_0 T/\sqrt2$，按负号给 $\tilde u$、正号给 $\tilde v$。当 $|\arg z|\le c\varepsilon\alpha$，边值仍为实数且整份平移量留在上述允许球内。这条弧的比例至少为 $c' L/T$。因此平移酉在未来管中的收缩延拓给出有界全纯向量
$$
                  z\longmapsto X\,U(h_-(z),h_+(z),0)\, U_t B\Omega .
$$
上盖为二，允许弧上由 (3) 为 $C L^{-c_3}$。在圆心用两常数定理得到
$$
          \|X e^{-\tau L D} U_t B\Omega\|
              \le C\exp(-c(L/T)\log L),\qquad |t|\le1.            \tag{5}
$$
两个极点分居同一弧的两侧，使代价是一次 $L/T$。没有依次沿两个类时方向传播两次。

## 从实推进到半圈中线

先对 $B$ 取自伴收缩。右楔模关系使 $U_w B\Omega$ 在 $0\le\Im w\le\pi$ 上有界于一，且 $U_{s+i\pi}B\Omega=B_s^\sharp\Omega$。在 $|\Re w|\le1$ 的固定矩形中，对 $X e^{-\tau L D} U_w B\Omega$ 用 (5) 所给下边和其余三边的常数上盖，固定正谐测度给出 (5) 在 $w=i\pi/2$ 的结论，可减小 $c$。

又有某个绝对 $d>0$ 下
$$
                    \|e^{d L D} U_{i\pi/2}B\Omega\|\le1 .
$$
确实定位允许先取出沿 $x$ 增加 $d L$ 的空间平移，余下收缩仍在右楔。该平移在半圈中线是 $e^{-dLD}$，见 08 双锥稿 (8) 前。于是 $\tau\mapsto X e^{-\tau L D} U_{i\pi/2}B\Omega$ 在 $\Re\tau>-d$ 有界于二，在 $d/4\le\tau\le d/2$ 有前段小量。在半径 $3d/4$ 的圆盘中挖去此实段作两常数估计，得到 $\tau=0$ 的 (4)。沿四个差相加，
$$
   \sup_{|s|\le S}\|(V_+-V_-)U_{s+i\pi/2} B\Omega\|
                    \le C\exp(-c(L/T)\log L).                     \tag{6}
$$
所有运动和解析延拓都在目标真空空间实现，未要求 $\pi$ 有强连续的 Lorentz 实现。

## 交换相反侧的交织

取自伴 $A,B$。在 $|\Re w|\le S,\ 0\le\Im w\le\pi$ 上令
$$
       F(w)=\langle\pi(A)V_+\Omega,V_+ U_w B\Omega\rangle
                   -\|\xi\|^2\langle A\Omega,U_w B\Omega\rangle .
$$
$F$ 有界于二。实边上 $F(s)$ 为**精确实数**，因为 (2) 在右锥交织，$A$ 与 $B_s$ 对易。它与 $\Phi(A B_s)$ 的差为 $O(L^{-c_3})$。在顶边有
$$
 \begin{split}
       F(s+i\pi)&=J_0(s+i\pi)+O(L^{-c_3}),\\
      J_0(w)&=\langle\pi(A)V_+\Omega,(V_+-V_-) U_w B\Omega\rangle .
 \end{split}
$$
事实上将 $V_+$ 在第二槽换为 $V_-$，按 (2) 此槽为 $\pi(B_s^\sharp)\xi$ 加小误差。剩下的 $\Phi(A B_s^\sharp)$ 由左侧单锥直接上盖。上边误差不必有解析性。

在实轴按实性反射 $F$，以 $e^{-w^2}/w$ 对整个矩形作 Cauchy 积分求 $F(0)$。上边 $J_0$ 的积分下移到 $\Im w=\pi/2$，由 (6) 得所需上盖。下边对其共轭反射同样处理。全部竖边代价为 $C e^{-S^2}$。因此 $F(0)$ 以及 $\Phi(AB)$ 有 (1) 的界。对一般收缩分实虚两部。

**用途。** 当 $T/L\le(\log L)^{1-\sigma}$，$\sigma>0$，(1) 给 $\exp(-c(\log L)^\sigma)$。联合代数若要使用本端[变宽角缝 (1)](../modular/rank.md)，仍须将其开销压在该指数以内。没有把逐积估计直接认作联合态范数。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[wedge]: ../modular/wedge.md
[motion]: ../../20261211-tangent-uniqueness/harnack/rotation/motion.md
[pair]: ../../20261211-ising-c4-08-even-spectrum/screen/pair.md
