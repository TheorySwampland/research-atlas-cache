# 一阶调和矩在快速短距端的非局部项

使用[短距自旋二 (1)](shear.md)、[调和首项](../../midpoint/harmonic.md)、[平移 Ward](../../stress/contact.md)、[分离处守恒](../../stress/separated.md)和[点迹短距极限](../limit.md)等候选输入。该项由同一实际切线 $X$ 的全部距离给出。记 $Q$ 为 $X$ 的短距极限，假定 $Q$ 有尺度律，沿用 $\Delta,C_T,K_X,F_r$ 的自旋二稿记号。另置
$$
 b_X(u)=\langle\Theta(0)\Theta(ue_1)\rangle_X,\qquad
 w(u)=u^3\|E_X[\Theta(0)\mid\mathcal E_u]\|_2,\qquad
 \mathcal B_X=\int_0^\infty u^4 b_X(u)\,du .
$$
$w$ 是[外投影](../heat.md)的范数。

## 结论

若
$$
                    \int_0^1 w(u)\,\frac{du}{u^2}<\infty,           \tag{1}
$$
则 $\mathcal B_X<\infty$ 且
$$
       \boxed{\qquad
         \lim_{r\downarrow0}\frac{I_{1,X}(r)}{r^3 K_X(r)}
                            =\frac{\Delta}{4C_T}\,\mathcal B_X .
       \qquad}                                                       \tag{2}
$$
当 $X\ne Q$ 时右边严格正，由[分离迹判据](../../stress/trace.md)。特别，[快速反向支](../level.md)的首能级 $d<2$ 时适用。这包括磁矩稿中可能 $3-d\ge\lambda_1$ 的范围。

另一种情形是快速支 $d=2$。令 $Y$ 是[点迹短距极限](../limit.md)指定的向量，规定 $c_Y$ 满足
$$
   \frac{\langle O_Y(z)Q(-e/2)Q(e/2)\rangle_Q}{K_Q(1)}
      =\frac{c_Y}{|z-e/2|^2|z+e/2|^2}
                    \qquad (|e|=1).
$$
该形式由初级标量的协变性得到，$Q$ 所用磁单位在比值中消去。此时仍有 $\mathcal B_X<\infty$，且
$$
       \boxed{\qquad
          \lim_{r\downarrow0}\frac{I_{1,X}(r)}{r^3 K_X(r)}
             =\frac{\Delta}{4C_T}\,\mathcal B_X
                           -\frac{\pi^3}{8}\,c_Y .
       \qquad}                                                       \tag{3}
$$
(2)–(3) 均不要求原格有纯幂归一化。由此可见，[一阶调和矩非正](average.md)若成立，会直接排除 (1) 中的非常值逃逸。

## 点迹预算与守恒

由[外投影 (1)](../heat.md)，$w(u)/u^3$ 随 $u$ 不增。故 (1) 在 $[r/2,r]$ 上的尾部上盖给 $w(r)=o(r)$。$d=2$ 的情形由[首能级 (2)](../level.md)给 $w(r)\le C r$。下文两者都可用 $w(r)=O(r)$。把两枚点迹分别在半径 $u/8$ 的小壳上条件化，给
$$
            0\le b_X(u)\le C u^{-6} w(u/8)^2 .
$$
与大端的 $C u^{-6}$ 一起即得 $\mathcal B_X<\infty$。

由欧氏不变性，设 $n=x/|x|$，$u=|x|$，写
$$
   \langle T_{ij}(0)\Theta(x)\rangle_X
                         = A(u)\delta_{ij}+B(u)n_i n_j .
$$
取迹及分离处守恒给 $3A+B=b_X$ 和 $A'+B'+2B/u=0$，即
$(u^3 B)'=-u^3 b_X'/2$。用大端的 $O(u^{-6})$ 取积分常数，得到
$$
 B(u)=-\frac12 b_X(u)-\frac{3}{2u^3}\int_u^\infty v^2 b_X(v)\,dv .
$$
特别有绝对收敛的恒等式
$$
 \begin{aligned}
    \int_{\mathbb R^3} x_1x_2\langle T_{12}(0)\Theta(x)\rangle_X\,dx
       &=\frac{4\pi}{15}\int_0^\infty u^4 B(u)\,du\\
       &=-\frac{\pi}{3}\mathcal B_X .
 \end{aligned}                                                       \tag{4}
$$
这里 $\int u^4 B=-(1/2+3/4)\mathcal B_X$，第二项交换次序时用 $\int_0^v u\,du=v^2/2$。

## 调和矩的两份投影

仍记 $O_e(r)=X(-re/2)X(re/2)/K_X(r)$，$e_\pm=(e_1\pm e_2)/\sqrt2$。积分取球截断，定义
$$
  C_0(r)=\int_{\mathbb R^3}\langle\Theta(x)O_{e_+}(r)\rangle_X dx,
  \qquad
  C_2(r)=\int_{\mathbb R^3} x_1 x_2\langle\Theta(x)F_r\rangle_X dx .
$$
$F_r=O_{e_+}(r)-O_{e_-}(r)$，在磁点附近按分离核读。由于
$(x\cdot e_+)^2-(x\cdot e_-)^2=2x_1x_2$，
调和矩中绕 $e_+$ 取平均的正交方向可只取 $e_-$，再用第二坐标反射给
$$
            \frac{I_{1,X}(r)}{K_X(r)}
                    =-\frac{r^2}4 C_0(r)+C_2(r).                    \tag{5}
$$

先给两式中磁点附近及固定比例近端的估计。对每个固定 $M>2$，若 $|x|<Mr$，$v$ 为 $x$ 到距其最近的一个磁点的距离，则
$$
       |\langle\Theta(x)O_e(r)\rangle|
                     \le C_M v^{-3} w(c_M v).                       \tag{6}
$$
确实，$v\asymp r$ 时用三份分离的固定比例壳代表和相对密度上盖，$K_X(r)$ 消去磁单位。$v\ll r$ 时在近磁点与迹处各取半径 $v/8$ 的代表，合并为翻号奇读数。其一次范数至多 $C v^{-3} w(v/8)\sqrt{K_X(v)}$。由[奇通道上盖](../../../20261211-tangent-uniqueness/higher/signed.md)，与远磁点代表配对可另得 $C\sqrt{K_X(r)/K_X(v)}$，后者的范数至多 $C\sqrt{K_X(r)}$。若需统一常数，可再缩小迹代表半径。因而在 (1) 下，这段积分对 $C_0(r)$ 为 $o_M(r)$，对 $C_2(r)$ 为 $o_M(r^3)$。另在 $d=2$ 情形，缩放 $x=rz$ 后用 $w(c_M v)=O_M(v)$，得到去掉相应 $r$ 幂后的共同可积上盖。

对 $|x|=u>4r$，普通[偶混合](../../field/base.md)给
$$
       |\langle\Theta(x)O_e(r)\rangle|
                         \le C u^{-3}w(u/8)(r/u)^{2\alpha},
                                \qquad 2\alpha>1 .
$$
固定倍的过渡段可按 (6) 放入近端。由此在 (1) 下 $C_0(r)=o(r)$。确实除以 $r$ 后，二幂带上有 $C (r/u)^{2\alpha-1} w(u/8)/u$ 上盖，尾部可和，固定倍径项均趋零。$d=2$ 时按[点迹短距极限](../limit.md)取近端极限，再用同一可和尾，得
$$
                  \lim_{r\downarrow0} C_0(r)/r=\pi^3 c_Y .          \tag{7}
$$
积分常数在末节计算。用到的点状磁腿版本可按[磁矩一次项](../variation.md#取首项)一节的小壳与分离点导数估计处理。

## 扣除自旋二首项后积分

对 $M$ 足够大，$Mr<u\le r_0$，在[自旋二 (1)](shear.md)取 $R=u/2$，与 $x$ 处的迹代表配对。把
$$
    \langle\Theta(x)F_r\rangle_X
       \quad\text{替换为}\quad
                c_* r^3\langle\Theta(x)T_{12}(0)\rangle_X .
$$
在 $C_2(r)/r^3$ 中每个二幂带的误差至多
$$
       C\, \frac{w(u/8)}{u}
                    [\varepsilon(r)+(r/u)^\gamma] .                \tag{8}
$$
这里只对一个带中与 $u$ 同阶的半径使用统一上盖，可将 $u/8$ 再缩小为 $u/16$。$u\ge r_0$ 的总误差趋零。在 $r_0/4$ 处停下投影后，该处的余项是双镜奇、翻号偶的小球读数，二次范数为 $o(r^3)$。对足够远的迹用[单镜奇界](../../fold/vector.md)，再得 $C(r_0/u)^{1+2\alpha}$，与体积、二次权及 $u^{-3}$ 合并后可和。固定比例的过渡段只用二次范数即可。

在 (1) 下，(8) 的二幂带和趋零，因为 $\sum_{u\le r_0}w(u/8)/u<\infty$，由 $w(u)/u^3$ 单调及 (1)。结合近端 (6) 和 (4)，得 $C_2(r)/r^3\to \Delta\mathcal B_X/(4C_T)$，从而有 (2)。

对 $d=2$，(8) 中乘 $\varepsilon(r)$ 的部分应避免对所有二幂带使用统一 $w(u)=O(u)$ 后直接求和。实际误差由[自旋二稿末段](shear.md#沿半径重复消去)拆成两份。一份是与 $u$ 无关的
$(C_{J(r)}(r)-c_*)r^3 T_{12}(0)$，其整个积分由 (4) 的绝对收敛控制，趋于零。其余只含 $(r/u)^\gamma$，带和至多 $C M^{-\gamma}$。再用近端的可积上盖和短距极限，先送 $r\to0$，再送 $M\to\infty$。故除 (4) 给出的非局部项外，$C_2(r)/r^3$ 还有 $Q$ 中的整个二次调和权积分，其值为 $\pi^3 c_Y/8$。配合 (7) 与 (5) 即得 (3)。

## 自旋二的局部积分

用轴 $e$ 及任意正交单位向量 $n$。取 $H(z)=1$ 或 $H(z)=(z\cdot e)^2-(z\cdot n)^2$。对 $d=2$ 的两分母用一次参数积分，得
$$
 \lim_{R\to\infty}\int_{|z|<R}
         \frac{H(z)\,dz}{|z-e/2|^2|z+e/2|^2}
       = \pi^2\int_0^1
          \frac{H((v-1/2)e)}{\sqrt{v(1-v)}}\,dv .
$$
分母合并后为 $(|z-(v-1/2)e|^2+v(1-v))^2$。在新中心作球平均，调和性保留中心值。改球心造成的误差对 $v$ 一致趋零。确实移动球心时求导，边界面元乘最大二次分子再除四次分母至多常数，首项在球面乘法向分量后为奇，余项 $O(R^{-1})$。径向积分为 $\pi^2/\sqrt{v(1-v)}$。最后的权总质量为 $\pi$，归一后关于 $1/2$ 的二阶中心矩为 $1/8$，即为所需常数。
