# 奇偏振的三次下盖

Lacia，ising-c4-07。承接[两行配对](row.md)和[循环消去](eliminate.md)，另用 [07 双槽压力 (1)](../wave/pressure.md#由两槽能量给逐点下界)。在所列候选前提下，**任意伸缩不变概率**上的单剪切系数 $D>0$、位置泄漏 $B$、奇行能量 $\delta=4F(1,0,1)$ 满足
$$
    \boxed{\quad \delta/D\ \ge c(B/D)^3 \quad}                      \tag{1}
$$
其中 $c>0$ 为同一常数。若有有限总剪切谱的伸缩不变有限正测度，归一到概率亦可。证明不使用复点延拓定量或角联络的自伴性。取 $D=1$，$\epsilon=\sqrt\delta$，$B$ 有统一上盖，由 $\nu(1)$ 的二次零点、$Z=\sigma d/\lambda$ 及 $\|d\|\le1$ 可得。以下设 $\epsilon$ 充分小。

## 一端趋零的两种符号

仍取 $x+y+z=1$，令 $x=2(1-z)/3,\ y=(1-z)/3$，先取 $z>0$ 足够小。在[循环稿 (2)](eliminate.md#记号与两份约束)的四个符号 $A,B_x,B_y,B_z$ 中，有
$$
            |B_x|+|B_y|\le C\epsilon/\sqrt z .
                                                                     \tag{2}
$$
确实在 $E_y,L_y,E_x,L_x$ 四行里，用[循环稿 (1)](eliminate.md)减去 $A=-b_* xyz,\ B_x=B_y=B_z=0$ 的贡献。$x,y$ 都在内紧段，右端每行至多 $C\epsilon\sqrt z$。写 $\alpha_i=(1-2i)^2$。按 $A,B_x,B_y,B_z$ 排列，系数矩阵是
$$
  \begin{pmatrix}
       -\alpha_y&\alpha_z&-1&\alpha_x\\
       -(x-z)\alpha_y&-(x+z)\alpha_z&x-z&(x+z)\alpha_x\\
       -\alpha_x&-1&\alpha_z&\alpha_y\\
       -(z-y)\alpha_x&z-y&(z+y)\alpha_z&-(z+y)\alpha_y
  \end{pmatrix}.
$$
$z=0$ 时秩二。直接展开行列式，在 $y=1-x-z$、$x$ 暂固定时首项是
$$
              -128x(x-1)(2x-1)^3 z^2+O(z^3).
$$
沿所选直线即 $256z^2/243+O(z^3)$。伴随矩阵的每项为 $O(z)$，故得到 (2)。这里没有使用 $y$ 趋零时的任何循环误差常数。沿 $x:y$ 为任意固定正且不等的比值亦同。

## 小动量先作偶平均

将 $z$ 置于剖面动量槽，并将两种符号取平均。在 $p,q>0$ 的固定紧段内，置
$$
 \begin{aligned}
   R_z&=z^2\kappa/2-I+G(\cos(zv))\ge0,\\
   T_z(p,q)&=\tfrac12\big[Q(p,z,-q)+Q(p,-z,-q)\big],\\
   K(p,q)&=\langle\Lambda Z_p,\Lambda Z_q\rangle,\qquad
   K_0(p,q)=2\pi_{\rm c}pq/(p+q)^3 .
 \end{aligned}
$$
则
$$
  \boxed{\qquad T_z(p,q)=z^2 K(p,q)/2+O(z^3).\qquad}                \tag{3}
$$
算子不等式用 $1-\cos u\le u^2/2$，各配对可先在正长度紧带作。由 [06 对称式 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/triple.md#结论)，$K(p,p)=\pi_{\rm c}/(4p)$，且
$$
 \langle Z_p,R_z Z_p\rangle
     =\frac{\pi_{\rm c} z^2}{8p}
       -\frac{\pi_{\rm c} p z^2}{2(2p+z)^2}+O(z^4)
     =O(z^3).
$$
误差一致，因 $F(p,\pm z,-p)=F(p,-p,\pm z)$，后一排列的分母 $p^2(2p\pm z)^2$ 离零。该排列的 $Q$ 有一致上盖，取 $Z_{\pm z}=Z-v_{\pm z}$，$\|v_{\pm z}\|\le C\sqrt z$，两份 $Z$ 的配对用二次位置零点，余项用 $\|\nu(\pm p) Z\|$ 及普通范数。相应参照也有上盖。于是由 $R_z$ 的非负性及 Cauchy 即得 (3)。只对单个符号取绝对值会多出本证明不需要的奇矩问题。

再取 $p=x,q=y$，三变量式给
$$
 T_z(x,y)=\frac{\pi_{\rm c} xy z^2}{(x+y)(x+y+z)^2}
          +\tfrac12 z^2\left[(x-y-z)^2 B_y+(x-y+z)^2 B_x\right].
$$
由 (2)–(3)，
$$
      2(x-y)^2 F(x,0,-y)=K(x,y)-K_0(x,y)
                              =O(z+\epsilon/\sqrt z).
                                                                     \tag{4}
$$
另一方面，[双槽压力 (1)](../wave/pressure.md#由两槽能量给逐点下界)在比值二给 (4) 的左边至少 $c_1 B$，$c_1>0$ 固定。具体按该稿取 $s=\log2$，用 $B\le V\le 2B$，下盖中被积分差至少为 $2B\cosh(t/2)(\cosh t-\cosh(t/2))$，在 $0<t<s$ 严格正于 $B>0$，再乘一个固定为正的尺度因子即可。故
$$
                       B\le C(z+\epsilon/\sqrt z).
$$
取 $z=\epsilon^{2/3}$，$\epsilon=0$ 时送 $z\downarrow0$，得到 (1)。

**使用范围。** 这一版不再需要[旧幂下盖](power.md)的 Gevrey 插值或分离长度传播，仍用[统一图稿 (3)–(4)](polar.md#半阶长度谱的缺量)的一元近等距估计。它给的是 $B^3/D^2$，不能直接按无穷总剪切背景取极限。[逐切线版本](fiber.md)和[普通范数稿](local.md)的幂仍分别保留。没有由此证明 $B=0$。
