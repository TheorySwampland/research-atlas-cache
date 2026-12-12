# 双随机缩放的平方对偶与空间导数

取[高斯观测黏合](sinkhorn.md)的有限维联合律
$$
            \pi(y,z)=p_0(y) q_0(z)e^{\gamma y\cdot z}.
$$
选格胞正交坐标。设 $Y_i=X_i+W_i$，$X_i^2=t_i$ 为确定量，$W$ 为与先验独立的标准白噪声。第二边际 $Z$ 也有同样性质，其确定平方可与第一层不同。共同细化时用每格指标除以体积平方根，故该假设成立。记 $p$ 为 $Y$ 的边际密度，$K$ 为从 $Z$ 的函数到 $Y$ 的函数的条件期望，$K^*$ 为反向。令
$$
 \begin{gathered}
    h_i=E[X_i\mid Y],\quad C_{ij}=\partial_i h_j
                      =\operatorname{Cov}(X_i,X_j\mid Y),\\
    m_i=K Z_i,\quad J_{ij}=\partial_i m_j
                      =\gamma\operatorname{Cov}(Z_i,Z_j\mid Y),\\
    v_i=m_i-h_i/\gamma,\quad
    b_i=Z_i^2-E Z_i^2,\quad a_i=Y_i^2-E Y_i^2,\quad
    d_i=K b_i,\quad
    f_i=\gamma^{-2}\frac{\partial_i^2 p_0}{p_0}-E Z_i^2 .
 \end{gathered}
$$
$\partial_i$ 对第一层报告求导。两层交换后有同样的式子。

**恒等式。** 当 $i\ne j$，
$$
 \begin{aligned}
   K^* f_i &= b_i,\qquad E[f_i d_j]=0,\\
   E[(J_{ij}-C_{ij}/\gamma)^2]
        &=\frac{\gamma^2}{4}\big(E f_i f_j+E d_i d_j\big)
                                      + E[C_{ij}v_i v_j].           \tag{1}
 \end{aligned}
$$
这将跨两组的 Jacobian 平方和化为两类平方观测的协方差与一个先验后验核项。后两项含 $C$ 时可以调用[观测屏蔽](../box/posterior.md)。还需控制 $f_i,f_j$ 与 $d_i,d_j$ 的远项，不能将 $f_i$ 当作只读第 $i$ 枚坐标的函数。

## 证明

固定 $Z=z$，条件密度正比于 $p_0(y)e^{\gamma y\cdot z}$。对 $p_0$ 积分分部两次即得 $K^*f_i=b_i$。因先验的每个坐标绝对值确定，给定先验后的坐标平方相互独立，其分布不依赖先验。于是所有 $a_i$ 相互独立，所有 $b_i$ 也相互独立，即有 $E[f_i d_j]=E[b_i b_j]=0$。导数和积分分部可先用光滑截断，$\partial_i\log p_0=h_i-Y_i-\gamma m_i$，二阶导数由 $C,J$ 表示，所需各阶矩均由高斯混合边际和条件 Jensen 控制。

用 $\delta_i u=(Y_i-h_i)u-\partial_i u$ 表示方向 $i$ 的加权散度。直接求导，
$$
 \frac{\partial_i^2p}{p}=a_i-2\delta_i h_i,\qquad
 f_i=d_i+\frac{2}{\gamma}\delta_i v_i+\frac{a_i}{\gamma^2}.          \tag{2}
$$
第一式用 $\partial_i h_i+h_i^2=t_i$。第二式用
$\partial_i m_i+\gamma m_i^2=\gamma K Z_i^2$。对 $i\ne j$，
$E[a_i\delta_j v_j]=E[(\partial_j a_i)v_j]=0$，所以
$$
 \frac{\gamma^2}{4} E[(f_i-d_i)(f_j-d_j)]
       =E[(\delta_i v_i)(\delta_j v_j)] .
$$
在右侧先对 $i$ 再对 $j$ 分部，
$$
   E[(\delta_i v_i)(\delta_j v_j)]
           =E[(\partial_j v_i)(\partial_i v_j)-C_{ij}v_i v_j].
$$
$C,J$ 对称，代入并使用前述正交性，给出 (1)。

对两片不交坐标 $A,B$，令 $f_A=\sum_{i\in A} f_i$，其它记号类似。于是
$$
 E\|(J-C/\gamma)_{A,B}\|_{\rm HS}^2
    =\tfrac{\gamma^2}{4}
       (\operatorname{Cov}(f_A,f_B)+\operatorname{Cov}(d_A,d_B))
                      + E[v_A^{\mathsf T} C_{A,B}v_B].              \tag{3}
$$
最后一项的 $v_A,v_B$ 表示子向量。用不同格胞权亦可作双线性求和。式 (3) 中两种未知协方差没有确定符号，两项来自同一核分别直接作用和对偶作用于平方变量。
