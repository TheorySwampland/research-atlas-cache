# 楔实制备与单腿交叉

取[同向角窗](fock.md)的固定源 $X$，目标 $Y_{\delta_j}\to Y$，同一子列上两种符号的有限粒子压缩 $J_\pm$。$+$ 指 $v>0$ 的制备，$-$ 指 $v<0$。写
$$
 \mathfrak h=L^2(\tfrac12 dr\,d\theta;\mathcal K_X),\qquad
 I_j=\mathcal J_{\delta_j}^{-1},\qquad
 \eta\odot\xi=2^{-1/2}(\eta\otimes\xi+\xi\otimes\eta).
$$
角坐标中 $\ell_\theta(x)=t-\omega_\theta\cdot\mathbf x=\sqrt2 u_\theta$。设 $A_j$ 是同一固定有界区域内的一致有界局域元，$A_j\Omega_j,A_j^*\Omega_j$ 强收敛到 $A\Omega,A^*\Omega$。例如可取有限个实时间面磁指数酉的乘积，见[单纤维稿](fiber.md)。称支撑集 $K$ 时允许逐项指定所有这些因子的紧支撑之并。

## 真实的局域角波

右楔模共轭在源端的 $(s,k)$ 表示中为
$$
           J\psi(s,k)=C\psi(s,-k),
$$
$C$ 是 $\mathcal K_X$ 上的共轭。由[楔模公式][wedge]，共轭固定 $s$、翻转 $k$、与纵向推进及保 $s$ 的零旋转相容。后两者在适配标架上只改 $(s,k)$，故余下的共轭与两个实变量无关。以 $\mathcal K_{\mathbb R}$ 表其不动空间。

给定开角弧 $I$、实有界光滑 $g$ 紧支于 $I$、$a\in\mathcal K_{\mathbb R}$，以及实光滑紧支函数 $f$，写
$$
             \eta(r,\theta)=i\,g(\theta)\widehat f(r)a .             \tag{1}
$$
若存在 $c$ 满足 $\max\operatorname{supp} f<c<\inf_{\theta\in I,x\in K}\ell_\theta(x)$，称其为 $+$ 情形。若 $\min\operatorname{supp} f>c>\sup_{\theta\in I,x\in K}\ell_\theta(x)$，称为 $-$ 情形。这里 $f$ 用正相位 Fourier。下面证明可由对应符号的一组**自伴**角合成算子 $L_j$ 在真空上的波形，任意逼近 (1)，其中 $L_j$ 对充分大 $j$ 与 $A_j$ 对易。每组固定精度独立运作，不声称算子范数随逼近一致。

先令 $f$ 的积分为零。一般情形减去同积分、支在同一半线深处且宽度趋于无穷的平滑窗，按 Plancherel 在 $dr$ 的二次范数中误差趋零。先取 $+$ 情形。取实偶 Schwartz 函数 $\chi(k)$ 积分一，源波
$$
          \psi(s,k)=\widehat f(s/\sqrt2)\chi(k)a
$$
属于 $ds\,dk/(2s)$ 的二次空间。它位于向 $u$ 正向或反向平移到边界 $\sqrt2 u=c'$、$v>0$ 的右楔实空间内，其中 $\max\operatorname{supp}f<c'<c$。具体先移走 $c'$，剩下 Fourier 窗支在负半线。以推进作用 $\psi(e^{-z}s,k)$ 延拓到 $0<\Im z<\pi$，$s$ 进入下半平面。零端由零积分给 $O(s)$，无穷端分部积分给一致快降，顶边为 $J\psi$。按[楔稿 (2)][wedge]的闭图论证，得 Tomita 实不动性。$-$ 情形用左楔和上半平面，同一个 $C$，平移后窗支在正半线。两相反楔的模共轭相同。

由楔实空间的定义和有界强星逼近，$\psi$ 可由紧含该楔中有限个局域有界算子的自伴组合的真空向量逼近，支撑可依精度。可扣去真空均值。为了在取 $\int dk$ 后仍有控制，先把逼近项沿 $u$ 及横向作紧支平移卷积，平移足够小以保留 $c$ 的余量。此操作从原二次空间连续进入任意 $(1+s+|k|)^N$ 的加权图范数。保持指定精度时最后对每个逼近项再作足够小的 $v$ 平移卷积，保留 $v$ 的符号并得到全部能量图光滑性。近似单位收敛于所需的 $(1+s+|k|)^N$ 图范数，因为平移在这些变量中只乘相位。于是按此图范数逼近 $\psi$。上述每个紧支集合可放入同一楔内的一枚较大有界菱形，或对有限个因子直接沿用[角窗 (2)](arc.md)的逐点几何。

将每枚所得源自伴元按角窗稿搬到目标，实验室中再作实时间卷积，取
$$
            h=-\rho',\qquad \rho\in C_c^\infty(\mathbb R;\mathbb R),
                  \qquad \int\rho=1 ,
$$
$\rho$ 为支撑足够小的近似单位。以 $\delta_j^{-1/2}g(\theta)$ 积角，得自伴算子 $L_j$。变换后各点有 $\ell_\theta(x)<c$ 留固定余量，而 $v_\theta$ 一致趋于正无穷，故与 $K$ 严格类空。$-$ 时两不等式反向。于是每组固定制备最终都与 $A_j$ 对易。

## 只在估计中拆频

为验证上述波形，先给 $\widehat h$ 在正负两半轴各取实偶二幂分割，频带 $w/2\le |E|\le2w$，$w\in2^{\mathbb Z}$，配成正、负频互为伴随。其逆 Fourier 窗 $h_w^\pm$ 有
$$
      |h_w^\pm(t)|\le C_N a_w\,w(1+w|t|)^{-N},
          \qquad a_w=w\ (w\le1),\quad a_w=w^{-N}\ (w>1) .
$$
正、负频角算子记为 $L_{j,w}^\pm$。在[角窗稿 (2)](arc.md)的位移余量下，$w\le1$ 时交换子上盖改为 $C_N a_w^2(1+\sqrt w\,d/\delta_j)^{-N}$，$w\ge1$ 时用 $C_N a_w^2(1+d/\delta_j)^{-N}$。相同能量归纳只需 $O(1+H/w)$ 步，正频用伴随增带。因此
$$
      \|L_{j,w}^\pm E_H\|
        \le C_N\|g\|_2 a_w \max(1,w^{-1/4})(1+H/w)^{1/2}.         \tag{2}
$$
零端为 $O_H(w^{1/4})$，可和，故对两个符号都能在固定能带输入上统一截到有限组。对每个 $j$，由逆 Fourier 一次范数可和，重加确实恢复紧时间支撑的原算子；并未让单个频带保持类空交换。

于是[同向角窗 (1)](fock.md) 的公式相加，负频杀掉真空，正频多出乘子 $i r\widehat\rho(r)$，恰消掉 $1/r$。有限组截断的波形收敛与 (2) 保证全波形也强收敛；等式可先在 $r$ 的离零紧段读取。由 $\int\chi=1$，取源的图逼近及 $\rho$ 的近似单位得到 (1)。这解释了同一相位 $i$ 在两种符号中都出现。保留 $i$ 才能在只用实系数的局域制备中提出同一个 $\eta$。

## 单腿交叉

有弱算子极限
$$
          D_A=\mathrm{w}\!-\!\lim_j I_j^* A_j I_j
                                 -\langle\Omega,A\Omega\rangle\,1 .
$$
对于 (1) 任一种符号和任意 $\xi\in\mathfrak h$，
$$
 \boxed{\quad
       \langle\eta,D_A\xi\rangle
                   =\langle A^*\Omega,J_\pm(\eta\odot\xi)\rangle .
       \quad}                                                      \tag{3}
$$
证明先固定一份实际自伴制备 $L_j$，令其波形为 $\eta_0$，再取**同一符号**的纯升能制备 $G_j^*\Omega_j$，波形 $\xi$。两者在真空上的向量分别与 $I_j\eta_0,I_j\xi$ 有 $o(1)$ 范数差。于是
$$
       \langle L_j\Omega_j,A_j G_j^*\Omega_j\rangle
               =\langle A_j^*\Omega_j,L_jG_j^*\Omega_j\rangle .
$$
对右边用 (2) 和[同向角窗 (2)、(4)](fock.md)，得到真空项加上 (3) 的右侧，先用 $\eta_0$。由一致有界的 $\|A_j\|$ 与 $J_\pm$ 的压缩性，按波形二次范数逼近至 (1) 和任意 $\xi$ 即可。对任意给定 $K$，满足 $+$ 条件的 (1) 波的复张成稠密：选一条足够深的共同负半线，沿 $r>0$ 用正能量边值唯一性，再对角与重数取稠密表。故矩阵极限存在且由 $A,A^*$ 的真空向量唯一决定。对 $A_j^*$ 有 $D_{A^*}=D_A^*$。

若 $\eta,\xi$ 各自满足 (1) 的一种符号 $\epsilon,\tau$，则由 (3) 及伴随，
$$
      \langle A^*\Omega,J_\epsilon(\eta\odot\xi)\rangle
          =\langle J_\tau(\eta\odot\xi),A\Omega\rangle .             \tag{4}
$$
两腿互换另得符号互换的同一关系。特别，当两者同号，得到相应双产生波的实配对；当两者异号，得到 $J_++J_-$ 的实配对和 $J_+-J_-$ 的纯虚配对，后者按 $A=A^*$ 表述。没有由此断言两个符号的弱极限相同。

## 一个紧性推论

对任一 (1) 中固定的 $K$ 外半线及相应的角域，(3) 给 $D_A^*$ 限到该半线上所生成的**实**闭子空间的 Hilbert–Schmidt 界。具体地，$J_\pm^*A^*\Omega$ 的二粒子分量给二次可积核，代入第一槽得到反线性的 Hilbert–Schmidt 映射；在该实子空间上等于 $D_A^*$，忽略共轭约定下的等距识别。其实 Hilbert–Schmidt 范数至多 $2\|A^*\Omega\|$，因为 $\odot$ 最多多付 $\sqrt2$，复 Hilbert–Schmidt 范数换实范数另多付 $\sqrt2$。在全复空间上只知复线性延拓有界，不能把两份半线实空间的并直接当作有界直和分解。

[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
