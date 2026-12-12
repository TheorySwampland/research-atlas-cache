# 占据量、后验平方和白噪声散度

ising-04，Lacia。沿用 [应力迹](trace.md) 与 [后验协方差核](kernel.md) 的题定模型、$X,t,Q,m,J,\kappa$ 和候选前提。占据的非接触核为 $H$，强度 $E=tP'_-(t)$，结构因子 $S(q)=E+\widehat H(q)$。取有界紧支实测试 $f$，定义
$$
       n(f)=\int f m^2,\qquad D(f)= B(f)-n(f).
$$
$B$ 是 [增益得分](trace.md#同一报告上的得分)，有界测试可由光滑逼近定义。以下考察 $B,n,D$ 的中心化二次配对。只做位置测试的内积，不将粒子配置与报告判作同一份资料。

## 二次配对

有两个绝对可积的平稳径向核 $h,d$，在无穷远有任意次可积幂矩。写 $r=|x-y|$，$R=G-C=E_Q J$。有
$$
 \begin{aligned}
   R(r)^2&\le h(r)=E_Q J(x,y)^2\le\kappa(r)R(r),\\
   d(r)&=E_Q\big[m(x) J(x,y) m(y)\big],\\
   \widehat h(q)&\ge0,\qquad \widehat d(q)\ge0 .
 \end{aligned}                                                       \tag{1}
$$
这里小写 $h$ 是新核，不是 [仿射稿](affine.md) 的横谱系数。$D$ 是 $Q$ 下白噪声坐标的散度伴随，即 $E_Q D(f)A=E_Q\langle f m,D_Y A\rangle$ 对光滑有界局部柱测试 $A$ 成立。完整协方差核满足
$$
 \boxed{
 \begin{aligned}
   \operatorname{Cov}(B,B)&=E\delta+H,&
   \operatorname{Cov}(B,n)&=H-h,\\
   \operatorname{Cov}(n,n)&=H-h-2d,&
   \operatorname{Cov}(D,n)&=2d,\\
   \operatorname{Cov}(D,D)&=E\delta+h-2d,&
   \operatorname{Cov}(D,B)&=E\delta+h .
 \end{aligned}}                                                      \tag{2}
$$
等式按两个任意测试配对。先把 $h$ 定为有限域二次量的确定弱极限，再独立识别该核。

先在观察立方 $\Lambda$ 内计算。写 $p=p_\Lambda$，$m_\Lambda=D_Y\log p$，$J_\Lambda=D_Y^2\log p$，令 $\delta_\gamma,\delta_{Q_\Lambda}$ 分别为白噪声及平方重权下梯度的伴随。由乘积法则，
$$
  B_\Lambda(f)=p^{-1}\delta_\gamma(f D_Y p)
       =\delta_{Q_\Lambda}(f m_\Lambda)+n_\Lambda(f).
$$
所以 $D_\Lambda$ 均值为零。对 $n_\Lambda(g)$ 配对，一次分部积分给出
$$
 E D_\Lambda(f)n_\Lambda(g)
          =2\iint f(x)g(y)E\big[m_\Lambda(x)J_\Lambda(x,y)m_\Lambda(y)\big]dxdy .
$$
对两份散度用 [白噪声两次分部积分](strict.md#独立窗口上的散度)，得
$$
 \begin{aligned}
  E D_\Lambda(f)D_\Lambda(g)
     &= E\int fg\,m_\Lambda^2\\
     &\quad+\iint f(x)g(y) E\big[J_\Lambda(x,y)^2-
                  2m_\Lambda(x)J_\Lambda(x,y)m_\Lambda(y)\big]dxdy .
 \end{aligned}
$$
这两式先在格胞上作有限维分部积分。乘法窗可取格胞平均再过网格。固定域用 [核稿](kernel.md#撤远与两点) 的白噪混沌强收敛及倒数矩传给切线。对于光滑测试还可直接在固定域作柱投影逼近。

送 $\Lambda$ 自由耗尽。$B_\Lambda,n_\Lambda$ 由 [应力迹 (2)](trace.md) 与 [核稿 (1)](kernel.md) 的局部逼近收敛于一切二次配对。对 $d$ 一项可先把 $f m_\Lambda,g m_\Lambda$ 在各自固定支撑上用定秩正交投影逼近，误差先取局部截断后送域到无穷，再令秩趋于无穷，由局部 $L^2$ 强逼近及 $J_\Lambda\le\kappa$ 的局部 Schur 界。固定秩时 [一端留为位置变量](kernel.md#一端保留为位置变量) 的强逼近足够，故上式的 $d$ 核如 (1)。剩下的 $E J_\Lambda^2$ 因协方差等式已有唯一确定的测试极限，且
$$
           (E J_\Lambda)^2\le E J_\Lambda^2\le \kappa E J_\Lambda
                                                    \le \kappa^2 .
$$
$E J_\Lambda$ 等于有界域同层减异层二点，按 [双层稿](../bilayer.md) 与 [同层稿](../variance.md#真实条件方差) 的非负窗单调极限，两项在每个固定盒积均有二次强收敛。故得 (1) 的上下界。$h$ 的平移和旋转不变性也由 (2) 其余核得到。

## 识别两位置平方

记 $L=J+m\otimes m$，$A_1=\sqrt t X_1,A_2=\sqrt t X_2$，在 [双层稿](../bilayer.md) 的极限 $\pi$ 下计算。对固定有界紧支窗 $u,v,w,z$，
$$
    E_\pi A_1(u) A_1(v) A_2(w) A_2(z)
                             = E_Q L(u,v)L(w,z).
$$
在有界域中先给定报告后两计算信号条件独立，送域只需 $J_\Lambda$ 的确定窗配对和 $m_\Lambda$ 的强局部逼近。对同位双线性读数 $\int f A_1 A_2$，在支撑盒内先以有限秩正交投影在两端压缩乘法算子。由 [有界算子上的双线性读数 (2)](../bilayer.md#错位的双线性读数)，有限秩极限在 $L^2(\pi)$ 给原读数。对 $f,g$ 的乘积使用上式，右边是 $L$ 受这两份压缩乘法算子分别作用于其两槽后与 $L$ 的期望内积。此处 $E_Q\|L\|_{L^2}^2<\infty$ 在支撑盒积内成立，由 $J\le\kappa$ 和均值矩。故强算子极限给出
$$
             H(x-y)+E^2=E_Q L(x,y)^2
$$
作为核等式，左边用 [占据协方差的磁矩表示](../particle.md)。展开平方，减去 $E^2$，已经识别 $2d$ 和 $\operatorname{Cov}(n,n)$，按 (2) 余下的恰为 $h=E_Q J^2$。这样不需要预先假设两位置未涂抹的随机核强收敛。

## 正性核对

$J_\Lambda$ 自身对任意报告是对称正半定核，故其逐点平方正半定。注意 $E J_\Lambda^2-(E J_\Lambda)^2$ 逐点非负，未说明它对测试正半定。故在零频可以比较两个积分，对一般频率只分别取符号。具体有
$$
        \widehat h(q)\ge0,\quad \widehat{R^2}(q)\ge0,\quad
        \widehat h(0)\ge\widehat{R^2}(0)>0, \qquad \widehat d(q)\ge0 .
                                                                    \tag{3}
$$
其中 $d$ 核对测试非负，由 $J$ 对一份给定报告上的随机窗 $f m$ 正半定。$h$ 与 $R^2$ 则分别用逐点平方正半定及极限。连续核版本不是必需的，有限域上可先作格胞极限。由 [核稿 (3)](kernel.md)，$R$ 在远区的单位盒平均有任意幂尾，故 $h$ 有全部可积幂矩。用 $|d|\le C (E_Q J^2)^{1/2}\le C(\kappa R)^{1/2}$ 即得同一结论。近对角用 $\kappa,\kappa^2$ 局部可积。最后由 [占据的二次式](trace.md#同一报告上的得分) 和前节两份散度配对相加，得 (2)。

## 占据下盖

在任一 $q>0$，也可在 $S(0)<\infty$ 时取 $q=0$，写 $S_q=S(q)$，$h_q=\widehat h(q)$，$d_q=\widehat d(q)$。由 (2) 的 Fourier 协方差矩阵半正定，
$$
 \begin{aligned}
           &0\le h_q+2d_q\le S_q-E,\\
      &0\le 2d_q\le\frac{(E+h_q)(S_q-E-h_q)}{S_q},\\
      &\widehat{\operatorname{Cov}(n,n)}(q)=S_q-E-h_q-2d_q
                               \ge\frac{(S_q-E-h_q)^2}{S_q}.
 \end{aligned}                                                       \tag{4}
$$
第二、三式来自 $B,n$ 的行列式，彼此等价。$S(0)=\infty$ 时可令 $q\downarrow0$，得 $2d_0\le E+h_0$。特别，
$$
       S(0)-E\ \ge\ \int R(x)^2 dx+2 d_0
                      \ \ge\ \int R(x)^2 dx>0 .
$$
这里只在零频用 $h$ 对 $R^2$ 的比较。有限 $S(0)$ 时 $\operatorname{Cov}(n,n)$ 的核绝对可积，$B,n$ 可与 [完整应力迹积分 (1)–(2)](integral.md) 合并，见 [三读数](rank.md)。
