# 一枚非负窗的二次读数

ising-04，Lacia。仍取题定的三维最近邻单位耦合、精确临界、零场无限自由态的任一实际磁切线 $X$，单位任意。用[正恒源局部律与撤场](bias.md)、[常源偏导 (1)](velocity.md)、[二点与正轴解析性](../band/periodic.md#增长域中的截断二点)、[严格滑动幂和均值单位 (1)–(2)](../band/native.md)的候选输入。这里不用双层、中心化平方、消漂或尺度律。

## 以均值作变量

$F_X$ 为单层每体积压强，给 $v\in\mathbb R$，解 $m_X(H)=F'_X(H)=e^{-v}$，写
$$
        m=e^{-v},\qquad Z=X/m,\qquad z=mH,\qquad
            \chi=F_Z''(z),\qquad C=C_{Z,z}.
$$
$\mu_{Z,z}$ 的均值密度为一。解唯一，因原单位均值从零严格增至无穷，导数为正场截断二点的积分，严格正。正轴上 $F_X$ 实解析，由[恒场稿](../band/periodic.md)对增长盒的全纯对数增量除以体积，取正规族。GHS 使 $F_X''$ 非增，且它实际**严格递减**。否则在某段为常数，解析延拓后与[大源次二次上盖 (3)](../band/scalar.md)及导数严格正冲突。

对紧支光滑非负非零窗 $f$ 记
$$
   B_X(f,v)=\log E_{\mu_{Z,z}}\exp Z(f)-\int f,\qquad
                A_X(f,v)=\partial_v B_X(f,v).
$$
这里 $v$ 自由，和[同向判别](direction.md)中用 Gaussian 方差锁定的定标不同。$v$ 增大使 $Z$ 的数值增大、原单位常源 $H$ 下降。[响应分解 (1)](balance.md) 在此只用正向增量，任意剂量皆可。确实 $m\,dH/dv=-1/\chi$，由[常源偏导](velocity.md)有
$$
 \boxed{\quad
 \begin{aligned}
 A_X(f,v)
    &=\int f\,m_f-\chi^{-1}\int (m_f-1)\\
    &=\int f(m_f-1)+\chi^{-1}\int(1+C*f-m_f)>0 ,
 \end{aligned}\quad}                                                \tag{1}
$$
其中 $m_f$ 是 $Z$ 在 $z+f$ 下的均值密度。GHS 使第二行末项非负。第一项由凸性及零剂量方差正而严格正。方差正也可用 $C(x)\ge K_Z(x)-1$ 于近对和截断非负。

对固定 $v,f$，$B_X(\lambda f,v),A_X(\lambda f,v)$ 在 $\lambda\ge0$ 实解析，由局部指数矩及[常源微分的可和尾](velocity.md)。记 $V_X(f,v)=\operatorname{Var}_{\mu_{Z,z}} Z(f)$。有
$$
 \begin{aligned}
  B_X(\lambda f,v)&=\tfrac12\lambda^2 V_X(f,v)+O(\lambda^3),\\
  A_X(\lambda f,v)&=a_2\lambda^2+O(\lambda^3),\quad a_2\ge V_X(f,v)>0,\\
  A_X(\lambda f,v)&\le
       \lambda\|f\|_1 F'_Z(z+\lambda\|f\|_\infty)=o(\lambda^2)
                                              \quad(\lambda\to\infty).
 \end{aligned}                                                       \tag{2}
$$
第二行可直接从 (1) 两端得出，第一行的方差系数微分后是 $a_2$。末行用 (1) 第一行、FKG 和大源上盖。$B_X(\lambda f,v)$ 从零严格增至无穷，由严格正方差和凸性。固定 $f$ 时 $B_X(f,v)$ 也从零严格增至无穷。$v\to-\infty$ 用 GHS 得 $B_X\le e^{2v}\langle f,K_X f\rangle/2$。$v\to\infty$ 时原单位 $H\to0$，局部律趋零场，$X(f)$ 超过固定正数的概率有正下盖。

## 读数和可分开的窗

取唯一的 $v_X(f)$ 及相应一次翻倍读数
$$
            B_X(f,v_X(f))=1,\qquad W_X(f)=B_X(2f,v_X(f)).
                                                                    \tag{3}
$$
换 $X$ 为 $cX$ 时 $v_X(f)$ 减去 $\log c$，$W_X$ 不变。沿正剂量积分二阶导数，用 GHS 和凸性有 $2<W_X(f)\le4$。上端也严格，因为若取等，方差在 $[0,2]$ 恒定，解析性使 $B_X(\lambda f,v)$ 全程为二次式，与沿 $\lambda$ 的均值上盖冲突。

以下允许把固定有限列 $\mathbf f=(f_1,\ldots,f_N)$ 作为一个试验，定义 $B_X(\mathbf f,v)=\sum_i B_X(f_i,v)$，$A,V$ 同理，(3) 逐字照用。这些数 $W_X(\mathbf f)$ 均由单窗读数取得极限。把 $f_i$ 平移到两两距离趋于无穷处后求和。逐个加窗，按[任意边界影响](bias.md#恒源局部律)，对固定 $v$，其它窗给当下均值的误差趋零，故对数配分增量相加。以两个近邻的固定 $v$ 严格夹住解，翻倍读数再以同样两端夹住即可。未交换分离和微分。

## 一份背景内协方差的辨认

固定任一非负非零 $w\in C_c^\infty$，$\mathcal W$ 为它全部平移的有限非负线性组合，删零。若同一 $Y$ 在 $v_1,v_2$ 下的 $V_Y(\cdot,v_j)$ 在 $\mathcal W$ 上成正比，则 $v_1=v_2$。确实极化得到两份截断核分别与 $w*\check w$ 卷积后成正比。两截断核可积，$\widehat w$ 非零集稠密，故核本身成正比。改回 $Y$ 的原单位，写 $K_Y$ 为其零场二点。由 GKS 和 GHS，
$$
         K_Y(x)-m_Y(H)^2\le C_{Y,H}(x)\le K_Y(x),\qquad
                                K_Y(x)\to\infty\quad(x\to0).
$$
因此原单位下比例只能为一。积分得 $F_Y''(H_1)=F_Y''(H_2)$，首节的严格性给结论。
