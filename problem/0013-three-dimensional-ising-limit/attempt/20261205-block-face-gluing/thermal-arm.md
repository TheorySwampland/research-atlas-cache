# 一条接回的键产生哪两条磁臂

在有限自由图 \(H\) 中记 \(C_H(A,B)=E_H[AB]\)，其中 \(A,B\) 是系数非负的线性磁源。删去站集时，同时删去源在其中的系数。记 \(F_A^H(z)=C_H(A,\sigma_z)\)，\(V_H=C_H(M,M)\)。在缺失的物理键 \(e=\{u,v\}\) 接回以前，置 \(B_e=\sigma_u\sigma_v,\ a_e(A,B)=\operatorname{Cov}_H(AB,B_e)\)。以 \(s_e\) 记[逐键恢复](bond-restoration.md)中的正系数，故 \(\Delta C_e(A,B)=s_e a_e(A,B)\)。

## 原测度上的两个不交分量

取 \(x,u\) 两源电流与一份独立真空电流，将总图中含 \(u,x\) 的分量记为 \(U\)。定义 \(\lambda_H^{ux}(U)\) 为该分量的概率乘 \(G_H(u,x)\)；若 \(u=x\)，用两份真空并保留指定站 \(u\)。无磁通时相应权取零。它满足
\[
 \sum_U\lambda_H^{ux}(U)=G_H(u,x),\qquad
 \sum_{U\ni z}\lambda_H^{ux}(U)=G_H(u,z)G_H(z,x).                  \tag{1}
\]
后一式是在总图中沿 \(u,z\) 之间的路换源。这个权也是 Camia–Jiang–Newman 勘误式 (9) 的 \(w_U^{ux}\)。确实，给定 \(U\) 内的连通总整数，将可辨边单位着为两色并指定一色的奇边界，共有 \(2^{n-|U|+1}\) 种合法着色，其中 \(n\) 是边单位数。余图有两份自由配分。因此每项含 \((Z_{H-U}/Z_H)^2\) 乘以只依赖 \(U\) 内部的因子。[CJN 勘误，式 (8)–(9)](https://arxiv.org/abs/2611.09151) · [两电流换源](https://arxiv.org/abs/1912.07973)

写 \(A=\sum_x A_x\sigma_x,\ B=\sum_y B_y\sigma_y\)。在 \(e\) 的两种定向 \((u,v)\) 上求和，采用如下**未归一**权重
\[
 W_e^{A,B}(u,v,x,y,U,T)
     = A_x B_y\,\lambda_H^{ux}(U)\,\lambda_{H-U}^{vy}(T),
       \qquad K=U\cup T .                                            \tag{2}
\]
遇到被删端点取零。这里 \(U,T\) 不交，各自包含一条从键端到源的真实格路。两个配分比相乘给 \((Z_{H-K}/Z_H)^2\)，故交换先后揭露 \(U,T\) 不改变记录的权重，另一因子仍只在已揭分量的补图上求值。总质量为 \(a_e(A,B)\)。以下 \(\int W\) 表示对全部记录求和。

为给出总质量和四阶公式的推导，先取 \(A=B=M\)。在实磁场 \(hM\) 下写 \(L_H(h)=\log E_H e^{hM}\)、\(m_v^D(h)=E_{D,h}\sigma_v\)。对两份自旋作和、差分解，或将 CJN 式 (8)、(15) 在原点解析延拓至实场，得到
\[
 \frac{d}{dh}E_{H,h}B_e =
 \sum_{(u,v),x,U} M_x\lambda_H^{ux}(U)\,
       e^{\,2(L_{H-U}(h)-L_H(h))}\,m_v^{H-U}(h).
                                                                    \tag{3}
\]
被删去的 \(v\) 取零。令 \(D=H-U\)，\(d_v^D=-\kappa_D(\sigma_v,M,M,M)\)。式 (8) 的同一展开给 \(d_v^D=2\sum_{y,T}M_y\lambda_D^{vy}(T)(V_D-V_{D-T})\)：直接对 \(\operatorname{Cov}_{D,h}(\sigma_v,M)\) 取二阶系数即可。(3) 中的指数为 \(1-(V_H-V_D)h^2+O(h^4)\)，另一因子为 \(F_M^D(v)h-d_v^D h^3/6+O(h^5)\)。令 \(b_e=\operatorname{Cov}_H(M^4,B_e)\)，则左端的前两项为 \(a_e(M,M)h+(b_e-6V_Ha_e(M,M))h^3/6\)。逐项相等给
\[
 \int W_e^{M,M}=a_e(M,M),\qquad
 6V_H a_e(M,M)-b_e
   =\int W_e^{M,M}\,[\,6(V_H-V_D)+2(V_D-V_{D-T})\,].               \tag{4}
\]
各差值均为真实删域后的二点量。由交换两臂，总质量是两源的对称双线性式，故第一式对不同的 \(A,B\) 也成立。

## 四个不同的磁窗

用 \(1,2,3,4\) 代指四枚非负线性磁源，记 \(D_{1234}=-\kappa(1,2,3,4)\)。对 \(i<j\)，以 \(k,l\) 表示余下两标，置
\[
 \mathcal L_{kl,H}(S)=C_H(k,l)-C_{H-S}(k,l)\ge0,\qquad
 B_H=\frac16\sum_{i<j}\int W_e^{i,j}\,\mathcal L_{kl,H}(K).
\]
接回单键后有
\[
 2s_e B_H\ \le\
 \Delta D_{1234}-\sum_{ij|kl}\Delta C_e(i,j)\Delta C_e(k,l)
 \ \le\ 6s_e B_H .                                                  \tag{5}
\]
中间求和遍历三种无序配对。证明时先在精确等式 (4) 中令 \(M=\sum_i t_i M_i\)，取 \(t_1t_2t_3t_4\) 的系数并除以 \(4!\)。选择两枚臂端标签的系数是 \(1/6\)，两臂的先后次序对称化。括号中两段协方差损失分别乘 6 与 2，且都非负，其和是 \(\mathcal L_{kl,H}(K)\)。对这一系数再取上下界。最后按单键密度变化直接展开 \(D_{1234}=\sum_{ij|kl} C(i,j)C(k,l)-E[M_1M_2M_3M_4]\)，正好留下所列三个二次增量。

## 在整个恢复过程中只为访问同一站付一次费用

对于任意站 \(z\)，先揭示 \(T\)。在 \(H-T\) 中对访问 \(z\) 的 \(U\) 用 (1)，对 \(x\) 求和得到
\(G_{H-T}(u,z)F_A^{H-T}(z)\)。以 \(F_A^H(z)\) 上盖第二项，留下的总权正是将第一枚源替换成 \(\sigma_z\) 的记录。交换两臂同样处理 \(z\in T\)，得到
\[
  s_e\int W_e^{A,B}{\bf1}_{z\in K}
   \le F_A^H(z)\Delta F_B(z)+F_B^H(z)\Delta F_A(z).
\]
此处 \(\Delta F_A(z)=\Delta C_e(A,\sigma_z)\)。对任意一串接键求和，用离散乘积公式得
\[
 \sum_e s_e\int W_e^{A,B}{\bf1}_{z\in K}
 \le F_A^{\rm end}(z)F_B^{\rm end}(z)
    -F_A^{\rm start}(z)F_B^{\rm start}(z)
    -\sum_e\Delta F_A(z)\Delta F_B(z).                              \tag{6}
\]
右端只含二点函数。将每条键的命中概率先分别放到完整格再累加，会损失这一步。

删一站 \(z\) 时还有
\[
  0\le C_H(k,l)-C_{H-z}(k,l)\le F_k^H(z)F_l^H(z).
\]
给定 \(\sigma_z=+1\) 后，补图获得非负场，其截断协方差由 GHS 上盖于补图的零场值；两种固定符号的条件均值协方差为 \(F_k^H(z)F_l^H(z)\)。结合全协方差公式即证。在任意已删子图也成立。对确定集合 \(S\) 先删 \(K\setminus S\)，再逐站删 \(K\cap S\)，用 GKS 上盖势函数。联立 (6)，得到
\[
 \sum_e s_e\int W_e^{i,j}
     [\mathcal L_{kl,H}(K)-\mathcal L_{kl,H}(K\setminus S)]
       \le \sum_{z\in S} F_i^*(z)F_j^*(z)F_k^*(z)F_l^*(z),           \tag{7}
\]
星号指完整临界格。左边包括先删除其余臂段后，留在 \(S\) 内的臂段还能造成的全部损失。这一界用于[四块有限界面的临界估计](bulk-erasure.md)。
