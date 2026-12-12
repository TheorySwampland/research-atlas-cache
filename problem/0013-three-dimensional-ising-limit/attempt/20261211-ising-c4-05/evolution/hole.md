# 逆质量波的穿孔真面检验

**ising-05，条件证明。** 采用[有限余项 (1)–(3)](defect.md)、[标量判据 (1)–(8)](scalar.md)、t16v 的[局域坐标 (1)–(6)](../../20261211-tangent-uniqueness/harnack/rotation/coordinate.md)、[带位置梯度 (2)–(8)](../../20261211-tangent-uniqueness/harnack/rotation/span.md)、[片迹强逼近 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)及其候选输入。下文给**一类仅读小片外部的测试系数**，可以在逆质量波与小片分离时检测全部余项。没有取得实际切线上的消失。

## 一枚局部函数

固定一条切线，取参考 $H_0$、$\mu(d\xi,dy)=\pi_X(d\xi)M_\xi(dy)$，$D$ 表真实面闭梯度，$D_X(p)$ 专指余项乘子。对紧支光滑面窗 $g$，由[标量稿 (7) 后](scalar.md)的等距识别，任一离 $g$ 正距的开集 $O$ 上有
$$
             D q_h(g)\big|_O
                    \longrightarrow B_g\big|_O\quad\text{于 }L^2(\mu),
                    \qquad B_g=\mathcal D_X g .                    \tag{1}
$$
误差至多 $C\sqrt h\|\nabla_P g\|_2$。这里在固定紧片的梯度空间与位置纤维空间之间使用同一等距识别。

取闭方片 $K\subset O$，以半宽 $l/3$ 的方片覆盖网格取所有碰到 $K$ 的中心 $o_j$，记 $D_s^j=o_j+[-s,s]^2$，$l$ 小到 $D_{100l}^j\subset O$。用局域坐标稿的
$$
       H_j=H_{o_j,l},\qquad
       V_j=\frac1l\int_{9l}^{10l} E[H_j\mid \xi_{D_s^j}]\,ds,\qquad
       w_j=\Gamma_\xi(H_j,H_0).
$$
$V_j$ 只读 $D_{10l}^j$，有界，法向型有限。给出 $D_{20l}^j$ 外的全部记录记作 $\mathcal F_j$，写 $\bar w_j=E[w_j\mid\mathcal F_j]$。有
$$
         c_K w_j\le\bar w_j\le C_K w_j .                             \tag{2}
$$
确实[带位置梯度 (5)](../../20261211-tangent-uniqueness/harnack/rotation/span.md)将格上的 $w_j$ 逐图样夹在一枚仅读 $D_{100l}^j$ 外的正函数的固定两倍数之间。因此给定所述外记录前后可比；固定 $l$ 传到真面时，先用整面强逼近传 $w_j$，再用片迹强逼近传 $\bar w_j$。强逼近的随机变量再投影时，可先用连续面柱在二次空间逼近，条件期望压缩给出此推广。

## 判据和费用

定义
$$
 \begin{aligned}
  Y_j(g)&=\lim_{h\downarrow0}
             E\left[\int D_y V_j D_y q_h(g)M(dy)\,\middle|\,\mathcal F_j\right],
       \\
  N_l(g,K)&=\sum_j E[\bar w_j\, |Y_j(g)|].
 \end{aligned}
$$
极限在 $L^1(\pi_X)$ 中存在。$D_y V_j$ 在 $D_{10l}^j$ 外为零，由局域坐标稿 (2)，故直接用 (1)。在取条件期望前，固定 $h$ 时括号中的能量可按
$$
   \lim_{s\downarrow0}\frac1{2s}
         E[a(\xi)(V_j(\xi_s)-V_j(\xi))(q_h(g)(\xi_s)-q_h(g)(\xi))]
$$
与任何有界 $\mathcal F_j$ 读数 $a$ 配对，见带位置梯度稿 (2)。时间次序是先 $s$ 后 $h$，再送 $l$。记 $K_{+r}$ 为 $K$ 的 $r$ 邻域。有
$$
 \boxed{\quad
  c_K\int_{\xi\times K}|B_g|\,d\mu
        \le\liminf_{l\downarrow0}N_l(g,K)
        \le\limsup_{l\downarrow0}N_l(g,K)
        \le C_K\|B_g\|_{L^2(\mu|_{\xi\times K})}.
       \quad}                                                       \tag{3}
$$
特别在 $N_l$ 中将 (1) 的极限换成高度 $h$ 的读数时，误差仍至多 $C_K\sqrt h\,\|\nabla_P g\|_2$，不付片数的额外幂。

证明。令 $Z_l=\sum_j\bar w_j D V_j$。由 (2) 和带位置梯度稿 (4)、(8) 有
$$
        Z_l\ge c_K\mathbf1_K,\qquad
        \operatorname{supp}_y Z_l\subset K_{+30l},\qquad
                                     \|Z_l\|_{L^2(\mu)}\le C_K .
$$
上盖由条件 Jensen 后与 $Z_l$ 配对，$K_{+30l}$ 递减给极限，有限高度误差同理。

下盖可取任一实现下极限的序列，抽弱极限 $Z_l\rightharpoonup Z$，仍有上述正下盖。对任一 $|a(y,\xi)|\le1$，先限于有限个光滑位置坐标和有界正高度紧支预测构成的有界光滑函数。对第 $j$ 片，把位置坐标取 $o_j$ 的值，并将每个预测所给的底面改成 $D_{20l}^j$ 外的记录，记为 $a_j$。它为 $\mathcal F_j$ 函数，保持上盖。在对应的 $D_{10l}^j$ 上，$|a-a_j|\le C_a l^\alpha$，由[链式稿 (6)](../energy/chain.md)或严格壁臂的挖孔估计，必要时缩小 $\alpha>0$。$\mu$ 的面记录边际绝对连续于 $\pi_X$，故可用同一上盖。于是
$$
   N_l(g,K)\ge \sum_j E[\bar w_j a_j Y_j(g)]
                     =\int a B_g Z_l\,d\mu+o(1)
            \longrightarrow \int a B_g Z\,d\mu
$$
其中末端极限作用于右边。此类 $a$ 生成全部联合资料，因为正高度预测在面二次空间稠密；对有限测度 $|B_g Z|\mu$ 用有界逼近取上确界，即得 $\int |B_g|Z\,d\mu$，证明 (3)。

## 零值与剩余障碍

若对每份分离的 $g,K$，$\liminf_{l\downarrow0}N_l(g,K)=0$，则 $B_g$ 在 $g$ 支撑外为零。回到水平平移标架，$\mathcal D_X$ 的卷积核只支在原点。具体可取趋于原点质量的光滑逼近，像在分布意义收敛至乘子 $D_X(-p)$ 的逆变换，支撑收缩到零。配任意纤维向量后，点支撑分布的 Fourier 像是多项式。然而 $D_X(p)$ 连续且至多 $C\sqrt{|p|}$，这样的多项式只能恒零。故 $D_X=0$，由标量判据得尺度律；反向由无迹立即成立。

这里外权允许使用距 $V_j$ 至少 $10l$ 的全部记录，包括 $g$ 支撑处。只给一张在直线上严格分开 $g$ 和外权的半平面，无法应用 (3) 的下盖。所缺的是控制给定这份穿孔面后的**有号混合能量**。对 $V_j$ 的无条件配对，03 [初值 (7)](../../20261211-ising-c4-03-even-channel/wave.md)已给零，但它不控制这里绝对值在外权取均值之前的次序。
