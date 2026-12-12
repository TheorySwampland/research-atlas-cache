# 平均后验协方差的对数行列式响应

沿用[分数阶能量](energy.md)的模型和候选前提。$B_t(v)=E C_t(x,x+v)$ 是普通平均后的协方差，$V_t(v)=H C_t(x,x+v)$ 是有号值，$K(v)=|v|^{p-3}$。$p,k_p,I_p,dk_*$ 与该文相同。本文只在给定的真报告 $W+\sqrt t X$ 上计算这些核。额外参数 $s$ 是第二路高斯通道的精度，见[副本解释](replica.md)。

## 结论

对 $s,t>0$，下式中的积分绝对收敛。存在一个与 $s,t$ 无关的实数 $\gamma$，使

$$
 \boxed{\begin{aligned}
 \mathcal T_t(s)
   &:=-\frac12\int_{\mathbb R^3}
          \frac{s\widehat V_t(k)}{1+s\widehat B_t(k)}\,dk_*\\
   &= \frac{2\pi c_H}{p I_p k_p}\log(s/t)+\gamma+o(1)
                 \qquad (s/t\to\infty).
 \end{aligned}} \tag{1}
$$

因此 $\mathcal T_1(s)$ 在 $s\ge1$ 上有界等价于 $c_H=0$。只须沿一列 $s\to\infty$ 有 $\mathcal T_1(s)=o(\log s)$ 也足够。这里尚缺这一上界。

## 普通平均核

先取 $t=1$，记 $b=\widehat B_1$、$q=\widehat K=k_p|k|^{-p}$。有

$$
 \begin{aligned}
   &0<b(k)\le q(k)\quad(k\ne0),\qquad
      b(k)\ge c(1+|k|)^{-p}\quad(k\in\mathbb R^3),\\
   &q-b\in L^1(\mathbb R^3).
 \end{aligned} \tag{2}
$$

[后验核 (3)–(4)](../information/kernel.md) 给出局部极限，且 $0\le B_1\le K$，在无穷远任意幂衰减。由全方差公式，$K-B_1$ 是后验均值的协方差。其为有界连续核，因局部有界二次矩与空间二次平移连续性，亦可如[近点稿](../information/cusp.md)对平移中心取平均。尤其 $B_1$ 在原点附近至少为 $K-O(1)$，故 $b(0)>0$。方差非负给 $b\ge0$ 及 $q-b\ge0$，在穿孔空间用连续性。将后者对 $e^{-\epsilon|k|^2}$ 积分，对应有界连续核在零点的高斯磨光，令 $\epsilon\downarrow0$ 即得可积性。

取小 $\rho>0$ 使 $|k|\le\rho$ 时 $b(k)\ge c_0$。报告精度增加时，任一固定光滑紧支测试的平均条件方差非增，在任意有限观测盒成立，按极限仍成立。因此 $\widehat B_1(k)\ge\widehat B_u(k)$ 对 $u\ge1$ 处处成立。由齐次性，
$\widehat B_u(k)=u^{-1}b(u^{-1/p}k)$。在 $|k|\ge\rho$ 取 $u=(|k|/\rho)^p$ 即得 (2)。此处只需正下界，无须零动量的严格上界。类似估计可见 t15h 的[精度积分 (7)](../../20261211-scale-information/fisher/precision.md)。

## 有号核的高频余项

写 $V=V_1$。对任意 $0\le d<2$ 有

$$
  \boxed{\displaystyle
    \widehat V(k)
      =-\frac{(2\pi)^3 c_H}{I_p}
                       {\bf1}_{\{|k|\ge1\}}|k|^{-3-p}+u(k),
       \qquad \int(1+|k|)^d |u(k)|\,dk<\infty .} \tag{3}
$$

这里只对余项给出积分界。二阶连续可微一般不足以直接给出它，下面用局部两因子的乘积结构。

取紧支光滑偶截断 $\chi$，在零点附近恒一。记
$\|A\|_{[d]}=\int(1+|k|)^d|\widehat A(k)|dk$。
先对任意非负整数 $N>p+3$ 有

$$
 \widehat{\chi h}(k)
      =-\frac{(2\pi)^3 c_H}{I_p}|k|^{-3-p}
                         +O_N(|k|^{-N})\qquad(|k|\ge1). \tag{4}
$$

事实上[线性稿](../information/linear.md) 的余弦积分给出穿孔空间内 $\widehat h$ 恰为上式主项。可对支撑避开零的光滑频率测试交换积分，费用以实空间测试的二次绝对矩和一次范数控制。对 $(1-\chi)h$ 作 $N$ 次同轴导数，所得函数可积，选择绝对值最大的频率坐标即得余项。

下证对任意 $R\ge1$ 和固定紧支光滑函数 $\phi$ 有

$$
                  \|\phi(\cdot/R)\,D_1\|_{[2]}
                         \le C_\phi (1+R)^m                         \tag{5}
$$

对某个固定 $m$。令 $J=\chi K$、$A(x)=Y_1(J(x-\cdot))$、$R_L=M_{1,D_L}-A$，这里下标 $L$ 的 $R_L$ 是[单腿稿](../information/residual.md)中的余项，与位移参数 $R$ 不同。由[梯度复核](../audit/curvature.md)，

$$
  D_1=T+2J*h-J*J*h,\qquad
  T(v)=\lim_{L\to\infty}
             H\int\psi(x)R_L(x)R_L(x+v)\,dx ,
$$

其中 $\psi$ 光滑紧支且积分一。对两个卷积项，在所求位移上可将 $h$ 换为 $\chi(\cdot/(cR))h$，$c$ 为固定充分大常数。其 Fourier 变换由 (4) 及伸缩在 $[1]$ 范数下至多多项式增长。因 $\nabla J\in L^1$，卷积一次即可得所需 $[2]$ 界。乘以 $\phi(\cdot/R)$ 的算子范数一致有界，按频域卷积即得。

对 $T$，取 $L_0$ 与 $c' R$ 同阶且充分大，先用 $L=L_0$，再沿二幂相减。将第二因子改为 $\eta(\cdot/R)R_L$，其中 $\eta$ 光滑紧支，在所有可能的 $x+v$ 的缩小 $R$ 倍位置恒一。对每份样本，若 $f,g\in H^1(\mathbb R^3)$ 紧支，则

$$
       \left\|v\mapsto\int f(x)g(x+v)dx\right\|_{[2]}
                           \le C\|f\|_{H^1}\|g\|_{H^1}.
$$

这是 Fourier 变换后的一次 Cauchy。对 $\psi R_L,\eta(\cdot/R) R_L$ 分别使用[单腿稿 (1)](../information/residual.md)，第二个因子的二次范数多付 $O(R^{3/2})$ 的立方覆盖。首项作用 $H$ 后再付 $O_H(L_0^3)$。对两倍相邻盒，将差放在一侧，用[梯度比较 (1)](../audit/curvature.md)，可在同一上界中多乘 $O_j(L^{-j})$，$H$ 费用改为 $O_H(L^3)$。这里梯度比较可统一用于距中心小于 $L/4$ 的任一单位立方，因为该稿的固定小分隔面可平移，保护壳仍能取 $L$ 的固定比例厚度。因而差的费用可和，得 (5)。

现在将 $V-\chi h$ 分割为一个中心光滑截断及半径 $R=2^j$ 的光滑环带。中心部分等于 $-D_1$ 和避开零点的光滑项作光滑截断，由 (5) 有有限 $[2]$ 范数。对每一大环带 $U_R$，由 $V=h-D_1$、(5) 和 $h$ 的齐次性知 $\|U_R\|_{[2]}\le C R^m$，增大 $m$ 仍可。另一方面，由 $V$ 的无穷远任意幂衰减，$\sup|\widehat U_R|\le\|U_R\|_1\le C_N R^{-N}$。取 $M$ 使 $M(2-d)>m+1$，将频率分在 $R^M$ 两侧，得

$$
  \|U_R\|_{[d]}
        \le C_N R^{(3+d)M-N}+C R^{m-(2-d)M}.
$$

取足够大的 $N$，两项均可按二幂求和。合并 (4) 即得 (3)。

## 对数系数

一般 $t$ 有
$\widehat V_t(k)=t^{-1-3/p}\widehat V_1(t^{-1/p}k)$，从而 $\mathcal T_t(s)=\mathcal T_1(s/t)$。固定 $t=1$。由 (2)–(3)，可以在 $\widehat V$ 的余项上用 $1/b\lesssim (1+|k|)^p$ 支配，故这部分有有限极限。对主项，将 $s/(1+s b)$ 替换为 $s/(1+s q)$，差在 $|k|\ge1$ 上至多

$$
      \frac{q-b}{b q}\le C |k|^{2p}(q-b).
$$

乘 $|k|^{-3-p}$ 后由 (2) 可积，故差也有有限极限。剩余积分为

$$
 \frac{2\pi c_H}{I_p}\int_1^\infty
              \frac{s\,r^{-p-1}}{1+s k_p r^{-p}}\,dr
    =\frac{2\pi c_H}{p I_p k_p}\log(1+s k_p).
$$

这给出 (1)。等价地，$\mathcal T_1(s)$ 比对数小时，只能是 $c_H=0$。若仅将 $b$ 换为高斯近似 $q$，对数项将保持不变。
