# 用反对称核局部化高斯校正，完全消除裁负误差

沿用[极限梯度 (1)–(4)](gradient.md)、[正密度 (1)–(3)](posterior.md)与[各槽连续性 (1)、(9)](../skeleton/analytic.md)的候选输入。此处 $A=\operatorname{diag}(\alpha_X,\alpha_Y)$，$c\sqrt\delta\le\alpha_i\le C\sqrt\delta$。在两份完整报告上作高斯替换，费用只读两份表逐标相加的结果。

## 结论

给定固定正紧区间 $I\subset(0,\infty)$。任取 $a,b>0$，$a/b\in I$。设
$$
    r=\frac{\lambda\theta_Y a}{\theta_X b},\qquad
    \omega^2=\frac{\alpha_X^2\alpha_Y^2}
                         {\alpha_Y^2+r^2\alpha_X^2},\qquad
    e=(\omega/\alpha_X,r\omega/\alpha_Y).
$$
$e$ 为单位向量。按[逐槽投影 (2)](../skeleton/projection.md)记
$$
  \mathcal A_{r,k}=D^k\big[(Q_X-Q_{rY})(f)
                           E e^{Z_X(f)+r Z_Y(f)}\big]_{f=0}.
$$
$Z_X,Z_Y$ 是同一测量立方拉回的两份极限场。下式中 $I_n$ 为对标准白噪声 $W$ 作 $n$ 重 Wiener 积分。可选两份真正的概率密度 $\widehat p_i(z,W)$，对任意固定高矩 $p<\infty$、固定正整数 $m$，均满足
$$
 \boxed{\begin{aligned}
  \liminf_R\mathfrak J_{E'}^0(a,b)
       &\ge\int\mathfrak J_E^0(a\widehat p_X,b\widehat p_Y)
                                                    \,dz\,d\Gamma,\\
     \|\widehat p_i-1\|_p&\le C_p\delta,\\
     \widehat p_X-\widehat p_Y
       &=\sum_{l=1}^m\frac{\omega^{2l}}{(2l+1)!}
                    I_{2l}\big[e^{\otimes 2l}
                           \mathcal A_{r,2l+1}(z,\cdot)\big]
                                      +O_{L^p}(\delta^{m+1}) .
 \end{aligned}}                                                     \tag{1}
$$
第一行没有独立于旧表的加性损失，特别没有 $e^{-c/\delta}$ 误差。常数可依赖 $I$ 与固定正叶强度。$R$ 是本次复制半径，该行沿共同聚点列取极限。各步取有限半径时仍需充分大，允许依赖给定的终深。

## 直接从有号似然构造理想密度

按齐次性取 $a+b=1$。写
$$
   d_X=a/\theta_X,\quad d_Y=-b/(\lambda\theta_Y),
       \quad B=\operatorname{diag}(d_X\alpha_X,d_Y\alpha_Y),
       \quad D_*=B(1,1)^{\mathsf T},\quad n_*=D_*/|D_*| .
$$
本页 $d_i$ 仅为有号费用权，不表常窗方差。向量 $e$ 与 $n_*$ 正交。取[梯度稿 (1)](gradient.md)等式右端 $m=d_Xm_X+d_Ym_Y$ 的 Wiener 展开
$$
                  m=\sum_{k\ \mathrm{奇}}\frac1{k!}I_k(K_k).
$$
$K_k$ 是两层有号磁荷矩乘上各槽的通道矩阵并加权，$K_1=D_*$ 为空间常数。按[点槽估计 (1)](../skeleton/analytic.md)，任指一槽，其在该槽空间位置的 Hölder 范数，以其余槽的二范数计，至多
$$
                  (C\sqrt\delta)^k(k!)^{1/3} .                     \tag{2}
$$
对 $k\ge3$，把对称张量 $K_k$ 按恰有 $l$ 个 $n_*$ 报告方向、其余方向为 $e$ 正交分解，记各部分为 $K_{k,l}$。定义首槽带报告方向、后 $k-1$ 槽联合对称的核
$$
   U_k= K_{k,0}+
       \sum_{l=1}^k\frac{k}{l}\,
                        \operatorname{proj}^{(0)}_{n_*}K_{k,l}.
$$
上标表示只投影第零槽的报告方向。令 $U_1=K_1$。将首槽与其它槽一起对称，$U_k$ 恢复为 $K_k$，因为 $l$ 枚指定方向之一落在首槽的比例是 $l/k$。置
$$
            q(z,W)=B^{-1}
               \sum_{k\ \mathrm{奇}}\frac{I_{k-1}(U_k(z,\cdot))}{k!}.
$$
于是 $E_\Gamma q_i=1$，$\operatorname{div}^*(Bq)=m$。这用高斯伴随在每阶上加一枚槽再对称。$B^{-1}$ 的范数为 $O_I(1/\sqrt\delta)$，所以各阶在任意固定高斯幂下绝对可和。$q_i$ 可能为负。

取 $Bq$ 在 $e$ 的分量，得 $d_X\omega(q_X-q_Y)$。另一方面，$K_{k,0}$ 的所有报告槽都沿 $e$，收缩后每个场槽变为 $\omega(Z_X+r Z_Y)$，故其标量核为 $d_X\omega^k\mathcal A_{r,k}$。这来自 $d_Y=-d_X/r$ 和两层独立。在第 $k$ 个奇阶上两式相除即给 (1) 最后一行在 $q$ 上的无限级数。截到 $k=2m+1$ 后由 (2) 给 $O_{L^p}(\delta^{m+1})$ 的误差。这里没有对未对称的路径核要求点态正则性。

## 有号差的反对称原函数

以 $p=(p_X,p_Y)$ 记[正密度](posterior.md)的选择。向量场 $R=B(q-p)$ 满足
$$
        \operatorname{div}^*R=0,\qquad E_\Gamma R=0.
$$
把白噪声方向记为 $u=(i,z),v=(j,w)$，向量场梯度按 $(\nabla R)_{uv}=\nabla_v R_u$ 排列。令
$$
       \Psi_{uv}=\int_0^1 s\,
               \mathcal P_s(\nabla_v R_u-\nabla_u R_v)\,ds .       \tag{3}
$$
$\mathcal P_s$ 为[正密度稿](posterior.md)中的高斯平均。$\Psi$ 是平方可积的反对称核，有
$$
                   \operatorname{div}^*_{v}\Psi_{uv}=R_u .
$$
确实，对 $R$ 的第 $n\ge1$ 阶先算，(3) 的因子为 $1/(n+1)$。对 $\nabla_v R_u$ 取 $v$ 方向伴随得到 $nR_u$，对 $\nabla_u R_v$ 得 $\nabla_u\operatorname{div}^*R-R_u=-R_u$，可在有限多项式上核对，再按每阶的张量范数延拓。各阶求和正是该恒等式，所用一阶平方可积由 (2) 和[正密度稿 (2)](posterior.md)保证。

若 $0\le\chi(W)\le1$ 的高斯梯度范数几乎处处不超过一，则按乘积公式定义
$$
 \boxed{\quad
     \widehat p=p+B^{-1}\operatorname{div}^*_{v}(\chi\Psi)
           =(1-\chi)p+\chi q-B^{-1}\Psi\nabla\chi .
 \quad}                                                            \tag{4}
$$
期望仍为一。$\operatorname{div}^*(B\widehat p)=m$，因为测试的二阶导数对称，和 $\chi\Psi$ 收缩为零。这里不必对 $\chi$ 求两阶导数。乘积公式可用有界的光滑柱函数在高斯一阶 Sobolev 范数下逼近 $\chi$，先在对多项式的一次分部积分中传递，再用右端的平方可积识别伴随。

## 适于截断的一致估计

对任一非负随机量 $F$，记
$$
          F^\#(W)=\sup_{h\in\mathcal H_0,\ \|h\|\le1} F(W+h),
$$
其中 $\mathcal H_0$ 为固定正交基的有限有理线性组合。它只涉及可数平移，零测集不影响。对一般量先取绝对值。设
$$
 \begin{aligned}
  T(W)={}&|p_0-1|+\max_i\sup_w |M_i(w)|,\\
  H_t(W)={}&\max_i\sup_z H_{i,t}(z,W),\\
  Q(W)={}&\max_i\sup_z |q_i(z)-1|
     +\operatorname*{ess\,sup}_u
        \big(\|\nabla_\cdot q_u\|_{\mathcal H}
                          +\|\nabla_u q_\cdot\|_{\mathcal H}\big).
 \end{aligned}
$$
$M_i,H_{i,t}$ 见[正密度稿](posterior.md)。每个普通或磁荷密度的插入槽取连续版本。对所有固定 $p<\infty$，
$$
     \|T^\#\|_p+\sup_t\|H_t^\#\|_p\le C_p\sqrt\delta,\qquad
                                 \|Q^\#\|_p\le C_p\delta .          \tag{5}
$$

说明 (5) 对无限维平移的统一性。对第 $n$ 阶 $I_n(F)$，在平移 $h$ 后逐项展开，第 $j$ 项为
$$
       \binom nj \langle I_{n-j}(F),h^{\otimes j}\rangle ,
$$
括号内保留 $j$ 个 Hilbert 槽。取 $h$ 的上确界只需张量范数。若预先还有固定数目的导数槽，按相同方法保留，系数至多多出 $n$ 的固定次幂。用定阶高斯超收缩和 Minkowski 估计 Hilbert 值的幂范数，至多 $C_p^n\sqrt{n!}$ 乘核范数，已含二项展开的求和。取一个空间槽的上确界前，用该槽的 Hölder 核界及[点槽稿 (9) 后的二幂网估计](../skeleton/analytic.md#白噪声密度)。允许用更大的固定幂，从而仍是上述形式。$Q$ 中第二个导数范数的上确界选择被微分的噪声槽为指定槽，原来的首槽作二阶积分。(2) 对任一指定槽均成立，除以 $k!$ 后剩的 $(k!)^{-1/6}$ 足以求和。$q$ 的非常数项从 $k=3$ 起，乘 $B^{-1}$ 后为 $O(\delta)$。其余量的非常数项至少有一枚通道因子，得 (5)。

由 (2)、(3) 及[正密度稿 (2)](posterior.md)，记
$$
           S(W)=\operatorname*{ess\,sup}_u
                     \|(B^{-1}\Psi)_{u,\cdot}\|_{\mathcal H},
$$
则几乎处处有
$$
       S\le C_I\int_0^1
              \mathcal P_s\,[\,Q+\sqrt\delta(1+T)\,]\,ds .
$$
事实上两种方向的梯度范数都受该右端中被平均的量控制，因 $k_0$ 的平方行和、列和均有界，$B$ 的条件数也有界。对 $F\ge0$ 有 $(\mathcal P_s F)^\#\le\mathcal P_s F^\#$，这里可先对任一固定 $h$ 及 $s$ 使用 $F(W+sh)\le F^\#(W)$ 几乎处处。事实上以有理向量逼近 $sh$ 时，平移函数在概率中收敛，可先用有界连续柱函数逼近，再用高斯平移密度在单位球上的统一二范数界，取子列即得。因 $sW+\sqrt{1-s^2}\,\widetilde W$ 仍为标准高斯，条件平均后对可数个 $h$ 同取上确界即可。于是
$$
    \|S^\#\|_p+
    \left\|\left(\int_0^1\mathcal P_{\sqrt t}H_t\,dt\right)^\#
                                                 \right\|_p
                                           \le C_{I,p}\sqrt\delta. \tag{6}
$$

## 选择截断

取好集 $\mathcal G$，要求 $T^\#,Q^\#,S^\#$ 及 (6) 的第二个非负随机量均小于固定充分小的 $\epsilon>0$。在该集及其所有长度至多一的有理平移上，有
$$
                  p_i\ge 1/2,\qquad q_i\ge 1/2,\qquad S\le1/4.
$$
第一式用 (3) 的正密度下盖，即[正密度稿 (3)](posterior.md)。按 (5)、(6)，对每个固定 $L$ 有 $\Gamma(\mathcal G^c)\le C_{I,L}\delta^L$。取
$$
       \chi(W)=\sup_{h\in\mathcal H_0}
                   (1-\|h\|)_+\,{\bf1}_{\mathcal G}(W+h).
$$
它在好集上为一，在 $\chi>0$ 处都有上面的三条界。对有理方向平移有一阶 Lipschitz 常数一。于是它属于高斯一阶 Sobolev 空间，$\|\nabla\chi\|_{\mathcal H}\le1$。具体可先沿每个有理方向取差商，与光滑柱函数配对时按高斯平移密度求导，得绝对值不超过方向长度的弱导数。对可数稠密的所有有限有理组合同时使用，即有梯度范数上盖。条件期望投影到有限维并用光滑高斯平均，给出一阶空间的逼近。梯度在 $\chi=0$ 或 $1$ 处为零，由各有限坐标方向上的一维 Lipschitz 版本即可。

将 $\chi$ 代入 (4)。在 $\chi>0$ 处两份混合的密度至少为 $1/2$，最后一项逐点的绝对值至多 $1/4$。$\chi=0$ 处仍为原来的正密度。因此处处非负，且 (4) 给出[高斯梯度 (1)](gradient.md)所需的精确散度。在 $\chi=1$ 处等于 $q$，其它位置用 (5)、(6) 和 $p_i\le C p_0$ 作 Hölder，得对任意固定 $p,L$ 有
$$
                   \|\widehat p_i-q_i\|_{L^p(dz\,d\Gamma)}
                                        \le C_{I,p,L}\delta^L .
$$
这只用于估计两份密度和它们的差，**不作为费用的加性误差**。直接对真正非负的 $\widehat p_i$ 用[高斯梯度 (2)](gradient.md)，完成 (1)。

上述方法没有要求初始未对称的两端路径随停止点连续。它使用了分层报告的对角性、任意实场三点界及同端普通磁荷核的全阶输入。此处只证有界正权比区间。对[比值磨平](ratio.md)和[收缩区间曲率](coefficient.md)，因区间外比较函数恰是两权中较小者的固定倍数，按[截掉过大权](profile.md#对小费用权的误差也按较小者收取)已经足够。
