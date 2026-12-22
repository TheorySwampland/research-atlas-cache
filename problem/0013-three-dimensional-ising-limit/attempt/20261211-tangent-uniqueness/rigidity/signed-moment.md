# 用实际零场方差控制有号磁场的每个固定矩

假定二点已选定，因而实际切线都有 $K(x,y)=A|x-y|^{-p}$，$1<p<3/2$。记 $\Delta=p/2$，$\beta=(3-p)/2$。固定 $n$，对任意切线 $X$ 和有号 Schwartz 窗 $f_1,\ldots,f_n$，有
$$
 \boxed{\quad
 |E X(f_1)\cdots X(f_n)|\le C_n\prod_{i=1}^n K(f_i,f_i)^{1/2}.
 \quad}                                                            \tag{1}
$$
因此 $X$ 从实际零场方差空间连续线性地映到每个有限 $L^q$。常数仅依赖 $A,p,n$。对于有号函数，$K(|f|,|f|)$ 可以远大于 $K(f,f)$，例如固定光滑窗乘以迅速振荡的余弦。本页给出只依赖分离点插入估计的证明。若采用任意图样的反射奇估计，则[原格次高斯上界](subgaussian.md)进一步给出 $C_n\le(C\sqrt n)^n$，并移去二点已选定的前提。

## 单腿导数和配对距离

只考虑偶数 $n\ge2$。写 $S_n$ 为分离点矩密度，$d_i=\min_{j\ne i}|x_i-x_j|$。对单条腿 $i$ 的任意固定阶 $L$ 有
$$
 |\partial_{x_i}^\alpha S_n(x_1,\ldots,x_n)|
        \le C_{n,L}\,d_i^{-L}\prod_{j=1}^n d_j^{-\Delta},
                         \qquad |\alpha|=L .                         \tag{2}
$$
这里保留每条腿自己的距离，即使其余腿另有很近的碰撞也有效。

输入是[热半群夹持的点插入][point]与[旋转递推][rotation]。两稿的平移、有限镜面反射正性、Wick 及无接触二点幂界均由实际切线继承，径向二点在此按假设使用。取单位向量 $e$ 满足每条边在 $e$ 方向的投影长度至少为其实际长度的 $c_n$ 倍。这样的方向在单位球面上至少有一半测度，可逐边并界。旋转到坐标时间，按投影次序排列标号。对标号 $j$ 使用宽度 $t_j=c_n d_j/4$ 的热夹持点插入 $T_{t_j}$，算子范数至多 $C t_j^{-\Delta}$。相邻正时间差减去两侧各 $t_j/2$ 后仍为正，故余下的平移半群均为压缩。逐点宽度可以不同，由同一宽度的乘积式在各个点吸收两边相等的多余热时间即得。现在仅将 $x_i$ 沿 $e$ 作复位移，模长小于 $c_n d_i/4$，两个相邻时间差的实部仍有余量。由全纯和 Cauchy 得 (2) 的方向导数版。它给所有分量的界，因为 $L$ 次方向导数是 $e$ 的齐次多项式，在球面上任何至少占一半测度的集合上的上确界控制系数范数。若无统一常数，可取系数归一后收敛的反例，极限非零多项式的零集却有正测度。

另一方面，Wick 上盖和 $|x_i-x_j|\ge\max(d_i,d_j)$ 给
$$
 |S_n|\le C_n\prod_i d_i^{-\Delta}
          \sum_{\pi}\prod_{ij\in\pi}
             \left(\frac{\min(d_i,d_j)}{\max(d_i,d_j)}\right)^\Delta. \tag{3}
$$
$\pi$ 遍历完全配对。后面会同时用上 (2) 的高阶导数和 (3) 的配对尺度比。

## 按各腿的最近距离和波长分解

将位置按 $d_i\asymp r_i$ 分为二幂尺度，支撑内可为每个 $i$ 指定一枚 $j(i)\ne i$，使 $|x_i-x_{j(i)}|\le C r_i$。只需切分光滑尺度函数，指定标号时可在上盖中并界。为避免最近距离本身不可微，可取
$$
      \widetilde d_i=\left(\sum_{j\ne i}|x_i-x_j|^{-2}\right)^{-1/2}
$$
作一元光滑二幂分解，它与 $d_i$ 相差至多 $n$ 所定倍数。各尺度函数之积在任意单腿 $x_i$ 上的 $L$ 阶导数至多 $C_{n,L}r_i^{-L}$。事实上对 $\widetilde d_j$ 而言，凡求导会碰到的那一项的距离都至少 $d_i$。

按 Fourier 波长 $s_i$ 作光滑二幂分解 $f_i=\sum_s f_{i,s}$，频率模长 $\asymp s^{-1}$，置
$$
          a_i(s)=s^\beta\|f_{i,s}\|_2,\qquad
          \sum_s a_i(s)^2\asymp K(f_i,f_i).
$$
最后一步只用 Riesz 核的 Fourier 乘子为常数倍 $|k|^{-2\beta}$ 和分解的有界重叠。先可令每个窗在 Fourier 端紧支并避开零频，只含有限个 $s$。

对固定的 $r_i,s_i$，把所分出的一项记为 $I(r,s)$。先说明对任意 $g_i\in L^2$ 的几何估计
$$
 \int \prod_i |g_i(x_i)|
        r_i^{-3/2}\mathbf 1_{\{|x_i-x_{j(i)}|\le C r_i\}}\,d^n x
                   \le C_n \prod_i\|g_i\|_2 .                         \tag{4}
$$
向每个 $j(i)$ 画一条有向边，每点恰有一条出边。从没有入边的顶点起逐个积分，Cauchy 给 $C\|g_i\|_2$。剩余各圈长度至少二，圈积分是相应核乘积的迹，每个核为 $|g_i(x)| r_i^{-3/2}\mathbf1_{\{|x-y|\le C r_i\}}$，Hilbert–Schmidt 范数至多 $C\|g_i\|_2$，从而得 (4)。

用 (3)、(4) 和 $3/2-\Delta=\beta$，有
$$
 |I(r,s)|\le C_n
 \prod_i (r_i/s_i)^\beta a_i(s_i)
 \sum_\pi \prod_{ij\in\pi}
             \left(\frac{\min(r_i,r_j)}{\max(r_i,r_j)}\right)^\Delta.
                                                                        \tag{5}
$$
再取 $M=\max_i(1,r_i/s_i)$。若 $M>1$，只在取到最大比的一个槽 $i$ 作分部积分。选固定充分大偶数 $L$，写 $f_{i,s_i}=s_i^L(-\Delta_{x_i})^{L/2}g_i$，由频带支撑 $\|g_i\|_2\le C_L\|f_{i,s_i}\|_2$。导数落在矩密度与光滑尺度函数上时，用 (2) 及上述尺度导数界。随后才对子图的 $j(i)$ 作并界并用 (4)，得到第二个估计
$$
 |I(r,s)|\le C_{n,L} M^{-L}\prod_i (r_i/s_i)^\beta a_i(s_i).        \tag{6}
$$
$M=1$ 时由 (5) 即得。

## 二幂尺度求和

对 (5)、(6) 取几何平均。由于 $M^{-L/2}\le\prod_i\max(1,r_i/s_i)^{-L/(2n)}$，选 $L>2n\beta$，得
$$
 |I(r,s)|\le C_n
   \prod_i 2^{-c_n|\log_2(r_i/s_i)|}a_i(s_i)
       \sum_\pi\prod_{ij\in\pi}
                 2^{-(\Delta/2)|\log_2(r_i/r_j)|}.                  \tag{7}
$$
每枚 $\pi$ 的完全匹配把求和分成若干独立的四个尺度 $s_i,r_i,r_j,s_j$ 的链。三个卷积核在二幂指标上都可和，故每条链的和至多 $C_n\|a_i\|_{\ell^2}\|a_j\|_{\ell^2}$。这就证明 (1)。对原来的 Schwartz 窗可取带通截断极限。线性场变量按协方差范数在 $L^2$ 收敛，刚证的不等式应用到两个截断的差给所有有限偶次矩的 Cauchy 性，故极限仍是原场变量。

[point]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/point-operator-rotation.md
[rotation]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-rotation-bootstrap.md
