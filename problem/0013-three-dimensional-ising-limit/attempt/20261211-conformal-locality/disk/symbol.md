# 临界 Gram 算子的全部高频叠加

Lacia。沿用[旋量测试 (1)–(5)](spinor.md)、[频格 (1)–(6)](packet.md)、[三频率截带 (1)–(3)](band.md)、02 [单格调制 (1)–(3)][carrier]及各自候选输入。纯零质量系数取同一二点逆权，$P_l$ 为共同低谱，$p_l$ 为其内全部先平均系数代表的闭张成投影，$Z_l=P_l-p_l$。记 $T_l G=p_l V(G)$，$T=T_1$，$B=\sup_j B_j$。本页把 02 的单格结论提升为除紧算子外的 Gram 公式。由此可以直接取任意个载频、任意系数及它们之间的干涉。

## 结论

取固定满秩平面格子 $\mathcal G$，略去原点。取实径向光滑窗 $\varphi$ 支在 $D_r$，$0<r<1$。令
$$
 \begin{aligned}
    G_\ell(x)&=\varphi(x)\big(e^{2i\ell\cdot x}+e^{-2i\ell\cdot x}\big),\\
    J e_\ell&=|\ell|^{-\delta}T G_\ell,\qquad
                     J:\ell^2(\mathcal G)\longrightarrow p_1\mathcal L ,\\
    u_\ell&=\ell/|\ell|,\qquad
    w_l(x,u)=
        \left(\frac{l-(x\cdot u)^2}{l(l-|x|^2)}\right)^\delta
                        \quad(l>r^2,\ |x|\le r).
 \end{aligned}
$$
$e_\ell$ 是格点单位向量。坐标测度为 $d^2x$。则
$$
 \boxed{\begin{aligned}
    J^*J-K_1&\text{ 是紧算子},\\
    K_l(j,\ell)&=\frac4B\int
       \big(e^{2i(\ell-j)\cdot x}+e^{2i(\ell+j)\cdot x}\big)
                      \varphi(x)^2 w_l(x,u_\ell)\,d^2x .
 \end{aligned}}                                                     \tag{1}
$$
取 $4/B=0$ 于 $B=\infty$。右端只在第二个指标取方向，故有限频率时无须恰为 Hermitian。可等价地用 $(K_1+K_1^*)/2$。若只取每对频率中的一个代表，两项都保留即可。作为二次型，误差对任意支在 $|\ell|\ge L$ 的有限系数列至多为 $o(1)$ 乘系数的平方和，$L\to\infty$，与项数无关。

在偶测试上，按两份频率的实际二次范数，每个高频方向的相对系数是
$$
       \frac{2}{B}
          \left(\frac{1-(x\cdot u)^2}{1-|x|^2}\right)^\delta .        \tag{2}
$$
这里频率权已除去 $|\ell|^{2\delta}$，Fourier 核取 $e^{-2i\ell\cdot x}$。任一严格内紧圆盘的偶信号都能用 (1)，只需取在该盘为一的窗和足够大基本周期方格的 Fourier 级数。常数及紧误差没有关于 $r\uparrow1$ 的一致承诺。

## 固定格差

任取 $l>r^2$ 及光滑 $g$ 支在 $D_r$。设
$g_N(x)=e^{2iNx_1}g(x)+e^{-2iNx_1}g(-x)$。由 02 [单格 (2)][carrier]及换单位，
$$
       \lim_{N\to\infty} N^{-2\delta}\|T_l g_N\|^2
                 =\frac4B\int |g(x)|^2 w_l(x,e_1')\,d^2x ,
                 \qquad e_1'=(1,0).                               \tag{3}
$$
核对尺度，$\mathscr U_{-\log l}V(G)=l^{1-d}V(G(\sqrt l\,\cdot))$，由[提升 (1)](spinor.md)的动量代换和逆权归一。$\mathscr U_{-\log l}p_l\mathscr U_{\log l}=p_1$。于是用载频 $N\sqrt l$ 的单格公式，再以 $x=\sqrt l\,x'$ 换回，留下 $l^{2-2d+\delta-1}=l^{-\delta}$，恰为 (3) 的权。允许 $g$ 在共同内紧集的光滑紧族中变化，因为[频格 (1)](packet.md)在固定倍率有同一范数上盖。

记 $J_l$ 用 $T_l$ 代替 $T$。若 $j=\ell+h$，$h$ 固定，按 $\ell$ 的方向旋转标架，在同一载频上对 $\varphi$ 和 $e^{2i h\cdot x}\varphi(x)$ 使用 (3) 的极化，$|j|/|\ell|\to1$。这给 $J_l^*J_l$ 与 $K_l$ 第一项的格差极限相同。第二项任意幂趋零，由 $w_l\varphi^2$ 的光滑性。$j=-\ell+h$ 由 $G_{-j}=G_j$ 换成上一情形。因为任意有界格差只有有限种，得到
$$
       (J_l^*J_l-K_l)_{j,\ell}\longrightarrow0
          \quad\text{在 }d_\pm(j,\ell)\le C,\quad|\ell|\to\infty .      \tag{4}
$$
单有 (4) 没有证明 (1)。

## 先对门槛平均

取 $r^2<l_-<1<l_+$。$\chi$ 为支在 $(l_-,l_+)$ 的光滑概率密度。写
$$
          B_\chi=\int J_l^*J_l\,\chi(l)\,dl,\qquad
          K_\chi=\int K_l\,\chi(l)\,dl .
$$
积分可按弱算子读。$J_l$ 在该段一致有界，由频格 (1) 换单位及加窗 Fourier 合成。具体地，内盘上的指数列乘 $\varphi$，在平面 Fourier 侧是固定快降窗的平移，乘 $(1+|\xi|)^\delta$ 后用带权格和 Cauchy 即得。$K_l$ 的条目关于 $d_\pm$ 一致任意幂衰减，且以同种估计依 $l$ 连续，故 $K_l$ 在算子范数中连续且是有限带矩阵的范数极限。

证明 $B_\chi$ 同样可由有限带逼近。由[频格 (2)–(5)](packet.md)的构造，可写
$$
            J_l=p_l A+D_l,\qquad
              \sup_{l_-\le l\le l_+}
                   \|D_l\mathbf1_{|\ell|\ge L}\|\longrightarrow0 .  \tag{5}
$$
其中 $A$ 独立于 $l$，属于[三频率截带 (2)](band.md#压到频格)允许的合成算子族。说明统一性。用 $r_1^2+r_2^2<l_-$ 的矩形分割径向窗，在每个频率自己的旋转标架内作同一分割及乘积级数。只须对正载频的 $\varphi$ 作乘积分解，再把每个调制加上同时翻号像。每份合成波在充分大格点已有 $P_{l_-}$ 支撑，故 (3) 的同一锥上系数比较同时适用所有 $l$。余项用 (4) 的快降和[粗界 (2)](spinor.md)给算子尾 $O(L^{2\delta_+-1-\delta})$。乘积级数中两窗固定阶常数只有多项式增长，故可取算子范数极限。小格点仅改有限秩。取高格部分时 (5) 的 $A$ 因而可选值域在 $P_{l_-}$ 内。

由 (5)，$B_\chi$ 与
$$
                   A^*\left(\int p_l\,\chi(l)\,dl\right)A
$$
相差紧算子。确实将误差两边同时截去有限格，剩下的角块范数一致趋零。括号内是[截带稿](band.md#光滑上端)两份谱演算之差，取 $f(s)=\int_{s^2}^\infty\chi(l)dl$。故该式可由有限带矩阵逼近，紧项也可以。由 (4) 的支配收敛及[紧性检验 (3)](band.md)，得到
$$
                      B_\chi-K_\chi\quad\text{紧}.                   \tag{6}
$$

## 撤平均

在 $[l_-,l_+]$ 内 $J_l^*J_l$ 递减。这里并未声称 $p_l$ 在整个物理空间递减。对任意有限系数和，投影前的原提升波都在 $P_{l_-}$ 内，$p_l$ 作用是减去递增的 $Z_l$ 投影，故平方范数递减。于是把 $\chi$ 分别取在 $(1-\epsilon,1)$ 和 $(1,1+\epsilon)$，有
$$
              B_{\chi_+}\le J^*J\le B_{\chi_-}.
$$
先将 $K_l$ 取 Hermitian 部，由 (6) 模紧不变。两份 $K_{\chi_\pm}$ 均在算子范数趋向 $K_1$ 的 Hermitian 部。对有限格的正交补做双侧截断，令其半径先增大再送 $\epsilon\downarrow0$，得 (1) 对 Hermitian 部的断言。最后 $K_1-K_1^*$ 本身紧，由 (4)、有限带逼近及[截带 (3)](band.md)即可。此证明不需要在不连续谱窗上直接使用算子交换子上盖。

**范围。** 若 $B$ 无限，(1) 退化为[临界紧性 (1)](packet.md)。本页主要新增 $B$ 有限时全部高频叠加的精确二次型，以及对其他共同谱投影可复用的[截带法](band.md)。仍未决定实际模型中 $B$ 是否有限。

[carrier]: ../../20261211-ising-c4-02-entropy/critical/carrier.md
