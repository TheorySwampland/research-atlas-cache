# 单坐标的三次中心矩与两种插入的关系

取[伴随表示检验](adjoint.md) 的同一多重态及第九轴，假设 $W$ 有正指数矩。全局多项式操作按[四极矩三次矩证明](moment.md#另一个-clifford-分量) 用局部椭圆估计保证。对 $i\le8$，$K_\pm=H_{\rm ad}\mp L_9$ 有同一精确公式
\[
 \boxed{\quad (X_iW)^*(K_\pm-E)^3 X_iW
       =N[\,r^2+3G_{99}\,]_W .\quad} \tag{1}
\]
右边完全不依赖横向轴 $i$。特别地，$\eta_\pm$ 的三次中心矩为 $4N\langle r^2\rangle_W/3$。

## 消去横向轴

记 $D=[X_9,\,\cdot\,]/i$ 为颜色实反对称矩阵，$L_9=iD$，令 $U=p_i\pm D x_i$，则
\[
 (K_\pm-E)X_i W=-i U W .
\]
这里 $U$ 是列，各实分量自伴。故左边三次矩为
\[
 \frac12\sum_a [[U_a,[h,U_a]]]_W
       \ \mp\ i\sum_{a,b}[U_a D_{ab}U_b]_W . \tag{2}
\]
双交换子使用环境空间原微分式，只有求和后才压回单态。第一项中，两个动量给 $\Delta_{x_i}V_B/2=N\sum_{j\ne i}G_{jj}$，因 Yukawa 项是线性的，且伴随 Casimir 为 $2N$。两次 $Dx_i$ 给 $\frac12\sum_a|\nabla (Dx_i)_a|^2=N(G_{99}+G_{ii})$。交叉项为零，一项是对易乘子，另一项由 $\sum_a\partial_{x_i^a}(Dx_i)_a=\operatorname{tr}D=0$ 消去。第二项中 $U$ 与 $D$ 的各系数可交换，且 $[U_a,U_b]=\pm2iD_{ab}$，故贡献为 $\sum D_{ab}^2=2NG_{99}$。相加即为 (1)。取输入归一化迹时，每个 $\langle G_{ii}\rangle_W=\langle r^2\rangle_W/9$。

## 费米插入与坐标插入

本节以 $\beta_X$ 记[单坐标检验](adjoint.md#谱界) 的符号测度，以 $\kappa$ 记[有界费米插入](fermion.md#八超荷谱分量) 的符号测度。下列等式还解释了两种方法为何给出相同的 $N^{-1/3}$ 能量尺度，
\[
 d\kappa=E\,d\beta_X,\qquad
 d\xi_+-(\lambda-E)d\eta_+
     = \frac{2E}{E-\lambda}\,d\kappa\quad(\lambda\ne E).
 \tag{3}
\]
第一式包括同能层，该处二者皆为零。第二式不杀掉 $\xi_+$ 的可能同能质量，故特意只写在其余谱上。

沿用单坐标证明，取 $w=\gamma^i v$，$v\in S_+$ 为实单位旋量。由 $[Q(v),X_i]$ 的公式，费米列为坐标列的左右超荷差乘 $i$。在不同能量的矩阵元间，[变换公式](transition.md#不等能矩阵元) 使 $s$ 变为 $-s$、$e_i$ 变为 $w$，并给系数 $\sqrt{\max(E,\lambda)}\sqrt{1-t}$，其中 $t=\min(E,\lambda)/\max(E,\lambda)$。反向取伴随时的相位不影响 Gram 矩阵。因而费米列参数 $(x_0,x_8)$ 是坐标列对应参数乘 $|\lambda-E|$。代入两种谱密度式即得 (3)。零能侧用 $t=0$ 单独代入也成立。于是
\[
 \int d\kappa=\frac1{12},\qquad
 \int(\lambda-E)\,d\kappa=0,\qquad
 \int(\lambda-E)^3\,d\kappa=0,\qquad
 \int_{\lambda\ne E}\frac{d\kappa}{E-\lambda}
        =-\frac{\xi_+\{E\}}{2E}. \tag{4}
\]
中间两式分别来自横向单坐标一阶和三阶矩与轴无关。末式对 (3) 积分，用 $\int d\xi_+=\int(\lambda-E)d\eta_+=d_N/2$。绝对收敛也由 (3) 成立。负号方向同理。

下面给出一个代价很小的可检验符号限制。以 $x=(\lambda-E)/E$ 为变量，$\kappa$ 在 $-1\le x<0$ 上非负。其正部在 $x>0$ 必非零，否则一阶矩不能为零。若 $-1\le x<0$ 上没有响应，则高侧必须变号，且不能只在单个分界点左右各有固定的相反符号。确实，对任意 $b>0$，有 $\int x(x^2-b^2)d\kappa=0$。若只有一次变号且分界点为 $b$，则被积测度同号，只能集中在 $b$，与一阶矩及总质量矛盾。存在低侧响应时这套论证并不排除处处非负，例如在 $x=\pm1/2$ 各取质量 $1/24$，另取 $\xi_+\{E\}=0$ 即满足 (4)。
