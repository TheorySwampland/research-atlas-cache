# 允许重叠的任意磁阶及迹接触

固定[局部微分稿](local.md)的一条切线。在[去噪极限](limit.md)中，把 $\Delta_0$ 的依赖写在下标。对紧支光滑实矩阵 $H=H^\top$ 和任意一组紧支光滑实窗 $f_1,\ldots,f_n$，记
$$
     C_n(f_1,\ldots,f_n)=E\prod_{i=1}^n X(f_i),\qquad
     C_n[i\gets q]=E\left[X(q)\prod_{j\ne i}X(f_j)\right].
$$
以下不规定磁窗间的距离，也允许重复。用 $C_0=1$。取
$$
 \mathscr P_{\sigma}(\mathbf f)
   =\left.\partial_{t_1}\cdots\partial_{t_n}
        \exp\!\left((X+\sigma W)(f_t)-\tfrac12\sigma^2\|f_t\|_2^2\right)
       \right|_{t=0},\qquad f_t=\sum_i t_i f_i .
$$
这里只有白噪声的配对被减去，磁场配对全部保留。给定 $X$ 积分 $W$ 后恰为 $\prod_i X(f_i)$。

## 同一个张量的混合分布

下式存在，
$$
  \mathcal T_{\Delta_0}(H;\mathbf f)
    =\lim_{r\downarrow0}
                   E[\mathbb T_r(H)\mathscr P_{\sigma_r}(\mathbf f)]. \tag{1}
$$
在固定有界支撑上，极限和从 $r$ 到极限的误差分别由
$$
     C_n'\|H\|_{C^2}\prod_i\|f_i\|_\infty,\qquad
     C_{n,\eta}'r^\eta\|H\|_{C^2}\prod_i\|f_i\|_\infty
$$
控制。$n$ 为奇数时二者为零。对每个 $n$，(1) 唯一确定一份混合 Schwinger 分布，包括张量与磁腿重合处。

证明可逐项复用[去噪极限](limit.md)。先归一化磁窗 $\|f_i\|_\infty\le1$。弱报告的 $\mathscr P$ 在给出合并强报告后，其条件期望恰是强报告的 $\mathscr P$，由独立噪声矩母函数相消。每个固定矩阶的 $\mathscr P$ 范数一致有界，由 Wick 上盖和白噪声矩公式。若依次加上半径 $u\ge r$ 的局部窗，则有
$$
  \|\mathscr P_\sigma(\mathbf f)-\mathscr P_\sigma(\mathbf f^{\rm out})\|_p
                                      \le C_{p,n}u^{3-\gamma}
                     \quad (r\le u\le 1,\ \sigma\asymp\sigma_r),      \tag{2}
$$
其中 $f_i^{\rm out}$ 将该窗置零。按多线性展开，每个差项至少有一腿在小窗，局部磁读数和白噪声读数的所有固定阶范数皆由 $C_p u^{3-\gamma}$ 控制。与它收缩的白噪声配对由 Cauchy 也有该界。因而[平移稿 (3)](ward.md)的近远层求和原样成立。余下的交换、一次矩和二次余项完全相同。混合分布的存在可用核定理，亦可在每个紧盒外加光滑截断后展开各变量的 Fourier 级数，矩阵变量只花二阶导数，系数快速衰减。

## 接触公式

设 $v$ 为光滑紧支速度，$\lambda_v=\operatorname{div} v/3$。则
$$
     \mathcal T_{\Delta_0}(e(v);\mathbf f)
         =\sum_i C_n[i\gets -\operatorname{div}(v f_i)
                                      +\Delta_0\lambda_v f_i] .      \tag{3}
$$
在[单元稿 (4)](cell.md)使用 $\mathscr P$，可在有界域通过所有固定阶矩控制将有界测试换成多项式。左侧的形变先积分白噪声，再对磁窗换元。关于 $t$ 的导数由光滑窗的强导数和场的二阶半范数求得。右侧 Taylor 展开用 (2) 代替余弦增量，正好得到 (3)。

对任意两个场单位 $a,b\in\mathbb R$ 还成立
$$
   \mathcal T_a(H;\mathbf f)-\mathcal T_b(H;\mathbf f)
       = \tfrac{a-b}{3}\sum_i C_n[i\gets (\operatorname{tr}H) f_i].
                                                                        \tag{4}
$$
这是因为[单元定义 (5)](cell.md)相减后仅有常数乘法响应。对一般紧支函数 $q$，在整空间恒等式用零速度和乘法 $q$，在单元内展开 $q(z+ru)=q(z)+r\nabla q(z)\cdot u+O(r^2|u|^2)$。一次项在反演下为奇，二次余项翻号偶，求和误差按平移稿消失。令 $q=(a-b)\operatorname{tr}H/3$ 即得 (4)。在分离外区对任意 $G$，两者也相同。可先在磁多项式上验证，再用有限维磁窗的指数矩与密度逼近，或直接在零速度乘法的局部报告恒等式中取外区检验。故外区应力和其迹均无需指定 $a$。

## 归一化、改进与分布的符号

取 $a=0$。式 (3) 对任意 $n$ 和任意速度等价于
$$
 \boxed{
   \partial_{z^\mu}\langle T_{0,\mu\nu}(z)\textstyle\prod_i X(x_i)\rangle
     =-\sum_i \delta(z-x_i)\partial_{x_i^\nu} C_n(\mathbf x).
       }                                                             \tag{5}
$$
右边是把 $\partial_{x_i^\nu} C_n$ 沿 $z=x_i$ 推前的分布。此约定对相互重叠的磁窗同样明确。将两边配对 $v^\nu(z)\prod_i f_i(x_i)$ 时，左边给 $-\mathcal T_0(e(v);\mathbf f)$，右边给 $\sum_i C_n[i\gets\operatorname{div}(v f_i)]$。没有额外的自由归一化常数。

这里选定的代表先减去真空均值，以等距不变性消去反对称部分，从共同的仿射响应读出全部对称分量。平移公式没有固定一切散度为零的改进。可加任意已定义的局部对称、分布散度为零的插入，例如 $(\partial_\mu\partial_\nu-\delta_{\mu\nu}\partial^2)U$。本构造不另加此项，也未假设所有改进都具有这种标量形式。不同的 $a$ 只给 (4) 的规定接触，这项会改变接触 Ward 公式。

若 $X$ 恰有维数 $\Delta$ 的尺度协变，则 $T_\Delta$ 在每个观测长度已无迹，故
$$
              \mathcal T_0(\rho I;\mathbf f)
                       =-\Delta\sum_i C_n[i\gets \rho f_i] .
$$
迹在分离区域消失。在不假定尺度协变时，(5) 依旧成立。
