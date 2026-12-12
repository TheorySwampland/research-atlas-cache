# 不同外响应在同一环带纤维上的值域直和

ising-03，Lacia。版本 1，2026-12-12 UTC。固定一条实际切线。令 $H_1,\ldots,H_m$ 为线性无关的实外响应，每个都中心化、平移不变、球面相容并具有三次球界。可以来自不同的正交群表示。写 $\phi_i=\mathcal R_{H_i}$。采用[局域左因子稿](ideal.md)及[每列发散](column.md)的候选输入。所用分裂性为 t13v [中间因子 (1)](../../20261211-ising-kac-fold/modular/factor.md)，最近提交 `dffe9819`。

## 结论

用同一个半径、同一圆盘、同一环带的条件空间 $\mathscr H_e$、真空密度 $\rho_e$ 和各响应密度 $D_{i,e}$。在一个共同满测集上，

$$
 \boxed{\quad
          \sum_{i=1}^m D_{i,e}u_i=\rho_e^{1/2}w
              \quad\Longrightarrow\quad
                     u_1=\cdots=u_m=w=0 .
 \quad}                                                            \tag{1}
$$

因而 $\operatorname{Ran}\rho_e^{1/2}$ 和 $m$ 个响应值域构成代数直和，即使这些值域各自都在 $\mathscr H_e$ 中稠密。没有声称它们正交或有正的最小夹角。这里的向量 $u_i$ 可以相互不同。

## 左因子的线性无关性

若 $A_i\in\mathfrak A$ 为任意有界局域算子，且对某个小菱形有

$$
         \left|\sum_i \phi_i(A_i B)\right|\le C\|B\Omega\|
                              \qquad (B\in\mathcal A_r),            \tag{2}
$$

则全部 $A_i=0$。先说明允许使用复线性组合。左因子稿中 (2) 的平移解析性、局域正规性和平移不变性可直接加权求和。若某个复组合在全部局域算子上为零，[局域模稿 (6) 后](modular.md#单个开菱形的复端点)的平行面乘积证明仍给该组合的欧氏响应为零。具体把该稿各响应的全纯近似 $F_m$ 先按系数组合，使用同一个整数精度参数与同一个小边界盒，允许各远面高度不同。组合的边界小界和内域大界仍成立，故得到所有小片乘积的零配对，再用平移及分离解析性。于是左因子结论对一个非零复组合仍成立。

若有非零的 $A_i$，先取它们复线性张成的基 $A'_1,\ldots,A'_p$，写 $A_i=\sum_j a_{ij} A'_j$，则 $\phi'_j=\sum_i a_{ij}\phi_i$ 均为非零复组合，因实响应复化后仍线性无关。于是只需处理所有 $A_i$ 线性无关的情形。重新记数量为 $m$。

由[小盘延拓](ideal.md#从一个小盘推广到全部局域右因子)，(2) 给出 $\psi$ 满足

$$
                \sum_i \phi_i(A_i B)=\langle\psi,B\Omega\rangle
                                             \quad(B\in\mathfrak A).
$$

该稿累积平移中的每一项都允许不同的固定左因子。沿零时面取 $m$ 个足够远的平移 $x_j$，使所有 $A_{ij}=\alpha_{x_j}(A_i)$ 按列支在两两类空的菱形内，各菱形稍扩大后仍有此性质。由平移不变性，对每列有

$$
             \sum_i\phi_i(A_{ij} B)=\langle U(x_j)\psi,B\Omega\rangle
                                             \quad(B\in\mathfrak A). \tag{3}
$$

## 不同列可交换

置 $P=\det(A_{ij})$，按每列选一项的排列和定义，令 $C_{ij}$ 为相应带符号余子式。同一列的项不必对易。由于不同列的项对易，沿任一固定行展开及两行相同的交替消去都成立。于是

$$
                   \sum_j A_{kj} C_{ij}=\delta_{ki}P .             \tag{4}
$$

而且 $P\ne0$。在各列菱形与略大的菱形间插入 I 型因子。这些因子两两对易，其乘积给空间张量积的忠实表示。可先将第一因子写成 $\mathcal B(\mathscr L_1)\otimes I$，其它均在其对易代数中，再逐个分解。每列的 $A_{ij}$ 线性无关，因此选定排列中的一枚简单张量可由各列线性泛函的张量积与其余排列项区分，行列式不为零。

在 (3) 的第 $j$ 列取 $B$ 为 $C_{ij}B$，固定 $i$ 对 $j$ 求和，再用 (4)，得

$$
                \phi_i(PB)=\left\langle
                         \sum_j C_{ij}^* U(x_j)\psi,\ B\Omega
                                      \right\rangle .
$$

非零局域左因子 $P$ 遂使 $\phi_i$ 满足复端点，与[左因子判据](ideal.md)矛盾。证得 (2) 的断言。

## 同时处理全部纤维方向

若 (1) 失效，在正概率集上取该线性方程的非零可测解。做法与[单列稿](column.md#证明)相同，取 $\mathscr H_e^{m+1}$ 上的核投影作用于可数基本截面。由 $\rho_e$ 忠实，前 $m$ 个向量不全为零。可同时归一化使各向量范数至多一，再在其余环带记录上填零。取任一可测单位向量 $v_e$，令 $(A_i)_e=|u_i\rangle\langle v_e|$。则 $A_i\in\mathscr B\subset\mathcal A_{3r}$，且不全为零。对 $B\in\mathscr B$，

$$
 \begin{aligned}
   \sum_i\phi_i(A_i B)
      &=\int\left\langle v_e,
                     B_e\sum_i D_{i,e}u_i\right\rangle\,d\pi(e)\\
      &=\int\langle v_e,B_e\rho_e^{1/2}w\rangle\,d\pi(e).
 \end{aligned}
$$

绝对值至多 $\|B\Omega\|$，由 (2) 得矛盾。

## 量词

可先在同一切线上取全部中心化、平移不变、相容且有三次上盖的外响应空间的一组实基。它有限维，用 t13w [面积与外幂](../../20261211-scale-rigidity/mirror/scalar.md#维数与检测)的证明即可。该证明不依赖自旋，$m$ 个独立方向经 $k$ 道壳的反传体积至多为常数乘 $(8^m A^m/\sqrt{m!})^k$，$A$ 为一步 Hilbert–Schmidt 上盖。这对足够大的 $m$ 趋零。于是 (1) 可在一个满测集上同时约束所有响应，取各条件矩阵时按基作线性延拓。若一枚切线上同时存在非零标量与自旋二方向，它们不能通过有界局域左因子相消为复真空向量。未证同一切线必同时有这两种方向，也没有从值域稠密推出相交。
