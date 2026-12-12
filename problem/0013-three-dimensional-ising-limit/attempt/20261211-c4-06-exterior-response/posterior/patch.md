# 任意非对角紧集上的面位移双侧界

**ising-06，Lacia，版本 1。** 采用[有限环带公式 (1)–(2)](annulus.md)及其上游候选输入，另用 `8b9f2f17` 的 [03 位移与磁矩 (1)][score]。以下在相同面坐标中比较，允许实际磁切线随序列变化。

## 结论

取水平面 $P=\mathbb R^2$，$H=\dot H^{1/2}(P)$，$\mathcal H=H\otimes H$，均为实 Hilbert 空间。给定紧集 $K\subset (P\times P)\setminus\{x=y\}$，可先换成它和转置的并集。写 $w_{\rm s}(x,y)=(w(x,y)+w(y,x))/2$，$\pi_X$ 为实际切线 $X$ 的水平真面律，$\mathscr C_X$ 为 [03 双法向位移][score]。则有 $c_K,C_K>0$，对**全部**实际切线及全部实光滑权 $\operatorname{supp}w\subset K$，
$$
 \boxed{\qquad
    c_K\|w_{\rm s}\|_{\mathcal H}
        \le \|\mathscr C_X(w)\|_{L^2(\pi_X)}
        \le C_K\|w_{\rm s}\|_{\mathcal H} .
 \qquad}                                                           \tag{1}
$$
平方范数的频率权为 $|p|\,|q|$，两个动量均为二维。这允许一份权的水平投影重叠、交错、分布在尺度不同的多个远离对角的区域。常数无需随频率、符号或分割精度改变。仍未给出 $K$ 逼近对角时的统一常数。

在固定 $K$ 内可将 (1) 直接传至该类测试的 $\mathcal H$ 闭包。若把 $K$ 整体放大 $s$ 倍，(1) 的两常数均可乘 $s^{-3}$，因为面位移的物理单位为 $s^{-2}$，$\mathcal H$ 范数为 $s$，且换单位后的场仍是实际切线。

## 紧性与检验量

按对称性只需取 $w=w_{\rm s}$。上盖由[两盘式 (2)](tensor.md)及有限光滑分割立即得到。以下反设无统一下盖，取序列 $X_n,w_n$ 使
$$
     \operatorname{supp}w_n\subset K,\qquad w_n=w_n^\intercal,\qquad
     \|w_n\|_{\mathcal H}=1,\qquad
     \|\mathscr C_{X_n}(w_n)\|_2\to0 .
                                                                    \tag{2}
$$
在支撑有界时，$H$ 控制 $L^2$，见[两盘稿 (7)](tensor.md)。因此二元范数也控制各混合范数 $L^2_x\otimes H_y$、$H_x\otimes L^2_y$ 及普通 $L^2$。在有界支撑上 $H$ 单位球在 $L^2$ 预紧，因频率大于 $M$ 的平方质量至多 $C/M$，固定频率球上的 Fourier 限制从固定有界支撑集是 Hilbert–Schmidt。两因子使用同样论证，得 $w_n$ 在 $L^2(P^2)$ 预紧。

记 $k_n(r)=-K_{X_n}'(r)/r$，$K_X$ 为轴距一归一的磁二点。按[位移与磁矩 (1)][score]，对实光滑紧支面窗 $\varphi,\psi$，
$$
   E[\mathscr C_{X_n}(w_n)\xi(\varphi)\xi(\psi)]
          =\iint w_n(x,y) k_n(|x-y|)\varphi(x)\psi(y)\,d^2x\,d^2y .
                                                                    \tag{3}
$$
因已取对称部分，两项抵消了左端原有的因子二。固定窗乘积的二次范数一致有界。$k_n$ 在 $K$ 的距离范围上有统一正下界及有限上界，由轴上凸性、单调、严格滑动幂和固定倍率割线，见[双面 Fisher 稿 (7)](../filter/fisher.md)。取 $w_n$ 的任一强 $L^2$ 收敛子列，再取 $k_n(|x-y|)$ 在 $K$ 上的弱星子列。按 (2)–(3)，极限的乘积与全部乘积窗配对为零，且第二因子有严格正下界。故
$$
                         \|w_n\|_{L^2(P^2)}\to0 .                 \tag{4}
$$

## 单变量分割

下文用到以下两份 $H$ 等价二次型。$Q_n=Q_{X_n}$ 来自[无穷远型 (1)][infty]，有
$$
      Q_n(f,h)=\tfrac12\iint (f(x)-f(z))(h(x)-h(z))
                              J_n(|x-z|)\,d^2x\,d^2z,\qquad
                   |J_n(l)|\le C l^{-3} .
$$
按[无穷远谱下盖][lower]，$Q_n$ 与 $\|\cdot\|_H^2$ 双侧一致可比。$V_{z,n}$ 来自[有限根全局型 (1)][global]，在以 $z$ 为心、半径范围固定的紧环带上的函数上也与 $\|\cdot\|_H^2$ 双侧一致可比。

给第一变量的固定支撑区取半径 $a$ 的光滑平方分割 $\sum_i\chi_i^2=1$，中心为 $z_i$。取 $\zeta_i$ 在 $\operatorname{supp}\chi_i$ 的固定比例邻域内为一，支在 $B_{3a}(z_i)$ 中。可令两组都有共同有界重数，$\|\chi_i\|_\infty+\|\zeta_i\|_\infty\le C$，一阶导数为 $O(1/a)$。只在第一变量相乘。对取值在任意 Hilbert 空间 $E$ 的 $u$，写 $H(E)=H_x\otimes E$。有
$$
 \begin{split}
   \sum_i\big(\|\chi_i u\|_{H(E)}^2+\|\chi_i^2 u\|_{H(E)}^2
                            +\|\zeta_i u\|_{H(E)}^2\big)
           &\le C\|u\|_{H(E)}^2+C_a\|u\|_{L^2(E)}^2,\\
   \sum_i\|\chi_i u\|_{H(E)}^2
           &\ge c\|u\|_{H(E)}^2-C_a\|u\|_{L^2(E)}^2,\\
 Q_n(\zeta_i u,\chi_i^2 u;E)
           &=Q_n(\chi_i u,\chi_i u;E)+O_a(\|u\|_{L^2(E)}^2).
 \end{split}                                                        \tag{5}
$$
这里末式把标量乘积换成 $E$ 内积。前两式用半阶平方差积分，截断差的平方和至多 $C\min(1,|x-z|^2/a^2)$，乘 $|x-z|^{-3}$ 后行和有限。末式先删 $\zeta_i$，误差的两端隔 $c a$，同样行和有限。再用
$$
 (u(x)-u(z))\cdot(\chi_i(x)^2 u(x)-\chi_i(z)^2u(z))
       -|\chi_i(x)u(x)-\chi_i(z)u(z)|^2
          =-(\chi_i(x)-\chi_i(z))^2 u(x)\cdot u(z)
$$
即可。这里不需要 $J_n$ 定号。$C,c$ 与 $a$ 和 $E$ 无关，$C_a$ 可随固定分割增大。

取 $a$ 远小于 $K$ 的最小间距。在每个 $i$ 上都可取以 $z_i$ 为心的开环带 $B_i$，内外半径为只依赖 $K$ 的两个常数，使 $\zeta_i(x)w_n(x,y)$ 支于 $B_{3a}(z_i)\times B_i$。记 $E_i$ 是 $C_c^\infty(B_i)$ 在 $H$ 中的闭包，带 $V_{z_i,n}$ 的等价 Hilbert 范数。

下文的测试 $v_{n,i}$ 支在 $\operatorname{supp}\chi_i\times\overline{B_i}$，在 $\mathcal H$ 中一致有界且 $\|v_{n,i}\|_{L^2_x\otimes H_y}\to0$。由 (2)、上盖和[环带稿 (2)](annulus.md)，
$$
  \begin{aligned}
   0+o_{n,a}(1)
     &= E[\mathscr C_{X_n}(w_n)\mathscr C_{X_n}(v_{n,i})]\\
     &=2 E[\mathscr C_{X_n}(\zeta_i(x)w_n)
                           \mathscr C_{X_n}(v_{n,i})]+o_{n,a}(1).
 \end{aligned}                                                      \tag{6}
$$
符号 $o_{n,a}(1)$ 表先固定 $a$ 再送 $n\to\infty$。事实上把 $w_n$ 分为 $\zeta_i(x)w_n$、$\zeta_i(y)w_n$ 和余项。前两份依对称性相同，余项在任一端靠近 $\operatorname{supp}\chi_i$ 时为零，因 $w_n$ 在两端都靠近 $z_i$ 时已经消失。故可用该稿 (2)。对环带内的完备化读数以紧支光滑权逼近，各项由上盖连续。代入[环带稿 (1)](annulus.md)得到
$$
 \left|(Q_n\otimes V_{z_i,n})(\zeta_i(x) w_n, v_{n,i})\right|
  \le C a^\eta \|\zeta_i(x)w_n\|_{\mathcal H}
                            \|v_{n,i}\|_{\mathcal H}+o_{n,a}(1).
                                                                    \tag{7}
$$
这里 $C$ 不随 $a,i,n$ 变。

## 先去掉只在一端集中的频率

固定 $\psi\in C_c^\infty(P)$，取
$$
          u_n(x)=\int w_n(x,y)\psi(y)\,d^2y .
$$
$\|u_n\|_H\le C_\psi$，$\|u_n\|_2\to0$。在 $E_i$ 中取 Riesz 代表 $\phi_{n,i}$，使
$$
              V_{z_i,n}(h,\phi_{n,i})=\int h(y)\psi(y)\,d^2y .
$$
因为环带的半径范围预先固定，$\|\phi_{n,i}\|_H\le C_\psi$ 对 $i,a,n$ 一致。取 $v_{n,i}=(\chi_i^2 u_n)\otimes\phi_{n,i}$，即满足 (6) 前的要求。于是 (7) 左侧为 $|Q_n(\zeta_i u_n,\chi_i^2u_n)|$。用 (5) 和 $Q_n$ 的下盖，对 $i$ 求和得
$$
       c\|u_n\|_H^2
         \le C_\psi a^\eta
           \left(\sum_i\|\zeta_i w_n\|_{\mathcal H}^2\right)^{1/2}
                       \big(\|u_n\|_H+C_a\|u_n\|_2\big)+o_{n,a}(1).
                                                                    \tag{8}
$$
此处有一个单侧损失。不能先用 (5) 在 $x$ 侧断言 $\sum_i\|\zeta_i w_n\|_{\mathcal H}^2$ 有与 $a$ 无关的上盖，因为 $\|w_n\|_{L^2_x\otimes H_y}$ 尚未证明趋零。下面用另外一种分割克服。

给 $w_n$ 的第一变量先作频率切分。固定大数 $M$，写
$$
        w_n=w_n^{\rm lo}+w_n^{\rm hi},\qquad
 w_n^{\rm lo}(x,y)=\int \varphi_{1/M}(x-z)w_n(z,y)\,d^2z
$$
其中 $\varphi$ 为光滑紧支概率核。$M$ 取得充分大以留足 $K$ 的对角间隙，允许固定扩大的紧集及环带。则
$$
   \|w_n^{\rm hi}\|_{\mathcal H}\le C,\quad
   \|w_n^{\rm hi}\|_{L^2_x\otimes H_y}\le C M^{-1/2},\quad
   \|w_n^{\rm lo}\|_{H_x\otimes L^2_y}\le C_M\|w_n\|_2\to0.
                                                                    \tag{9}
$$
第一、二式由乘子 $|1-\widehat\varphi(p/M)|\lesssim\min(1,|p|/M)$。对低频项还知所有固定阶 $x$ 导数在 $L^2_x\otimes H_y$ 有一致上盖。要把 (7) 右侧改用高频项，需处理 $\mathscr C_{X_n}(\zeta_i w_n^{\rm lo})$ 与 $v_{n,i}$ 的配对。单有 $u_n\to0$ 于 $L^2$ 尚不能直接去掉这个配对，因为 $\phi_{n,i}$ 仍可能有高频。

所需的额外消去来自两份高度分离。对固定 $a,M,i$，把
$$
             z_n=\zeta_i(x) w_n^{\rm lo}
$$
以及 $v_{n,i}$ 按[环带稿的体内延拓](annulus.md#体内积分)处理。实际配对的点核由该稿 (3) 上盖，$Q_n\otimes V_{z_i,n}$ 的点核用该稿 (4) 上盖。二者都受两份 $K_\theta$ 的积控制，取固定 $0<\theta<1/2$。在第一变量上，$z_n$ 的延拓梯度限制到 $0<t<\delta$ 时，整个张量二次范数为 $O_{a,M}(\sqrt\delta)$。这是因为 $z_n$ 的一阶 $x$ 导数在 $L^2_x\otimes H_y$ 一致有界，卷积的高度导数也只需一阶导数。另一份 $v_{n,i}$ 在高度 $u\ge\delta'$ 上的延拓梯度张量二次范数随 $n$ 趋零，对每个固定 $\delta'>0$ 用 $\|v_{n,i}\|_{L^2_x\otimes H_y}\to0$ 即可。余下的 $t\ge\delta,\ 0<u<\delta'$ 中，第一端的核在固定有界区域上至多 $C_\delta u^{-\theta}$，二次算子范数至多 $C_{\delta,a}(\delta')^{1/2-\theta}$。第二端仍用通常的 Schur 上盖。依次送 $n\to\infty,\ \delta'\downarrow0,\ \delta\downarrow0$，两种配对均趋零。

因此可在 (6) 的最后一行只保留 $\zeta_i(x)w_n^{\rm hi}$。将其代入环带首项，首项又可添回低频项。这样得到 (8) 的加强版，右侧 $\sum_i\|\zeta_i w_n\|_{\mathcal H}^2$ 换成 $\sum_i\|\zeta_i w_n^{\rm hi}\|_{\mathcal H}^2$，余差允许依赖 $M$。按 (5)、(9) 后一和上盖为 $C+C_a/M$。依次送 $n\to\infty$、$M\to\infty$、$a\downarrow0$，得
$$
                    \|u_n\|_H\longrightarrow0
                      \qquad(\psi\in C_c^\infty(P)).
                                                                    \tag{10}
$$
对称性给交换两变量的同式。因此
$$
                      \|w_n\|_{L^2_x\otimes H_y}\to0 .             \tag{11}
$$
为核验，先将第一变量限制在固定有界支撑集。取 $L^2_x$ 上的一个由光滑测试限制生成的完备正交系，前 $N$ 维分量按 (10) 趋零。尾部投影从有界支撑的 $H_x$ 到 $L^2_x$ 的算子范数随 $N$ 趋零，因为该嵌入紧。与 $H_y$ 上的恒等作 Hilbert 张量积保持该范数，结合 $\|w_n\|_{\mathcal H}=1$ 即得 (11)。

## 两端同时有高频时

现在可在 (7) 中取 $v_{n,i}=\chi_i^2(x)w_n$，由 (11) 验证条件。对 $H_y$ 值的 $w_n$，(5) 首两行给
$$
    \sum_i\big(\|\zeta_i w_n\|_{\mathcal H}^2+
                          \|\chi_i^2 w_n\|_{\mathcal H}^2\big)
          \le C+o_{n,a}(1),\qquad
    \sum_i \|\chi_i w_n\|_{\mathcal H}^2\ge c-o_{n,a}(1).
$$
对每个 $i$，先用一枚固定光滑 $y$ 截断把 $w_n$ 换成 $E_i$ 值的函数。截断在 $x\in\operatorname{supp}\zeta_i$ 所对应的全部可能 $y$ 上为一，支在 $B_i$ 内，因此 (7) 的两因子都不变。截断后在 $L^2_x\otimes E_i$ 中仍趋于零。用 (5) 末式可将 (7) 左侧改为
$$
         (Q_n\otimes V_{z_i,n})(\chi_i w_n,\chi_i w_n)+o_{n,a}(1)
                     \ \ge\ c'\|\chi_i w_n\|_{\mathcal H}^2+o_{n,a}(1).
$$
对 $i$ 相加并在右边用 Cauchy，得到 $c'c\le C a^\eta+o_{n,a}(1)$。固定足够小的 $a$ 再送 $n\to\infty$，与 (2) 矛盾，证得 (1)。

## 边界

在固定非对角紧集上，(3) 已经说明单射。相应定量下盖若只用磁窗乘积，在高频上会付出各自的磁方差。上文利用两次条件协方差的配对消去了这种代价。仍未对趋近对角的核建立统一双侧界，特别没有控制沿全部距离求和的[伸缩测度平均](../../20261211-ising-c4-05/average.md)。本页没有证明 Comparator C。

[score]: ../../20261211-ising-c4-03-even-channel/plane/score.md
[infty]: ../../20261211-ising-c4-05/evolution/infinity.md
[lower]: ../../20261211-ising-c4-05/evolution/lower.md
[global]: ../../20261211-ising-c4-05/energy/global.md
