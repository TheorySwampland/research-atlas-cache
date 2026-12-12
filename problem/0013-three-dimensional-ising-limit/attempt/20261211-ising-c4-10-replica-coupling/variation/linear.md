# 在同一格距处线性化配平观测

本页限于有限表，不需要临界输入。取等律的独立两层，在同一张铁磁 Ising 图读正权乘自旋 $X_i,Y_i$，对应站的乘数两边相同。可有隐藏站点。取
$$
      S_i=(X_i+Y_i)/\sqrt2,\quad D_i=(X_i-Y_i)/\sqrt2,
              \quad F=\sum_i f_i S_i,\qquad f_i>0.
$$
每站 $S_i D_i=0$。以 $Q=U(X)-U(Y)$ 表原表上一个有界的反对称扰动，$U$ 翻号偶。先验改为 $e^{\epsilon Q}$ 乘原先验再归一。若需在 $\epsilon\ne0$ 的试验上使用正关联，另要求扰动后各层仍为铁磁 Ising 的观察边际，例如改变严格正的图键。本页线性方程只用 $\epsilon=0$ 时的正关联。

## 参考热核

在标准布朗参考律 $\mathbb W$ 下，$Z_t$ 的可见坐标彼此独立。写
$$
 L(t,z)=\exp(z\cdot D-t|D|^2/2),\quad
 P(t,z)=E L(t,z),\quad A_i(t,z)=E[F S_i L(t,z)],\quad
 G(t,z)=E[F Q L(t,z)] .
$$
这些函数及其各阶空间偏导沿 $z=Z_t$ 都是鞅。初值 $G(0,0)=0$。$A_i$ 只在 $D_i=0$ 的表项上有贡献，故
$$
                \partial_i A_i=0,\qquad A_i(t,z)>0 .               \tag{1}
$$
具体地，给定整个 $D$，仍为自由的 $S$ 符号在两份图一致的站上服从零场双倍键 Ising。若只观测部分站，先在全图按 $S,D$ 分区，再给定分歧域的符号。另一个域的符号是零场铁磁。故 $E[F S_i\mid D]\ge0$，且在 $D_i=0$ 上由 $f_i E[S_i^2\mid D]$ 下盖。整表 $D=0$ 概率为正，给出 $A_i$ 的确定正下界，可依赖该有限表。无限格有限边际以自由耗尽证明同一条件不等式。

## 线性观测方程

沿用[正交补全](../clock/completion.md)的闭环，写观测方向为 $V_i^\epsilon=\cos\theta_i^\epsilon D_i-\sin\theta_i^\epsilon S_i$。有
$$
     \tan\theta_i^\epsilon=E_t^\epsilon[F D_i]/E_t^\epsilon[F S_i] .
$$
在等律时 $\theta_i^0=0$。用 $u_i$ 表零处的角度导数。若 $B_i(t)=\int_0^t u_i\,dZ_i$，则
$$
 \boxed{\quad
    A_i u_i=\partial_i G-\sum_j(\partial_i A_j) B_j,\qquad
    G=\sum_j A_j B_j .
 \quad}                                                           \tag{2}
$$
函数均在 $(t,Z_t)$ 取值。第二式是随机等式，$B$ 不只依赖单个末值。

先从有界停时内的线性化说明第一式。在[参考似然 (1)](../limit/transport.md)中取导，信号平方的导数是 $-2u_i S_iD_i=0$。故先验乘路径似然的变分是 $L(t,Z_t)(Q-\sum_i B_i S_i)$。对正切比的分子取导给 (2) 第一式。在给定有限图与有限时段上，这个求导可先把未归一表的向量限制于一个紧集，正切比的分母留出正下界。截断后系数的前两阶导数有界，两个解之差的二阶、四阶最大矩分别为 $O(\epsilon^2),O(\epsilon^4)$，由布朗积分最大值界和 Grönwall 即得。减去线性变分的余项同法有 $O(\epsilon^4)$ 的二阶最大矩。送紧集增大得到局部依概率导数。没有断言去停时后可交换任意期望与导数。

也可将第一式直接定义为线性方程。因 $\partial_i A_i=0$，$d(A_i B_i)$ 中没有交叉漂移，故第一式和初值给出第二式。为核实无爆破和全部有限时段的矩，置 $C_i=A_i B_i$，$H_i=A_i u_i$。方程等价于
$$
 \begin{aligned}
 H_i&=\partial_i G-\sum_j C_j\partial_i\log A_j,\\
 dC_i&=C_i\nabla\log A_i\cdot dZ+H_i\,dZ_i,\quad C_i(0)=0.
 \end{aligned}                                                     \tag{3}
$$
各 $\partial_j\log A_i$ 是以 $F S_i$ 先对 $D$ 条件化的正权计算的 $D_j$ 均值，绝对值有界。$\partial_i G$ 为有限个指数鞅的线性和，故 (3) 有唯一全局解，在任意有限时段有一切有限阶最大矩。由 (1) 的有限表下界可传给 $B,u$。

## 磁标下的鞅与对称增量

定义标记 $i$ 的记录律 $\mathbb P_i$，在时刻 $t$ 对参考律的密度为 $A_i(t,Z_t)/A_i(0,0)$。等价地，先按 $E[F S_i\mid D]/A_i(0,0)$ 定权抽 $D$，再看漂移 $D$ 的布朗记录。$D_i=0$，因而记录的第 $i$ 项是独立于其余记录的标准布朗运动。由 (2)，$H_i$ 为参考鞅，给出
$$
  \begin{aligned}
    K_{ij}&=\partial_{ij}G-\sum_l B_l\partial_{ij}A_l
                       -u_j\partial_i A_j-u_i\partial_j A_i,\\
    d u_i&=\sum_j \frac{K_{ij}}{A_i}
                 \left(dZ_j-\partial_j\log A_i\,dt\right)
                         \qquad(\mathbb P_i).
  \end{aligned}                                                     \tag{4}
$$
第一行对称。核对 $H_i$ 的漂移时，$B_l$ 与 $\partial_i A_l$ 的交叉项含 $\partial_{li}A_l=0$。再用鞅比的公式即得第二行。等价地，用 $u_i=H_i/A_i$，有限时段的可积性由 (3) 给出。故
$$
 \boxed{\quad
  \sum_i A_i(0,0)E_i[u_i(T)^2-u_i(0)^2]
      =\int_0^T E_{\mathbb W}\sum_{i,j}\frac{K_{ij}^2}{A_i}\,dt .
 \quad}                                                           \tag{5}
$$
也可各行另乘确定非负权。此处的矩界只在固定有限表成立。

## 直接作用在差报告上

令 $\psi$ 是光滑有界函数，一阶导数有界。在固定差报告 $D+W_T/T$ 中 $W_T$ 独立于原表。由 (2) 第二式和布朗分部积分，
$$
 \boxed{\quad
 E[FQ\,\psi(D+W_T/T)]=
  \sum_i A_i(0,0) E_i\left[
       (\partial_i\psi)(Z_T/T)\,\frac1T\int_0^T u_i(t)\,dt
                                   \right].\quad}                  \tag{6}
$$
确实左边是 $E_{\mathbb W}G\,\psi(Z_T/T)$。换成 $\mathbb P_i$ 后，条件于其余各条记录，第 $i$ 条仍是独立布朗。对这个坐标上的一维末值函数用热半群鞅表示，与 $\int u_i\,dZ_i$ 配对即给等式。也可先用可预测阶梯过程证明再取平方均方极限。由 (4)，$E_i u_i(t)^2$ 非减，故右边受
$$
  \left(\sum_i A_i(0,0) E_i (\partial_i\psi)(Z_T/T)^2\right)^{1/2}
  \left(\sum_i A_i(0,0) E_i u_i(T)^2\right)^{1/2}                  \tag{7}
$$
上盖。$Q$ 含一个单层扰动，等式在同一格距下评估。把真实伸缩的变化压到 (7) 的第二项，或直接估算 (6) 右侧，还须另行论证。
