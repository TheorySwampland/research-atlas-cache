# 整锥等号时迹槽的两份参考测度

采用[全部位置读数 (1)](../global/kernel.md)、[标准直和 (1)–(2)](../global/standard.md)的候选上游。设 $K_*=0$，$A_{\rm tr}>0$ 是迹的谱密度，先在伸缩不变概率上。以 $\tau=24c,\ h=1-\tau$，故 $0<\tau<1$。$\mathcal H$ 指三半阶变换，$\mathcal C$ 指余弦变换，均为半轴自伴酉。记
$$
 R=\frac1{\sqrt{A_{\rm tr}}}J_\ell\mathcal H,\qquad
 p_r(x)=\frac{2r^3}{\pi(r^2+x^2)^2},\qquad
 p_r(g)=\int_{\mathbb R}p_r(x)g(x)dx .
$$
$G(g)$ 取内部位置的整份读数。$T_0F(r)=\int_r^\infty F(t)dt/t$。

## 两个酉变换

对有界 Borel 函数 $g$，
$$
 \boxed{\begin{aligned}
 R^*G(g)R
   &=h\,p_r(g)+\tau(I-T_0)^*p_r(g)(I-T_0),\\
 A_{\rm tr}^{-1}J_\ell^*G(g)J_\ell
   &=h\,\mathcal H p_r(g)\mathcal H
                            +\tau\,\mathcal C p_r(g)\mathcal C .
 \end{aligned}}                                                     \tag{1}
$$
这里 $p_r(g)$ 表乘法算子。确实[标准直和](../global/standard.md)给 $a=-3c$，故位置压缩稿的 $w$ 恰有
$$
           w_r(x)=\tau\frac{r^2-3x^2}{r^2+x^2}p_r(x)
                          =-\tau r\,\partial_r p_r(x).
$$
将 $\int w_r(g)|T_0 F|^2dr$ 作一次分部。先取正轴内光滑紧支 $F$，两端边界项都为零，$T_0'F$ 按 $(T_0 F)'=-F/r$ 读取。于是余项为
$\tau\int p_r(g)(|T_0 F|^2-2\Re(\overline{T_0F}F))dr$。得第一式，另由 $\mathcal C\mathcal H=T_0-I$ 得第二式。用极化和有界延拓即可。特别 $R^*G(\mathbf1_{\{0\}})R=0$。因为 $\Lambda^2=G(x^2)$，零长度谱空间上的位置测度只能是原点质量一，故 $R$ 的像全在正长度上。

## 真实长度的传递

在[真长度坐标 (1)](../../20261211-ising-c4-08-even-spectrum/radial.md)中记
$$
  (\Lambda\psi)(\lambda)=\lambda\psi(\lambda),\qquad
  G(g)(\lambda)=\nu(g(\lambda y)),\qquad
  R[\mathbf1_{r>\varepsilon}r^{-s}](\lambda)
           =\lambda^{-s}u_s\quad(\lambda>\varepsilon,\ \Re s>1/2).
$$
这里 $u_s=u_\ell(s)/\sqrt{A_{\rm tr}}$。取
$$
 m_p=p_1(|x|^p)=\frac{2}{\pi}
          \Gamma((p+1)/2)\Gamma((3-p)/2),\qquad a_s=1-1/s .
$$
若 $\Re s,\Re t>1/2,\ p=\bar s+t-1,\ 0<\Re p<3$，另要求两参数实部均小于二或 $\Re p\le2$，则
$$
 \boxed{\quad
   \langle u_s,\nu(|y|^p)u_t\rangle=m_p(h+\tau\overline{a_s}a_t).
       \quad}                                                       \tag{2}
$$
这里算子矩可用测度的二次配对，实部大于二时未要求在整个角空间有界。特别
$$
 \boxed{\quad
   \langle u_s,u_t\rangle=1-\frac{2\tau}{\bar s t}
                              \quad(\bar s+t=3).
       \quad}                                                       \tag{3}
$$
此式用 $\nu(y^2)=I$。边界 $\Re s=\tfrac12$ 上 $u_s$ 有几乎处处的强非切向边值，范数为一。也可只用几乎处处沿水平方向的强极限，按 [08 谱长度的边值 (3)](../../20261211-ising-c4-08-even-spectrum/helicity/radial.md)对 $R$ 证明。已由 (1) 排除零长度，故边界范数没有损失。

## 不预设高阶位置矩的证明

将 $\nu$ 在角空间的测度膨胀记为等距 $\mathfrak D$，使
$\langle\mathfrak D v,g(y)\mathfrak D w\rangle=\langle v,\nu(g)w\rangle$。例如先对有限个单函数和向量的张量用右侧定义内积，按零空间取商再完备。与 $R$ 的像相关的 $y=0$ 分量由 (1) 消失。

先取 $0<\sigma<3$ 实。由 (1) 和单调收敛，在紧支光滑 $F$ 上有
$$
 \int \lambda^\sigma
    \||y|^{\sigma/2}\mathfrak D(RF)(\lambda)\|^2 d\lambda
       =m_\sigma\int r^\sigma
                    (h|F|^2+\tau|(1-T_0)F|^2)\,dr.                 \tag{4}
$$
右侧在权 $r^\sigma dr$ 上有界。写 $b=(1+\sigma)/2$，在 $r^b F$ 的对数坐标中 $T_0$ 是实部 $b>0$ 的指数卷积，乘子 $1/(b+i\xi)$。左侧先限制 $|y|$ 在正紧环上，以对数长度的 Fourier 变换读取乘子
$|y|^{\sigma/2}\mathfrak D u_{b+i\xi}$ 的相应截断。因 $R$ 保持上长度支撑，权 $\lambda^\sigma d\lambda$ 上的有界性也可直接由尾投影不等式给出。对任意紧环支撑输入作变换，为严密起见在生成平面波的输入上先截掉一切 $r<\varepsilon$，按定义在 $\lambda>\varepsilon$ 还原，再令 $\varepsilon\downarrow0$。固定角截断时 $u_s$ 的全纯性和有界性允许先对 $\xi$ 用迅降测试。截断穷尽后由 (4) 得
$$
       \||y|^{\sigma/2}\mathfrak D u_{b+i\xi}\|^2
                      =m_\sigma(h+\tau|a_{b+i\xi}|^2)
                        \quad\text{几乎处处 }\xi .                  \tag{5}
$$

令 $F_s=|y|^{s-1/2}\mathfrak D u_s$，$1/2<\Re s<2$。固定正紧环后的 $F_s$ 全纯，范数由 (5) 右侧的平方根逐点上盖，由连续性先从几乎处处扩展该上盖。故 $F_s$ 在这条带逐点有定义且局部一致有界，以截断测试稠密得弱全纯，进而强全纯。由连续性在 (5) 原式中也可去掉几乎处处。全纯核在对角线上的值决定整个核，可在任意一小圆盘将 $\bar z^m z^n$ 的 Taylor 系数逐个取出，得到
$$
              \langle F_s,F_t\rangle=m_{\bar s+t-1}
                                      (h+\tau\overline{a_s}a_t).
$$
这证明 (2) 在两参数各自实部小于二的情形。

若其中一枚实部至少二，另一枚小于二。以 $s$ 固定、$\Re s<2$ 为例，$\Re(\bar s+t-1)$ 接近三时，尚不能单凭 (5) 给 $u_t$ 的大位置矩。因此对于这一范围只在下述条件下取通常配对：两端已有足够的矩使对应 Cauchy 上盖局部统一，且可以沿参数接回前述双带。**无附加条件时 (2) 的无条件一般范围取 $1/2<\Re s,\Re t<2$。** 对 $\Re(\bar s+t-1)<2$ 还可直接用 $\nu(|y|^2)=I$ 将 (2) 全纯延伸，令复数 $p$ 的实部趋二可取得整个边缘 $\Re p=2$，支配性按角测度逐向量使用。特别 (3) 在所写全段成立。未将 $p>2$ 时可能无界的乘子用于一般大实部的 $u_t$。
