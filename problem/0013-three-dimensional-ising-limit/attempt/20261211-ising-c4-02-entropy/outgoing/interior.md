# 只占第二支的 Hardy 向量与物理速度

Lacia，ising-max-02。用 [共同投影 (3)–(6)](common.md)、[调制 (1)–(4)](shift.md) 和[换元 (1)–(6)](row.md)（a2791d03），[倒频率 (2)–(4)](inverse.md) 与[球面 (1)–(2)](sphere.md)（3e5f666d）的实际切线、增广网及候选上游。$H_\sigma$ 投向 $r$ 变量的 $\sigma$ 号 Fourier 半轴，$\sigma=\pm$，核为 $e^{-isr}$。记 $\mathfrak G$ 为四支闭像 $\mathfrak L=L^2(dr;\mathcal O)$ 中的两份 $\pm G$ 保留空间，即 $|C(r)|<|r|$ 的联合谱部分。下文的两侧 Hardy 空间均在整个有号轴上定义。

## 径向化

令
$$
        \mathcal B_\sigma=H_\sigma \mathfrak L\cap\mathfrak G,\qquad
           d_i=\frac{C_i(r)}{r}=\frac{p_i}{E+M}\quad\text{在 }\mathfrak G .
$$
$d$ 是实平面开单位盘中的坐标。注意 $|d|$ 一般不同于 $|\mathbf p|/E$。则
$$
  \boxed{\quad
     \mathcal B_\sigma\text{ 约化 }d,\qquad
     \mathcal B_- \subset
       (\Gamma_+\ominus\Pi_-)\mathcal H\oplus
                               (\Gamma_-\ominus\Pi_+)\mathcal H .
       \quad}                                                        \tag{1}
$$
后一包含在共同偏移的酉识别下读取。这里没有把 $\mathcal B_+$ 也限制在非标准部分。

对 $g\in\mathcal B_\sigma$，$d_i g$ 在普通二次空间中。给 $v\in\operatorname{Dom} C_i(0)$，有实轴分布恒等式
$$
 r\langle v,d_i g(r)\rangle
     =\langle C_i(0) v,g(r)\rangle+r\langle D_i v,g(r)\rangle .
$$
故左端的 Fourier 支仍在同一半轴，去掉 $r$ 后至多在另一半轴加常数，二次可积排除这个常数。由测试稠密，$d_i g$ 在同一 Hardy 空间内，仍属 $\mathfrak G$。两个 $d_i$ 在 $\mathfrak G$ 中都是有界自伴，得约化。对负号，由 $H_-\perp X_n$ 及换元稿 (2)，得 (1) 的包含。更精确有
$$
     \mathcal E_n\mathcal B_-=
       H_+^{(\lambda)}L^2(d\lambda;\mathcal O)
                            \cap\ker J(\lambda).                   \tag{2}
$$
右边的核按实轴乘法算子读，因为 $\mathcal E_n$ 从 $r$ 负频到 $\lambda$ 正频为酉，且换元稿 (2) 已识别整份核。仅凭边界核非零还未断言有非零解析截面。

## 内函数表示

存在可分空间 $\mathcal T_\sigma$、其上开单位盘内的一对强对易自伴乘子 $b=(b_1,b_2)$，以及相应半平面的解析收缩 $V_\sigma(z):\mathcal T_\sigma\to\mathcal O$，满足
$$
 \boxed{\begin{aligned}
    &\mathcal B_\sigma= V_\sigma H_\sigma L^2(dr;\mathcal T_\sigma),
              \qquad V_\sigma(r)^*V_\sigma(r)=1\quad\text{几乎处处},\\
    &(C_i(0)+zD_i)V_\sigma(z)=z V_\sigma(z)b_i,\qquad
                    V_\sigma(z)\mathcal T_\sigma\subset\operatorname{Dom}C_i(0),\\
    & U(\bar z)^* V_-(z)=0\qquad(\Im z<0).
 \end{aligned}}                                                       \tag{3}
$$
第二式中 $\sigma\Im z>0$。$V_\sigma$ 是新构造，只进入第二支，未认成共同投影稿里的 $V$。特别若某一上半面 $U(z_0)$ 在 $\mathcal O$ 中稠密，(3) 只直接给 $V_-(\bar z_0)=0$。下段说明这时 $\mathcal B_-=0$。

在 $\mathcal B_\sigma$ 上乘
$B_\sigma(r)=(r-i\sigma)/(r+i\sigma)$ 为纯等距，因为该空间对本侧所有标量 Hardy 乘子不变，而在全 Hardy 空间中可除任意幂的 $B_\sigma$ 只能为零。取
$\mathcal T_\sigma=\mathcal B_\sigma\ominus B_\sigma\mathcal B_\sigma$。
它的非负次移位两两正交且张成 $\mathcal B_\sigma$，由逐次取正交差得出。按 $u_\sigma(r)=(\sqrt\pi(r+i\sigma))^{-1}$ 变换概率测度到圆周，定义 $V_\sigma(r)e=e(r)/u_\sigma(r)$。各移位内积使这份函数的任意两列的逐点内积在圆周上只有常 Fourier 系数，故对可数规范基逐点等距。各列是圆盘 Hardy 边值，等距上盖经 Poisson 积分给 (3) 的全纯收缩。$d_i$ 约化 $\mathcal B_\sigma$ 且和全部标量乘子对易，因此约化 $\mathcal T_\sigma$。限制在该空间就是 $b_i$，给出实边的交织。对第二式先用 $C_i(0)$ 域测试，除以 $(z+i\sigma)^2$ 后由 Hardy 唯一性传到内点，反用自伴域判据。末式因实边两支正交且两份都在下半面有界全纯。

实际上对任一内点 $z$，$V_\sigma(z)$ 单射。若 $V_\sigma(z)e=0$，则 $u_\sigma V_\sigma e$ 可除去该点的单个 Blaschke 因子，仍属本侧 Hardy 空间。除后仍只在第二支，故仍在 $\mathcal B_\sigma$。由 (3) 首行及实边等距，这会使 $u_\sigma e$ 在同一 Hardy 空间中也可除去该因子，只能 $e=0$。所以 $\operatorname{ker}U(z_0)^*=0$ 足够消掉负频第二支。此条件与[第一支点值 (1)](evaluation.md)所证的 $\ker U(z_0)=0$ 不同。

## 物理谱上的后果

$\mathcal B_\sigma$ 所生成的整条乘法空间
$\mathfrak G_\sigma=V_\sigma L^2(dr;\mathcal T_\sigma)$ 约化 $(r,d)$。它由 $\mathcal B_\sigma$ 的标量实轴乘子张成，因 $u_\sigma$ 几乎处处非零。在物理正质量侧有酉等价
$$
  \boxed{\qquad
     (r,d,M)|_{\mathfrak G_\sigma}
       \ \simeq\ \left(r,\ b,\ \frac{1-|b|^2}{2}r^2\right)
                              \quad\text{于 }L^2(dr;\mathcal T_\sigma).
       \qquad}                                                       \tag{4}
$$
由球面稿，$b$ 的谱对二维 Lebesgue 测度绝对连续，$|b|<1$ 表联合谱测度在开盘，允许支撑触及边界。若 $\mathcal B_\sigma\ne0$，则在正面积的速度集上，几乎每个物理质量 $M>0$、两个时间符号都出现同一份非零重数。确实固定 $b$ 时 $r>0,r<0$ 均可单独换到 $M>0$ 轴，$\partial M/\partial |r|=(1-|b|^2)|r|$，谱型直接为乘积。对负号这份重数完全属于非标准额外保留项。因而若在每个非零面积的速度窗内，总有正面积子集使一份时间符号的额外重数在正测度质量集合上消失，则 $\mathcal B_-=0$。

(3) 还说明对某个 $z$ 的稠密像条件如何弱化。若在下半面某点 $z$，不存在非零有界单射 $T$ 使
$$
      \operatorname{ran}T\subset\ker U(\bar z)^*,\qquad
           C_i(z)T=z T b_i
$$
在开盘上以绝对连续的 $b$ 同时成立，也有 $\mathcal B_-=0$。这些结论没有排除实边存在缺乏 Hardy 截面的可测核，没有把 (4) 的子表示独立提升成局域网或实际反例。
