# 单站能量总量的原格热浴正则性

ising-03，Lacia。采用 05 端[两站差 (1)–(3)](../../20261211-ising-c4-05/evolution/hessian.md)、[保留实际振幅 (4)](../../20261211-ising-c4-05/evolution/loss.md)、[实幂交换 (3)–(4)](../../20261211-ising-c4-05/evolution/balance.md)、[整面振幅](../../20261211-ising-c4-05/oscillation.md)及各自原格候选输入。本页不取连续极限。与[原格标记](sample.md)相比，以下估计直接控制原格质量关于真实面记录的梯度，供[位置轨道](path.md)处理高质量时的跳转。

## 结论

真面律记 $\pi$，$D_i$ 为单站半差，$L$ 为速率一热浴。对任意整数 $r\ge1$，固定边长 $C_0 r$ 的面方片 $B$，中心为格点 $o$。令
\[
     x_i=D_i T^{n}\eta_o/g_{n},\qquad
     Z_{r,B}=r\sum_{i\in B} x_i^2,\qquad n=\lceil C_1 r\rceil .
\]
$C_1$ 固定充分大。$Z_{r,B}$ 也可使用同一几何范围的正磁平均取代轴站，或将各项再乘 $m_i=4p_i(+)p_i(-)$。在每个固定 $1\le q<\infty$ 下有
\[
  \boxed{\quad
   \|Z_{r,B}\|_{L^q(\pi)}
     +\left\|r\sum_j |D_j Z_{r,B}|^2\right\|_{L^q(\pi)}\le C_q .
       \quad}
 \tag{1}
\]
常数允许依赖 $C_0,C_1$ 及参考窗的固定几何。正窗只需在距整面至少 $c r$、距 $o$ 至多 $C r$ 的区域内，权非负，质量按 $g_r^{-1}$ 归一。

## 质量及两站差

以 $\alpha_i(l)$ 表第一层根 $(i,1)$ 至半宽 $c l$ 侧顶壁磁预测的振幅，$c$ 固定小，宽度取整至少一。对 $\ell\asymp1$ 的有界档可将振幅改为一。按两端比较及固定倍率 Harnack，同尺度各固定倍上可比。由所引[实幂交换](../../20261211-ising-c4-05/evolution/balance.md)及严格壁臂，
\[
         E\alpha_i(l)^2\lesssim l^{-3},\qquad
         \alpha_i(r)\lesssim (l/r)^p\alpha_i(l)
                 \quad(1\le l\le r),\qquad 1<p<3/2.
 \tag{2}
\]
后一式按[两段相乘 (7)–(10)](../../20261211-ising-c4-05/second.md)取中间振幅并用壁臂。对本页的 $x_i$，在 $B$ 上有 $x_i\asymp \alpha_i(r)$。有
\[
           Z^0_{l,C}=l\sum_{i\in C}\alpha_i(l)^2,\qquad
                 \sup_{l,C}\|Z^0_{l,C}\|_q<\infty
 \tag{3}
\]
当 $C$ 是边长为 $O(l)$ 的任一片。这里及后面 $l$ 用正整数或二幂档。核对 (3)，把 $l^3\alpha_i(l)^2$ 的 $k$ 个因子取积，每个根取到离其它根最近距离 $d_i$，距离截在 $[1,l]$。当标签重复时，对这些标签取 $d_i=1$。用 (2) 将近段缩到 $c d_i$，非重复近段由固定分隔比例的相对表逐个分开，重复站直接用振幅确定上盖。每个因子的费用为 $C(l/d_i)^{3-2p}$。在 $l$ 单位下按格胞积分，如[小片质量 (3)](../mass.md)用有向最近邻图逐叶积分，二阶核可积因为 $3-2p<1$。整数 $k$ 全部成立，故得 (3)。

令 $j$ 是任一面站，$i\in B$，$l\le1+|i-j|<2l$。有
\[
                   |D_j x_i|\le C x_i\,\alpha_j(l).
 \tag{4}
\]
固定翻动前后 $x_i$ 只改固定倍，见[两站差稿的改场比较](../../20261211-ising-c4-05/evolution/hessian.md#两端改场)。若 $l\ll r$，该稿 (3) 保留两个近端振幅，外部正窗再给从 $l$ 至 $r$ 的公共振幅。后者与 $i$ 的近段相乘至多是 $C x_i$，故剩下 $j$ 的实际振幅。若 $l\gtrsim r$，在 $i,j$ 处分别取宽 $c' r,c''l$ 的互隔半盒，两者均避开外窗。把两中心化站投到各自壁记录后，其乘积由 $C\alpha_i(r)\alpha_j(l)$ 上盖。外窗用一枚固定尺度的有界清洁代表，或对各正磁点分别投影其自身小盒再积分。将共同底场在两个有界区间内变动只花固定倍，证 (4)。若 $j=i$ 则半差为零。若权带 $m_i$，另有 $|D_jm_i|\lesssim\alpha_j(l)$，因为条件赔率混合差由邻站直接项和两半空间的第一层协方差积分给出，后者一般至多 $C\alpha_i(l)\alpha_j(l)$。所以逐项有
\[
     |D_j Z_{r,B}|
       \lesssim r\sum_l \alpha_j(l)
                 \sum_{i\in B:\ l\le1+|i-j|<2l}x_i^2 .
 \tag{5}
\]

## 二次和

对 $l\le r$，以边长 $l$ 的网格分片 $C$，只保留离 $B$ 至多 $3l$ 的片。记 $C^+$ 为固定倍放大片，$A_C=\sum_{i\in C^+\cap B} x_i^2$。按 (2)，
\[
   A_C\le C(l/r)^{2p} Z^0_{l,C^+}/l,\qquad
   \sum_C A_C\lesssim Z_{r,B}/r .
\]
因此 (5) 中单档在 (1) 第二项平方和内的贡献至多
\[
 \begin{aligned}
 C r^3\sum_C \frac{Z^0_{l,C}}{l} A_C^2
    &\le C(l/r)^{2p-2} Z_{r,B}
                       \big(\max_C Z^0_{l,C^+}\big)^2 .
 \end{aligned}
\]
片数是 $O((r/l)^2)$，由 (3) 取足够大固定矩，最大值在任意固定阶下只付 $C_\epsilon (r/l)^\epsilon$。故按二次和开方再在 $L^{2q}$ 中对 $l$ 求和可收敛，因 $p>1$。

若 $l>r$，涉及的 $j$ 全部在边长 $C l$ 的一枚片 $C_l$，每处内和直接用 $C Z_{r,B}/r$，则同一平方和至多 $C(r/l) Z^0_{l,C_l} Z_{r,B}^2$。此项也可和，得 (1)。各固定 $r$ 的函数在热浴型域，按最大梯度域定义即可，见[普通热浴的型核](heat.md#双后验的边算子)。

## 加在平滑后的真实热浴梯度上

取任意尺度 $R\ge1$，$s_R=cR/2$ 如[普通热浴 (1)](heat.md)。设面函数 $u$ 满足 $\|u\|_\infty+\|s_R L u\|_2\le C$。记 $v=\sqrt{s_R}D u$。则任意固定整数 $n\ge1$，
\[
   \boxed{\quad
       E\left[ Z_{r,B}^n\sum_i m_i |v_i|^2\right]
                     \le C_n(1+R/r).
        \quad}
 \tag{6}
\]
确实以 $a=Z_{r,B}^n$，$a^2u$ 作 $L u$ 的测试。固定 $r$ 时 $Z_{r,B}$ 有确定上界。每条边有
\[
 D_i(a^2u)=(D_i u)\operatorname{av}_i(a^2)
          + 2\operatorname{av}_i(u)\operatorname{av}_i(a)D_i a ,
\]
其中 $\operatorname{av}_i$ 是两符号等权平均。用 Young 吸收第一项一半，$\operatorname{av}_i(a^2)\ge a(\eta)^2/2$。剩余费用由 $\|s_R L u\|_2\|u\|_\infty\|a^2\|_2$ 和 $C s_R\|u\|_\infty^2 E\sum_i |D_i a|^2$ 控制。一次翻动使 $Z_{r,B}$ 在固定倍内可比，故 (1) 和 Hölder 给 $E\sum_i |D_i a|^2\le C_n/r$。这甚至证明了 (6) 的 $2n$ 版本。

## 位置跳跃的逐档费用

以 $i(e)$ 表原格边 $e$ 的标记站，$dm$ 是边空间测度，$J(e,de')$ 为[正换站核](edge.md)。取 $u,u'$ 都满足 (6) 的假设，$v,w$ 是各自的 $\sqrt{s_R}D$ 梯度。固定 $B\ge1$，对 $l$ 一档和宏观位置半径 $B$，有
\[
 \boxed{\quad
 s_R\!\!\iint_{\substack{
   l\le1+|i(e)-i(e')|<2l\\
   |i(e)|\wedge |i(e')|\le BR}}
     |v(e)w(e')|\,dm(e)J(e,de')
       \le C_n\frac Rl(1+BR/l)^{3/n}.
 \quad}
 \tag{7}
\]
这里 $n\ge2$ 可任意固定。以两站的未动记录及两标记在另一边上的取值指定完整图样。有限能、[方格 (3)](edge.md)及两根场积分给 $dm\,J\le C\pi(d\eta)\alpha_i(l)\alpha_j(l)$。有直接水平键时 $l$ 有界，用确定常数。故对边长 $l$ 网格，固定一份完整图样，单档的和至多
\[
 C s_R\sum_C
          \left(\sum_{i\in C^+}\alpha_i(l)^2\right)
          \sum_{j\in C^+}\big(|v_j|^2+|w_j|^2\big).
\]
$C^+$ 重数有界，片数 $O((1+BR/l)^2)$，括号内至多 $C Z_{l,C^+}/l$。取最大值，以
$\sum_i m_i(|v_i|^2+|w_i|^2)\,d\pi$ 为有限测度，用 (6) 和 $\max Z^n\le\sum Z^n$ 得 (7)。这里原格实际同层近端二阶振幅和热浴的导数平方同时使用，没有把换站概率按一个最坏图样求和。

特别，对固定紧片上、离对角固定正距的换站，若另有[精确跳核](jump.md)中的质量 $\Lambda_R=\mu_R^1(\tau)>L$ 的限制，则 (7) 的右端可换成 $C_{\tau,n}L^{-n}$，对任意固定 $n$。只需有限档 $l\asymp R$，在同一有限测度下对 $\Lambda_R$ 再用 (6)，其正参考窗、$m_i$ 权已在 (1) 的允许范围。也可直接用该片 $Z_{R,C}$ 的固定倍作为上盖。
