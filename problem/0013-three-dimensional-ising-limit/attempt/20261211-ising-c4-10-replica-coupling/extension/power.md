# 近似比较的长度幂可以在任一紧正段中变化

ising-10，Lacia。沿用[变概率比较](tight.md)的模型、记号与全部候选输入。这里不要求在变化的概率上先验传递任意实次幂的长度算子。只用[平方窗传递 (1)–(3)](window.md)。

## 结论

设 $\mathcal Y$ 为同一纯幂二点的实际切线紧伸缩不变集，$\pi$ 取其上任意伸缩不变概率。写
$$
         B_{\pi,\alpha}
              =\overline{\Lambda_\pi^\alpha L_\pi R^{-\alpha}},
                             \qquad\alpha>0 .
$$
这是整个参考空间上的收缩，与[变概率比较](tight.md)中的 $B_\pi=B_{\pi,2}$ 相同构造。若 $\mathcal Y$ 不含尺度固定点，则对任一非零 $h\in L^2(\rho)$ 和每个 $0<a\le b<\infty$，
$$
  \boxed{\quad
        \inf_{\pi,\ a\le\alpha\le b}
          \operatorname{dist}(B_{\pi,\alpha} h,\operatorname{Ran} L_\pi)
                                        >0 .
   \quad}                                                         \tag{1}
$$
换言之，若左侧等于零，每个实现列的不变概率弱聚点都支撑于尺度固定点。变概率稿末节的共同频率下盖或对数轴平移后紧支且有非零弱极限的版本也保留。

## 输出紧性仍然成立

取误差趋零的列 $(\pi_j,\alpha_j)$。可设 $\pi_j\to\pi$，$\alpha_j\to\alpha>0$。以 $m_j$ 为对应的共同长度乘子，$g_j=L_{\pi_j}^* B_{\pi_j,\alpha_j}h$。对数坐标用大写字母。则
$$
      \widehat G_j(\xi)=
       \langle m_j(\xi),m_j(\xi+i\alpha_j)\rangle\widehat H(\xi).
$$
[变概率稿 (3) 后的紧性](tight.md#共同输出的紧性)逐步适用。右端绝对值仍由 $|\widehat H|$ 控制。低长度端先用支在固定 $[c,C]\subset(0,\infty)$ 的 $h_0$ 逼近 $h$，则
$$
       \|\mathbf1_{R\le\epsilon}g_j\|
           \le \epsilon^a \sup_{\beta\in[a,b]}\|R^{-\beta}h_0\|
                                               +\|h-h_0\|
                       \qquad(0<\epsilon<1).
$$
长长度端排除逃逸时只需
$\|\mathbf1_{\Lambda_X>T}B_{X,\alpha_j}h\|\le\|\mathbf1_{R>T}h\|$。因此仍可抽取 $g_j$ 的强收敛子列，极限记为 $g$。

## 对齐内点，不对齐物理坐标

在各 $m_j$ 的目标重数空间另选等距嵌入，放进同一可分无穷维 Hilbert 空间。可使得再抽子列以后，在上半平面上
$$
                     m_j(z)\longrightarrow n(z)
                                 \quad\text{局部一致强收敛}.
$$
具体取可数稠密点表，使所有相应 Gram 元收敛，先在抽象极限 Gram 空间实现。每个有限前缀可按正半定矩阵的平方根连续性，将全部点向量同时等距放到趋近指定极限的位置。在目标中预留无穷维正交补以延拓有限组嵌入。对越来越长的前缀作对角选择，内点由 Cauchy 估计得到局部一致收敛。$n$ 仍是全纯收缩。这里只是在同一长度乘子的值域重数上换坐标，单份乘子内的所有频率共用同一等距嵌入。

$n$ 不恒为零。按[平方窗传递 (2)](window.md#磁窗的二次型随概率连续)，
$$
             \|n(\xi+i)\|^2=\|m_\pi(\xi+i)\|^2
                            \qquad\text{几乎处处}.
$$
$m_\pi$ 的实边几乎处处范数一。这里绝不直接认定 $n=m_\pi$，也没有先给 $n$ 的边值范数取一。$m_j$ 的实边在每个有界段上弱收敛到 $n$ 的实边。确实可先取弱星聚点，向量逐坐标用 Poisson 核恢复内点；内点的强极限已定，故由边值唯一性恢复该聚点。

## 在输入看见的频率上返回实边

由距离趋零及投影的定义，
$$
       m_j(\xi+i\alpha_j)\widehat H(\xi)
                     -m_j(\xi)\widehat G_j(\xi)\longrightarrow0
                                  \quad\text{于 }L^2(d\xi).
$$
第一项由内点局部一致收敛及支配收敛趋于 $n(\xi+i\alpha)\widehat H(\xi)$。第二项的标量因子可用 $\widehat G$ 替换。令 $E=\{\widehat H\ne0\}$，它有正测度。取子列给出逐点收敛，则
$$
           |\widehat G|=\|n(\xi+i\alpha)\|\,|\widehat H|,
$$
故 $\widehat G$ 在 $E$ 内几乎处处非零。这迫使 $m_j(\xi)$ 在该集几乎处处强收敛，由上段的弱收敛知道极限就是 $n(\xi)$。所以
$$
    \|n(\xi)\|=1,\qquad n(\xi+i\alpha)\wedge n(\xi)=0
                                   \quad\text{在 }E\text{ 几乎处处}.
$$
按[一枚窗 (4)](line.md#从一次乘法到共线)，先用边界唯一性，再用竖直等差点列的零点条件，得到 $n$ 全部取值在同一复直线上。这一步不需要 $E$ 为整个实轴。

于是 $m_j(\xi+2i)\wedge m_j(\xi)\to0$ 在 $E$ 几乎处处成立。乘 $|\widehat H(\xi)|^2$ 对楔积模方作支配收敛，就得到
$$
         \operatorname{dist}(B_{\pi_j,2} h,\operatorname{Ran}L_{\pi_j})
                                             \longrightarrow0.
$$
[平方窗的变概率判据 (1)](tight.md#结论)给 $\pi$ 的支撑上每条切线都是尺度固定点，证毕。

因此在同一最小轨道上，若不存在固定点，可以在任意固定长度幂的紧正段同时排除一枚共同窗的近似等号。没有证明出现这样的等号，也不把任意一组在频率上没有共同质量的近似当作充分条件。
