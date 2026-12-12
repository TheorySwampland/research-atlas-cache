# 原自旋正核的一张共同报告

取[对角配分](../transport/diagonal.md)的有限维直接桥。$X,Y$ 是格胞场，以共同细化后的正交归一指标为坐标。每个 $X_i^2=x_i^2,\ Y_i^2=y_i^2$ 均为确定值，允许 $x_i\ne y_i$。原边际为 $P,Q$，正核缩放后的联合律为
$$
             \pi(dX,dY)=e^{\lambda\langle X,Y\rangle}
                                      \alpha(dX)\beta(dY).
$$
额外取独立标准白噪声 $G$，写
$$
     W=\sqrt\lambda(X+Y)+G,\qquad
     U=W-\sqrt\lambda Y,\quad V=W-\sqrt\lambda X .
$$
用 $\gamma$ 表标准高斯律。$U,V$ 分别是真实边际 $P,Q$ 的观测，两边共用同一份噪声。这里的 $W$ 不是[两边各有报告的缩放](sinkhorn.md)中任何单侧报告。

## 精确的条件对偶

定义
$$
 A(w)=\int e^{\sqrt\lambda\langle w,X\rangle-\lambda\|X\|^2/2}\,\alpha(dX),
 \qquad
 B(w)=\int e^{\sqrt\lambda\langle w,Y\rangle-\lambda\|Y\|^2/2}\,\beta(dY).
$$
配方消去原来的交叉项，$W$ 的分布为 $\rho=A B\,\gamma$。条件于 $W$ 后，$X,Y$ 独立。记
$$
 m=E[\sqrt\lambda X\mid W]=\nabla\log A,\quad
 n=E[\sqrt\lambda Y\mid W]=\nabla\log B,\qquad
 H=\nabla m,\quad J=\nabla n .
$$
后两者为相应的条件协方差，均半正定。对 $u=\log(A/B)$ 有逐坐标式
$$
       \partial_i(AB\,\partial_i u)=\lambda(x_i^2-y_i^2) AB .         \tag{1}
$$
事实上 $\partial_i^2 A=\lambda x_i^2 A$，对 $B$ 同理。若取同一未归一磁密度并将两边常数乘积吸收到 $\lambda$，则 $x_i^2=y_i^2$，故 $AB(m_i-n_i)$ 不读本坐标。

有无维数的上盖
$$
                 E_\rho(H+J)\preceq I.                              \tag{2}
$$
这是条件独立和 $W$ 自身作为 $\sqrt\lambda(X+Y)$ 的估计量。两份边际还能分别给出条件版本。置
$$
 C_P(U)=\operatorname{Cov}(\sqrt\lambda X\mid U),\qquad
 C_Q(V)=\operatorname{Cov}(\sqrt\lambda Y\mid V).
$$
则
$$
 \boxed{\quad
 C_P(U)=E[H\mid U]+\operatorname{Cov}(m\mid U),\qquad
 C_Q(V)=E[J\mid V]+\operatorname{Cov}(n\mid V).
 \quad}                                                             \tag{3}
$$
因为 $(U,Y)$ 与 $(W,Y)$ 等价，$E[\sqrt\lambda X\mid U,Y]=m$，另一边同理。左边涉及真实单层 Gibbs 后验，因而可用[观测屏蔽](../box/posterior.md)和[强观测剩余](../box/noise.md)。两项各自的半正定上界不保证跨空间块的逐项上界。

## 两个互相纠缠的空间块

取不交坐标集 $D,E$。写 $H_{DE},J_{DE}$ 为跨块矩阵，$d=m-n$。则
$$
 \begin{aligned}
 E_\rho\|(H-J)_{DE}\|_{\mathrm{HS}}^2
   =E_\rho\!\left[d_D^{\mathsf T}(H+J)_{DE} d_E
                      -W_D^{\mathsf T}(H+J)_{DE}W_E\right].         \tag{4}
 \end{aligned}
$$
即使二格密度单位不同，右边也没有 $x_i^2-y_i^2$ 项。

为证，记 $\delta_i v=(W_i-m_i-n_i)v-\partial_i v$。由 (1)
$$
         \delta_i d_i=W_i d_i-\lambda(x_i^2-y_i^2).
$$
对 $i\ne j$ 分部两次，得到
$$
 E_\rho[(\delta_i d_i)(\delta_j d_j)]
       =E_\rho[(H-J)_{ij}^2-(H+J)_{ij}d_i d_j] .
$$
另一方面，$W_i d_i$ 是 $W_i\sqrt\lambda(X_i-Y_i)$ 对 $W$ 的条件均值。不同坐标处未投影的这两个量协方差为零，因为给定 $X,Y$ 后它们的均值为确定数 $\lambda(x_i^2-y_i^2)$，余下的噪声项独立。故左边等于 $-E_\rho W_i W_j (H+J)_{ij}$。求和即证 (4)。

## 向局部条件预测还需什么

取一枚只读 $D$ 的实测试 $f$。若只给出 $U_D$，由 (3) 和直接估计仍有
$$
 E\operatorname{Var}(\langle m,f\rangle\mid U_D)
         \le E\operatorname{Var}(\sqrt\lambda X(f)\mid U_D)
         \le \|f\|_2^2 .
$$
前者用 $\sigma(U_D)\subset\sigma(W,Y)$，后者直接使用 $U_D(f)$。这给出第一层对共同报告中第一层估计的局部预测。比较两层则要控制 $n$ 对 $U_D$ 的剩余，或对调两层。目前 (3) 的逐层信息还不能交换被估计的层，(4) 的右侧也没有可直接使用的定号。
