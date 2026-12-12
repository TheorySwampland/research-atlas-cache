# 相对位移谱在不变测度上的约束

ising-04，Lacia。沿用 [仿射稿 (1)–(3)](affine.md)、[斜率稿 (1)–(10)](../slope.md) 及其中所引候选输入。取题定模型的实际磁切线，在 $P_X(1)=1$ 的压强单位下工作。若 Comparator C 失败，按 [07 端平均稿 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md) 取无尺度律开集 $\mathcal U$ 上的非零伸缩不变 Radon 测度 $\mu$。允许 $\mu(\mathcal U)=\infty$。

## 必要条件

在每条切线的剂量一上，记 $E=P'_-(1)$，$e,p$ 为 [纵横谱 (1)](spectrum.md) 的两份正测度总量，$W=E-e-4p/3$。沿用斜率稿的 $g=1/P'_+(1), T=\partial g, m=g\mu+T/3$，设 $m=m_a\mu+m_{\rm sing}$。则
$$
     \boxed{\qquad
        \overline{\int}_{\mathcal U}
           \left[1-\frac{1+e+4p/3}{E}\right]d\mu >0 .
     \qquad}                                                       \tag{1}
$$
上积分约定为正部不可积时取正无穷。更精确地，若正部可积，$T$ 的总变差有限，整个被积函数绝对可积，且
$$
 \begin{aligned}
   \int_{\mathcal U}g(W-1)\,d\mu
      &=\int_{\mathcal U}g\left(W-\frac{g}{m_a}\right)d\mu
           +\frac19\int_{\mathcal U}
                      \left(\frac{dT}{dm}\right)^2 dm .             \tag{2}
 \end{aligned}
$$
第一项处处按几乎处处的严格正量取值，第二项包含 $m_{\rm sing}$ 的全部质量。故若能把 (1) 的上积分压到零，就可推出完整 C。尚未获得此上盖。

## 点态和奇异部分

谱质量作为切线的 Borel 函数可由 [谱稿 (1)–(3)](spectrum.md) 的低频系数与 $E$ 读出。具体地，固定盒紧支速度的二次型先由单层密度沿速度路径的差商在白噪下计算，密度以混沌的有限投影及有限阶逼近。各固定项只用磁矩对固定光滑窗的积分和坐标换元，故为 Borel。送域到无穷，再按 [仿射稿 (6)–(7)](affine.md) 或乘子分片式取低频极限即可。

沿轨道用单调函数几乎处处可微和不变性，[斜率稿 (9)–(10)](../slope.md) 给 $\mu$ 几乎处处
$$
         E=1/g,\qquad V=m_a/g^3,\qquad m_a\ge g^2>0.
$$
其中 $V$ 是 $u\mapsto P_X(e^u)$ 在零的二次展开系数按二阶导数计。按 [仿射稿 (2)](affine.md)，
$$
                         W>g/m_a                                  \tag{3}
$$
在该满测集成立。在局部有限测度意义下，遂有
$$
    g(W-1)\mu
       =g(W-g/m_a)\mu -T/3+
                      \tfrac19(dT/dm)^2 m .                        \tag{4}
$$
绝对连续部分由 $g(g/m_a-1)=-(m_a-g)+(m_a-g)^2/m_a$。奇异部分右侧最后两项互消。式 (1) 的被积量正是左侧密度。

## 消去导数

若左侧密度正部不可积，(1) 已成立。否则，由 (3)–(4)，$T^-/3\le [g(W-1)]_+\mu$，所以 $T^-$ 有限。对固定 $b>0$，写
$$
                 D_b g=(g\circ\sigma_b-g)/b .
$$
取沿轨道光滑的非负紧支测试，按不变性和分布微分，$D_b g\,\mu$ 是 $T$ 沿 $-s$ 的推前对 $0\le s\le b$ 的平均，故其负部总质量至多 $T^-(\mathcal U)$。可先对连续紧支测试作轨道光滑逼近，此等式遂为 Radon 测度恒等式。

为控制无穷总质量下可能的边界项，选连续两点读数 $G$，使在每个尺度协变点 $X$ 有 $G(X)=1/P'_X(1)$ 且 $\int D_bG\,d\mu=0$，差分绝对可积。一个取法是令 $f_1,f_2$ 为不交非负非零光滑紧支实窗，$f_j^{(2)}=2^{-3}f_j(\cdot/2)$，取
$$
 G(X)=\frac13\left(3+
   \frac{\log\!\big(E_X[X(f_1^{(2)})X(f_2^{(2)})]/
                        E_X[X(f_1)X(f_2)]\big)}{\log 2}\right).
$$
两点比与单位无关，故可用 [单位压强稿 (7)](../gradient/flow.md)。在尺度协变点维数为 $\Delta$，有 $P_X(t)=t^{3/(3-2\Delta)}$，得所需值。

即使 $g$ 在其它点不连续，$g-G$ 趋近尺度协变紧集时也一致趋零。若切线列趋于该集中的一点，由 [双层压强连续性](../gradient/layer.md) 与凸性，左右差商夹住 $P'_+(1)$，极限的压强在一处可微。故有上述收敛。于是 $u=g-G$ 的截断 $u_\epsilon=\operatorname{sgn}(u)(|u|-\epsilon)_+$ 为有界紧支 Borel 函数。不变性给 $\int D_b u_\epsilon\,d\mu=0$。其差分正负部在 $\epsilon\downarrow0$ 时分别单调增加到原差分的正负部。因 $D_bu$ 的负部可积，得 $D_bg$ 绝对可积且积分为零。因此
$$
               \|(D_b g\,\mu)^+\|\le T^-(\mathcal U).
$$
送 $b\downarrow0$ 取局部弱极限，得 $T^+(\mathcal U)\le T^-(\mathcal U)<\infty$。此时可直接将前面的推前平均等式作用于整个 $\mathcal U$，得到 $T(\mathcal U)=0$。将 (4) 积分，除去已知有限的 $T$，右侧其余两项皆为正测度，故同时有限并得 (2)。由 $\mu$ 非零与 (3) 的严格性得到 (1)。

**边界。** 式 (1) 保留正部不可积的可能性。对 $\mu$ 无穷的情形不可将分式分开后分别积分。该关系是若 C 失败时所需的必要条件，尚无反向不等式。
