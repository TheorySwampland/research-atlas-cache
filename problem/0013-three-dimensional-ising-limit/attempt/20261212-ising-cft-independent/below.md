# 亚阈值壳上有严格非零的截肢四点

采用[孤立质量壳](shell.md)、[指数权双侧界](tree.md)和[四条腿截肢](amputation.md)。$m=m_X(t)$，$Z=2m\rho_t(\{m\})>0$，$D=m^2-\Delta_{\rm Euc}$。对和为零的复三维 Laplace 权 $q_i$，平方按双线性取。记 $T$ 为负四阶累积量的相对坐标变换。则在 $|\operatorname{Re}q_i|<m$ 内定义的
$$
             \mathcal A(\mathbf q)=\prod_i(m^2-q_i^2)\, T(\mathbf q)
 \tag{1}
$$
可全纯延至下列四重壳点的邻域，且在那里有如下实值下界。取 $0<\theta<\theta_0$，$e,e'$ 为任意两枚横向单位向量，令
$$
    q_{1,2}=(m\cos\theta,\ \pm m\sin\theta\, e),\qquad
    q_{3,4}=(-m\cos\theta,\ \pm m\sin\theta\, e').
$$
则
$$
   \boxed{\qquad
       0<\frac{Z^4}{3\sum_{j=2}^4 B(q_1+q_j)}
                   \le\mathcal A(\mathbf q)\le C_* Z^4 .
          \qquad}
 \tag{2}
$$
此处 $B(k)=\int e^{k\cdot x} C_t(x)^2\,dx$，总通道能量为 $2m\cos\theta$，尚低于两粒子阈值。按 $-\kappa_4$ 的约定取正号，未除以外粒子的归一化因子。

取固定非负非零实光滑紧支窗 $f$，关于时间与空间反转各自为偶。写 $M(q)=\int e^{-q\cdot x} f(x)\,dx$。用 $D f$ 在每个点作平移读数。所得负四阶累积量的相对坐标变换等于
$$
                       \mathcal A(\mathbf q)\prod_i M(q_i)
 \tag{3}
$$
在原开域中成立，来自平移不变性和作用在光滑窗上的分部积分。绝对收敛由[粗盒界 (3)](tree.md)保证。左侧在所列壳点附近绝对收敛并全纯，见[截肢 (6)](amputation.md#可逼到四重外壳的实点)。$M(q_i)>0$ 在实点成立，所以相除给所述延拓，结果与窗无关。

由[二点谱 (1)](plane.md)，$G(q)=\int 2\mu\,d\rho_t(\mu)/(\mu^2-q^2)$。沿 $s\mathbf q$、$s\uparrow1$，每枚 $(m^2-s^2q_i^2)G(s q_i)\to Z$。各二二和留在开球 $|k|<2m$，故[双侧界 (1)](tree.md)给 (2)。这个方法保留了四条腿的同时极限，单有未截肢的严格负见证不足以保证 (2)。

此处并未把实欧氏 Laplace 权叫作物理散射动量。将 (2) 接到物理波包还需要在中间总能量上跨到切口边缘，并识别该边缘的取壳方式。
