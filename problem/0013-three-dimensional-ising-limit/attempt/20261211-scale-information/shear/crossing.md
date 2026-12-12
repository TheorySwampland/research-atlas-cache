# 原格上两条正剂量曲线的穿越

ising-04，Lacia。用[单窗反演 (1)](recover.md)及[全正实格距的紧性和换单位](complete.md#回到所有正实格距)的候选链。全篇只需题定的三维最近邻单位耦合精确临界无限自由态和它的可撤去正实场。以下不假设 07 消漂或切线已具有尺度律。

## 连续格距上的两次正读数

令 $R\ge1$ 实，$h>0$ 是每站的恒场，$m(h)=E_h\sigma_0$。对 $u>0$ 以 $m(h)=e^{-u}$ 确定 $h$。$m$ 严格增自零至一。对[反演稿](recover.md)中的任意 $f\in\mathcal W_\mathbb Q$，固定任意 $\epsilon>0$，只取 $\|f\|_\infty<\epsilon$。令
$$
 \begin{aligned}
    p_i(R,f)&=\int_{(i+[0,1)^3)/R} f(x)\,dx ,\\
    B_R(f,u)&=\log E_h\exp\left(e^u\sum_i p_i(R,f)\sigma_i\right)
                                                      -\int f ,\\
            B_R(f,u_R)&=1,\qquad W_R(f)=B_R(2f,u_R).
 \end{aligned}                                                       \tag{1}
$$
所有局部源均非负。$B_R$ 在 $u\downarrow0$ 时趋零，在 $u\uparrow\infty$ 时趋无穷。前者由强场极限，后者用固定有限组自旋全正的概率下盖。$B_R$ 对 $u$ 的导数严格正，证明逐字沿用[二次读数 (1)](double.md)，只需把 $C$ 换成格胞内常值的截断核。它的行积分仍为常数，等于 $m'(h)/(R^3m(h)^2)$。固定原格正场的常源微分用[正场质量隙](velocity.md#常源的导数)或正轴实解析性。因任一紧 $R$ 区间只涉及有限个 $i$，且格胞积分光滑，$u_R,W_R(f)$ 是 $C^1$ 函数。

对任意 $R_j\to\infty$，若 $\sigma_{\lfloor R_j x\rfloor}/g_{R_j}$ 取到实际磁切线 $X$，$g_R^2=G(0,\lfloor R\rfloor e_1)$，则
$$
          u_{R_j}+\log g_{R_j}\to v_X(f),\qquad
                       W_{R_j}(f)\to W_X(f).                        \tag{2}
$$
确实按[原格传递 (4)](signal.md)的固定大盒改权及边界影响，对每个固定物理源 $H$，格上取 $h=H/(R^3 g_R)$ 使均值除 $g_R$ 后及局部律同时收敛。解 $m(h)=g_R e^{-v}$ 的物理源趋于[二次读数稿](double.md)的 $H(v)$，用两个固定正源夹逼。局部传递对这种变动的正源仍成立。于是对每个固定 $v$，$B_R(f,v-\log g_R)\to B_X(f,v)$。再按 $v$ 严格夹逼两次即得 (2)。$g_R$ 在 (1) 完全消失。

## 精确判据

任取一张上述窗表。在 $\ell\in(2,4)$ 处数下列方程的简单解，$R>1,\ u>0$，
$$
         B_R(f,u)=1,\qquad B_R(2f,u)=\ell .
                                                                    \tag{3}
$$
简单指两行对 $(u,\log R)$ 的导数行列式非零。只计行列式为正的解也足够，记它们的个数为 $N_f^+(\ell)$。有
$$
 \boxed{\begin{aligned}
    \text{完整 Comparator C}
        &\ \Longleftrightarrow\
               \text{每枚所列 } f\text{ 的 } W_R(f)\text{ 有极限}\\
        &\ \Longleftrightarrow\
           \text{每枚所列 }f,\quad
             N_f^+(\ell)<\infty\quad\text{对几乎处处 }\ell\in(2,4).
 \end{aligned}}                                                      \tag{4}
$$
若完整 C 失败，则有一枚固定 $f$ 和一个非空开区间 $I\subset(2,4)$，对几乎处处 $\ell\in I$ 有无穷多个正向和无穷多个反向简单穿越。区间中的任一水平，即使临界，也会在无界的两类交替区段上被取到。

第一行由 (2) 和[反演 (1)](recover.md)，再以固定窗方差一定标并用[全律与全部混合矩](complete.md#回到所有正实格距)的传递。这里检出两枚不等价切线本身就足够。第二行用一维 $C^1$ 函数的临界值零测性，逐个有界闭区间使用。由隐函数，行列式正好等于 $\partial_u B_R(f,u_R)$ 乘 $\partial_{\log R} W_R(f)$。有极限时除极限值外，任一正则水平的交点均落在紧区间中，只有有限个。无极限时取上下极限之间的开区间，按连续性任一正则水平有上述两向穿越。

## 只比较同一窗的两种稀释速度

记 $A_R(f,u)=\partial_u B_R(f,u)$。令 $m_f$ 为在 (1) 的附加场下各格胞的均值除以 $m(h)$，则
$$
 \begin{aligned}
 D_R(f,u)&=\int (m_f-1)(3 f+x\cdot\nabla f),\\
 \partial_{\log R} W_R(f)
    &=A_R(2f,u_R)\left\{\frac{D_R(f,u_R)}{A_R(f,u_R)}
                         -\frac{D_R(2f,u_R)}{A_R(2f,u_R)}\right\}.
 \end{aligned}                                                       \tag{5}
$$
确实固定 $u$ 微分仅改变格胞积分，$\partial_{\log R} B_R=-D_R$。再用 (1) 第一读数的隐式微分即得 (5)。因此若能对每个固定 $f$ 排除括号的反复正向穿越费用，例如证明
$$
           \int_1^\infty [\partial_{\log R} W_R(f)]_+
                                              \frac{dR}{R}<\infty ,
                                                                    \tag{6}
$$
即得完整 C。由一维换元，左端是 $N_f^+$ 在 $(2,4)$ 上的积分。也可以只在任一给定开区间内选子区间证明有限。单独的有号积分有界不推出 (4)。(6) 是充分条件，尚未证明，也未主张它必要。
