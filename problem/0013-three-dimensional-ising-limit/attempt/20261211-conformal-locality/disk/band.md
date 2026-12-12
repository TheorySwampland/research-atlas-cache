# 在三根光向频率上同时截带

Lacia。采用[旋量测试](spinor.md)、[频格 (1)–(5)](packet.md)、t16y [有限传播 (1)–(5)][tube]的实际切线与逆权候选前提。沿用[存留 (1)–(3)](survival.md)的全部先积分系数。此页给出从固定格差到算子范数所需的额外条件。不要求不同方向的光荷谱投影交换。

## 光滑上端

记
$$
         Z_l=P_l-p_l
$$
为 $P\le l$ 中全部系数为零的投影。$P_l$ 与 $Z_l$ 都递增，后者因系数在嵌套支撑上相容。它们都右连续，$Z$ 的连续性可在一份共同大带内取相同闭核得到。二者在正轴都没有跳跃，由逆权酉伸缩及可分性即知。$Z_l$ 的并稠密，事实上若 $u$ 在某个共同有限带内，在全正质量空间上
$$
           M^2 h(\epsilon\sqrt E) u\in\bigcup_l Z_l\mathcal L
$$
对任意偶 Schwartz 窗 $h$、Fourier 原像光滑紧支，见[欧拉式 (2)](survival.md)。固定 $\epsilon$，乘子有界，故可把 $u$ 扩到任意波而使输出属于并的闭包。取 $h(0)=1$，在 $M$ 正紧且 $E$ 有界的输入上先除 $M^2$ 再令 $\epsilon\downarrow0$。这样的输入稠密。下文也可以全程只用 $Z_l$ 的 Stieltjes 积分。

设 $L$ 的谱族为 $P_{s^2}$ 或 $Z_{s^2}$，$s\ge0$。给三根旋量方向
$$
       e_1=(1,0),\quad e_2=(0,1),\quad
                        e_3=(1,1)/\sqrt2,\qquad Y_i=\sqrt{b_{e_i}} .
$$
$Y_i$ 是正的**平移**频率根，三者强对易。$b_e$ 在锥上等于 $(e\cdot\xi)^2$，在真实动量上为 $e_1'^2 b+e_2'^2 a+e_1'e_2' k$，这里 $e=(e_1',e_2')$。令 $Y=(Y_i)$。

对于任一 $f\in C_c^\infty(\mathbb R)$，
$$
 \boxed{\quad
     f(L)\text{ 可在算子范数中用关于 }Y
            \text{ 有限传播的有界算子逼近。}
       \quad}                                                       \tag{1}
$$
有限传播指在两块 $Y$ 联合谱集的 $\ell^\infty$ 距离超过某个有限常数时矩阵块为零。

先取一根轴，$C(t)=\cos(tY_i)$。关于 $L$ 的传播宽度至多 $|t|/2$，由逐向传播和[旋量稿 (4)](spinor.md)的逐阶乘法，对 $Z$ 也成立。只须用低谱送到稍大的低谱及其伴随。因而
$$
                 \|[C(t),f(L)]\|\le C_f |t|.
$$
例如按宽 $|t|$ 的区间将 $L$ 分成格，$C(t)$ 只有三道，$f(L)$ 于每格换为中心值的算子误差至多 $\|f'\|_\infty|t|$，相邻中心值之差同阶。

取实偶非负 Schwartz 概率密度 $m$ 使 $\widehat m$ 非负紧支，例为偶非负光滑紧支窗的逆变换取平方再归一。令 $m_H(t)=H m(Ht)$，置
$$
       \mathcal D_{i,H}(A)=
       \left(\int C(t)A C(t) m_H(t)\,dt\right)
                          \left(\int C(t)^2m_H(t)\,dt\right)^{-1}.
$$
第二个括号内至少是 $1/2$。故此映射范数至多二，且
$\|\mathcal D_{i,H}(f(L))-f(L)\|\le C_f'/H$。在第 $i$ 坐标两槽的谱值 $x,y\ge0$ 上，第一积分乘上的核是
$(\widehat m((x-y)/H)+\widehat m((x+y)/H))/2$，Fourier 核此处用 $e^{-itx}$。因此 $|x-y|>C H$ 时严格为零。可先对有界谱矩形作 Riemann 分片及强极限，再去有界截断。这一操作保持其余各轴已经取得的零块，因为所有 $Y_i$ 强对易。三次复合对 $f(L)$ 的误差仍为 $O_f(1/H)$，且有联合有限传播。后者可把联合谱集分成足够小的方块验证。这就证明 (1)，并没有先对 $e^{itY_i}$ 假设有限传播。

## 压到频格

令 $\mathcal G$ 为一份固定满秩格子，去原点。置
$$
        y_\ell=(|e_i\cdot\ell|)_{i=1}^3,\qquad
        d_\pm(j,\ell)=\min(|j-\ell|,|j+\ell|).
$$
有 $\|y_j-y_\ell\|_\infty\asymp d_\pm(j,\ell)$。一向由三角不等式。另一向先以平方差控制 $jj^t-\ell\ell^t$ 的全部矩阵元，代价不超过 $C(|j|+|\ell|)\|y_j-y_\ell\|_\infty$。该矩阵是 $(j-\ell)(j+\ell)^t$ 的对称部分，Frobenius 范数至少是 $|j-\ell|\,|j+\ell|/\sqrt2$。

令 $A:\ell^2(\mathcal G)\to\mathcal L$ 的列为[频格 (3)](packet.md)中的
$A_\ell=|\ell|^{-\delta} Z_\ell(\Gamma)$，这里 $Z_\ell(\Gamma)$ 指单格合成波，与投影 $Z_l$ 分开。窗口固定，按 $\ell$ 的方向一起转。可对有限个小格置零。则
$$
 \boxed{\quad
     A^* f(L) A
        \text{ 是 }d_\pm\text{ 有限带矩阵的算子范数极限。}
    \quad}                                                         \tag{2}
$$
亦可取 $A$ 为此类算子的任意有限和或算子范数极限。

具体地，在 $\ell$ 本身的标架内写 $a,b,k$，$N=|\ell|$。由 $|k|\le2\sqrt{ab}$，任一方向 $(c,s)$ 满足
$$
    \left|\sqrt{c^2 b+s^2a+cs k}-|c|\sqrt b\right|
                                     \le |s|\sqrt a .
$$
因此 $\|Y-y_\ell\|_\infty\le\sqrt a+|\sqrt b-N|$。按[频格 (5) 首行](packet.md#允许所有中心的平方和)的单项证明，
$$
           \sup_\ell\|(1+\|Y-y_\ell\|_\infty)^2 A_\ell\|<\infty .
$$
对每列只留 $\|Y-y_\ell\|_\infty\le H$，所得 $A^{(H)}$ 在算子范数逼近 $A$。确实每点的倒四次尾和至多 $C H^{-2}$，因为半径 $R\ge1$ 内的 $y_\ell$ 数不超过 $C R^2$，然后对格点作 Cauchy。用 (1) 的有限传播算子代替 $f(L)$，左右夹 $A^{(H)}$，即得 (2)。

## 紧误差的检验

设矩阵 $K$ 是 $d_\pm$ 有限带的算子范数极限。则
$$
 \boxed{\quad
 K\text{ 紧}\quad\Longleftrightarrow\quad
       K_{j,\ell}\longrightarrow0\quad
        (|\ell|\to\infty,\ d_\pm(j,\ell)\le C)
                          \quad\text{对每个固定 }C .
       \quad}                                                       \tag{3}
$$
必要性直接。充分性用矩阵逐项乘子
$$
                   \prod_{i=1}^3(1-|y_j^i-y_\ell^i|/H)_+ .
$$
它是单位向量的 Gram 核，用三维边长 $H$ 的方块平移指标归一即可。故乘子在有界算子上为收缩，像有有限带。对每份固定有限带矩阵，因每行每列非零项数一致有界且乘子在带中一致趋一，所得矩阵按算子范数趋回。由逼近，对 $K$ 也如此。每次截带后由条目消失和相同的行列上盖得到紧算子，故 $K$ 紧。这里不能只凭逐格差极限就删去无限多条带。

[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
