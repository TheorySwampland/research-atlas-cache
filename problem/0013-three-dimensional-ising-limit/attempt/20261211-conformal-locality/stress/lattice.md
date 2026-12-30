# 同一磁场子列上的原自旋插入

在[磁阶公式](contact.md)中，测试的磁场尚含同一份观测噪声。本页把插入移回单份原自旋，保留所有磁接触。不用尺度协变。在给定一条实际磁场矩子列后，构造一列中心化对称张量，其物理支撑直径趋零，在该子列与所有固定阶原磁窗的混合分布极限都是[磁阶公式 (1)](contact.md)。张量不依赖所测试的磁阶和磁窗。取 $\Delta_0=0$ 时即为[本机应力子题](history.md)要求的标量平移归一化。

## 保留一次白噪声收缩

固定 $0<\delta<1/4$。令 $L=r^{1-\delta}$，把 $T_r(z)$ 在半径 $L$ 截断并重新中心化，记为 $D_r(z)$，仍保留 $W$。截断误差乘 $r^{-3}$ 后仍任意幂小。按张量分量写
$$
 A_r(z)=E_W[D_r(z)\mid X],\qquad
 \int B_r(z,u)\phi(u)\,du=E_W[D_r(z) W(\phi)\mid X] .              \tag{1}
$$
第二个是噪声的一阶 Wiener 系数。二者只读 $z$ 附近的 $X$，$B_r$ 的 $u$ 在该盒内。由 Bessel 不等式和[单元界](cell.md)，
$$
    E|A_r(z)|^2+E\int |B_r(z,u)|^2\,du\le C.
$$
$A_r$ 为偶，$B_r$ 为奇。对 $\mathscr P=\mathscr P_{\sigma_r}(\mathbf f)$，在固定支撑且 $\|f_i\|_\infty\le1$ 时有
$$
 \begin{aligned}
 E[D_r(z)\mathscr P]
     ={}& E[A_r(z)\prod_i X(f_i)]\\
       &+\sigma_r\sum_i E\left[
                  \int B_r(z,u)f_i(u)\,du\prod_{j\ne i}X(f_j)\right]
          +O_n(\sigma_r^2 L^3).                                     \tag{2}
 \end{aligned}
$$
事实上先积分盒外白噪声，再将盒内 Wick 多项式按噪声次数展开。两次以上的项由 Cauchy、磁矩上盖和每个局部噪声窗的范数 $O(L^{3/2})$ 给出余项。对于单元的体积密度，
$$
         r^{-3}\sigma_r^2 L^3
                  \le C r^{3-3\delta-2\gamma}\longrightarrow0 .
$$
一次收缩没有这一保证，故需保留第二行。这正是[带噪接缝旧稿][seam]提示的回到原源时的困难之一。

## 局部光滑逼近

固定 $r$，先在 $z=0$ 逼近 (1)。用有限个支在半径 $2L$ 盒内的光滑磁窗的有界光滑柱函数 $A$，以及
$$
       B(X,u)=\sum_{m=1}^M b_m(X)\phi_m(u)
$$
分别作 $L^2(X)$ 与 $L^2(X\times du)$ 逼近。$b_m$ 是同类柱函数，$\phi_m$ 光滑紧支于该盒。由张量积稠密性、场在开盒内的可数生成性及有限维平滑截断，可任意逼近。可取各柱函数一阶导数有界。用翻号和立方群作有限平均以保持对称，$A$ 再减均值。各中心使用同一模板平移。逼近误差为 $\epsilon$ 时，(2) 前两项的误差至多 $C_n(1+\sigma_r L^{3/2})\epsilon$，故可先取例如 $\epsilon=r^6$。

## 原格公式

在给定子列上写格距 $a=R^{-1}$，磁窗为
$$
            X_a(f)=w_a\sum_{x\in a\mathbb Z^3} f(x)\sigma_x ,
           \qquad w_a=a^3/g_{\lfloor R\rfloor}.
$$
这里用物理格点作自旋下标。格胞版本有相同磁极限。把 $X_a$ 在 $x$ 的一项删掉得 $X_a^{\setminus x}$，无论在哪个模板窗内使用都删去同一站。定义
$$
     m_x=\tanh\Big(\beta_c\sum_{y\sim x}\sigma_y\Big),\qquad
     U_x=\frac{\sigma_x-m_x}{1-m_x^2}.
$$
这是[逐站条件分部积分](../../20261202-comparator-b-d/work/exact-spin-ward-contact.md)中的因子。对不含该站的 $A',B'$，
$$
              E[U_x(A'+\sigma_x B')\mid\sigma_{\ne x}]=B'.           \tag{3}
$$
用 $\tau_z X$ 表局部坐标 $u\mapsto X(z+u)$。在每个物理格点 $z$ 取
$$
 \begin{split}
    D_{a,r}(z)={}& A(\tau_z X_a)-E A(\tau_z X_a)\\
       &+\sigma_r\frac{a^3}{w_a}
          \sum_{x\in a\mathbb Z^3}
             B(\tau_z X_a^{\setminus x},x-z)\,U_x ,\\
    T_{a,r}(H)={}&r^{-3}a^3\sum_z D_{a,r}(z):H(z).                  \tag{4}
 \end{split}
$$
这是原临界自旋的函数，无辅助报告，不含待测磁源。第二行中心化由 (3) 自动成立。支撑在半径 $2L+O(a)$ 内。

以 $\prod_i X_a(f_i)$ 测试，先在第二行对 $x$ 用 (3)。写 $X_a(f_i)=X_a^{\setminus x}(f_i)+w_a f_i(x)\sigma_x$。奇数个 $\sigma_x$ 被选中的项贡献系数，恰选一个时给
$$
 \sigma_r a^3\sum_x\sum_i f_i(x)
      E\!\left[B(\tau_z X_a^{\setminus x},x-z)
                          \prod_{j\ne i}X_a^{\setminus x}(f_j)\right].
$$
其余奇数项在固定 $r$ 下为 $O_{r,n}(w_a^2)$，因为 $a^3$ 乘求和格数有界，模板有界，磁矩一致有界。把 $X_a^{\setminus x}$ 换回 $X_a$ 至多花 $O_{r,n}(w_a)$，由固定模板的一阶界。令 $a\downarrow0$，$w_a\to0$，得到 (2) 第二行的模板版，系数不多不少。第一行直接由磁场矩收敛和均匀可积性得到。对 $z,x$ 的 Riemann 和可同时取极限，因固定模板和固定光滑测试平移在每个有限矩范数内一致连续，由磁场二点的有界支撑半范数及 Wick 上盖即得。

## 同列慢缩

取 $r_j=2^{-j}$。对每个 $j$ 固定以上模板。固定 $j,n$ 和紧支撑盒时，(4) 向 (2) 的**模板版**收敛在 $\|H\|_{C^1},\|f_i\|_{C^1}\le1$ 上一致。确实，这些集合于一致范数下预紧，(3) 先消去 $w_a^{-1}$，随后所有配对对测试的一致范数都有独立于 $a$ 的上盖，常数允许依赖 $j,n$。因此可在原磁场子列上选择递增的序号阈值 $N_j$，在阈值后模板版误差至多 $2^{-j}$，同时适用于 $n\le j$、支撑在半径 $j$ 的盒及上述单位球，并要求 $a\le r_j^2$。在 $[N_j,N_{j+1})$ 使用第 $j$ 份模板。取该列的**所有**网格即可，无需再抽磁场子列。由 (2) 的余项及[磁阶公式的分布界](contact.md)得到任意紧支联合光滑测试下的混合分布收敛。联合测试可按该稿的 Fourier 展开归约到乘积测试，所需一致有界性由同一单位球上的估计给出。

以另一固定探针的标准差归一磁场，只需在每个磁腿作同一确定单位换算，张量不变。若从已知探针归一化的场律收敛子列出发，单位轴距的离对角二点由[二点差分与局部收敛](../field/base.md)唯一识别，换算系数因此收敛。这里没有要求有界格点范围或普通概率二阶矩收敛。时间反射分离时，(4) 中第二行在不含同点磁源的孤立插入处由 (3) 精确消失；这允许另行检验反射范数。

[seam]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-scale-path/work/observed-seam.md
