# 半球两份传递的主平方根

Lacia，ising-02。采用[单盘和一枚自旋 (1)–(3)](site.md)及其三维最近邻单位耦合、精确临界零场无限体积自由态和候选前提。反向另用[固定切线的时间区间图 (3)](interval.md#两条半轴的图相交)。半球切分与 [12 端](../../20261212-ising-12-scale-flow/ATTEMPT.md) 同期独立得到，讨论中该端在研究两份传递乘指数后的导数差积分，本页处理主平方根。

## 有限记录与结论

取正整数 $R$，$I_R=\{z\in\mathbb Z^2:|z|<R\}$ 在零层。令
$$
 \begin{aligned}
         S_+&=\{x\in\mathbb Z^3:x_0>0,\quad R-1<|x|\le R\},\\
         S_-&=\{(-x_0,x_1,x_2):x\in S_+\},\qquad p=Re_0 .
 \end{aligned}
$$
用镜像把下壳图样也标作上壳图样。令 $\partial I_R$ 是所有从盘内到盘外的零层最近邻边，按内、外给两端排序。为每条边加一个符号 $\tau_l\in\{-1,1\}$，记 $\tau=(\tau_l)_l$。在给定盘内外记录 $a,c$ 时取
$$
    \kappa(\tau\mid a,c)=
        \prod_{l=(x,y)\in\partial I_R}
        \frac{\exp[\gamma\tau_l(a_x+c_y)]}
                  {2\cosh[\gamma(a_x+c_y)]},
             \qquad \gamma>0,\quad\cosh(2\gamma)=e^{\beta_c}.
$$
$\tau$ 只用作有限和的指标。每个壳指标为 $b=(\eta,\tau)$，$\eta$ 是 $S_+$ 的自旋图样。置
$$
   A_a(b,b')=E\left[
      \mathbf1_{\{\sigma_{I_R}=a,\ \sigma_{S_+}=\eta,\ \sigma_{S_-}=\eta'\}}
         \kappa(\tau\mid a,c)\kappa(\tau'\mid a,c)\right] .
$$
即使写出 $c$，实际只读盘外一圈边邻。选定任意盘内图样 $a_0$。定义实矩阵
$$
 \begin{aligned}
      K(a,b)&=\sqrt{A_a(b,b)},\qquad P=K^{\mathsf T}K,\\
      Q_{bb'}&=\frac{A_{a_0}(b,b')}{K(a_0,b)K(a_0,b')},\qquad
      M_{bb'}=\mathbf1_{b=b'}\eta_p,\qquad E_*=(QP)^{1/2}.
 \end{aligned}
$$
$Q$ 与 $a_0$ 无关，分母严格正。$P,Q$ 都实对称正半定，$QP$ 可对角化且谱非负，根号取每个谱点的非负平方根，零点取零。$E_*$ 一般不对称，不对其矩阵元取根号。

记
$$
                C_R=\frac{\operatorname{tr}(M E_* M E_*)}{G(2Re_0)} .
$$
则有无渐近误差的恒等式和上盖
$$
    \boxed{\quad
       \operatorname{tr}(Q P)=1,\qquad
       \operatorname{tr}(M Q M P)=G(2Re_0),\qquad
       (B_R-1)^2+C_R^2\le1 ,
          \quad}                                                   \tag{1}
$$
其中 $B_R$ 是[单盘稿](site.md#原格定义)的归一读数。在所列候选输入下，
$$
         \boxed{\qquad
           \text{完整 C}\quad\Longleftrightarrow\quad
                        \lim_{R\to\infty} C_R=1 .
              \qquad}                                             \tag{2}
$$
特别，若完整 C 失败，则在某列原格尺度上 $1-C_R$ 有严格正常数下盖。仍未证明实际模型的根号差为 $o(G(2Re_0))$。

## 分解与跨键

记 $\pi(a\mid c)$ 为零层条件律，$\pi_C$ 为盘外边际。给定整层时上壳图样概率记为 $h(\eta\mid a,c)$。用真实条件概率先写
$$
      Y_b(a,c)=\sqrt{\pi(a\mid c)}\,
                 h(\eta\mid a,c)\,\kappa(\tau\mid a,c) .
$$
按整层条件独立及反射，$A_a(b,b')=\int Y_b(a,c)Y_{b'}(a,c)d\pi_C(c)$。对每个 $b$，
$$
                  Y_b(a,c)=K(a,b)\,l_b(c),\qquad
                     \int l_b^2d\pi_C=1,\quad l_b>0.               \tag{3}
$$

核对切分。上半空间内记 $U=\{x_0>0,\ |x|\le R-1\}$，外部为 $\{x_0>0,\ |x|>R\}$。最近邻边不能从 $U$ 直接跳到外部。对 $(0,z)$ 盘内站，因 $R$ 整数，$|z|^2\le R^2-1$，故正侧竖邻仍在 $U\cup S_+$。盘外站的正侧竖邻必在外部。**面内跨键没有被 $S_+$ 截断**，包括斜边处的每一条，均已列入 $\partial I_R$。

固定上壳和零层。令 $Z_{\rm in}(a,\eta)$ 为对 $U$ 求和的有限配分函数，含上侧所有碰到 $U$ 的键及所有盘内上侧竖键，每条只计一次。它不读 $c$。写 $J_{AA}(a)$ 为盘内零层键的指数和，$J_{AC}(a,c)=\beta_c\sum_{(x,y)\in\partial I_R}a_xc_y$。令 $Z_+(a,a';c)$ 为上侧竖键由 $a$ 改为 $a'$ 的指数差取指数后的条件均值，条件是原零层 $(a,c)$。按[局部格权 (5)–(6)](../../20261211-tangent-uniqueness/fk/projection.md#投影可以用一份非负的局部格权插入)，
$$
 \begin{aligned}
   \sqrt{\frac{\pi(a'\mid c)}{\pi(a\mid c)}}
        &=e^{[J_{AA}(a')-J_{AA}(a)+J_{AC}(a',c)-J_{AC}(a,c)]/2}
                                      Z_+(a,a';c),\\
   \frac{h(\eta\mid a',c)}{h(\eta\mid a,c)}
        &=\frac{Z_{\rm in}(a',\eta)}{Z_{\rm in}(a,\eta)}
                                      \frac{1}{Z_+(a,a';c)}.
 \end{aligned}
$$
第二行是上侧条件密度比在给定壳后的期望，切分保证内部只用有限配分函数。每份条件概率严格正，由有限能量。另一方面 $2\cosh[\gamma(s+t)]=2e^{\beta_c/2} e^{\beta_c st/2}$ 对 $s,t\in\{-1,1\}$ 成立。因此 $\kappa$ 的比消去第一行的 $J_{AC}$ 差，余下
$$
       \frac{Y_b(a',c)}{Y_b(a,c)}
           =\exp\left(\frac{J_{AA}(a')-J_{AA}(a)}2
                    +\gamma\!\sum_{l=(x,y)\in\partial I_R}
                                        \tau_l(a'_x-a_x)\right)
                       \frac{Z_{\rm in}(a',\eta)}{Z_{\rm in}(a,\eta)} .
$$
右端与 $c$ 无关，按二次范数归一得 (3)。于是 $Q_{bb'}=\langle l_b,l_{b'}\rangle$ 与 $a_0$ 无关。

以 $L$ 表从壳指标空间到 $L^2(\pi_C)$ 送标准基至 $l_b$ 的实算子。将[圆盘稿](disk.md#圆盘上的矩阵与伴随)的真空和点波看成从盘外二次空间到盘内计数空间的实 Hilbert–Schmidt 算子 $X,V$。其核分别为 $\sqrt{\pi(a\mid c)}$ 和该量乘 $E[\sigma_p\mid a,c]$。由 (3) 求和，
$$
            X=K L^{\mathsf T},\qquad V=K M L^{\mathsf T},
                       \qquad L^{\mathsf T}L=Q .
$$
以下实算子的转置均指实 Hilbert 伴随。两份 Hilbert–Schmidt 范数平方分别为 $1$ 和 $G(2Re_0)$，即 (1) 首两式。

## 零特征值和部分反酉

令 $U_0$ 为 $X$ 的部分极分解，故 $X U_0^{\mathsf T}=(X X^{\mathsf T})^{1/2}$。有
$$
                     E_*=L^{\mathsf T} U_0^{\mathsf T} K .
                                                                    \tag{4}
$$
确实右边平方为 $L^{\mathsf T}X^{\mathsf T}K=QP$。交换右边的两因子 $L^{\mathsf T} U_0^{\mathsf T}$ 与 $K$ 得 $X U_0^{\mathsf T}$，它有 $r=\operatorname{rank}X$ 枚正特征值，按重数计。后者正谱空间在前一因子下单射，送成右边矩阵的正特征向量空间。右边矩阵秩至多 $r$，因 $\operatorname{rank}U_0=r$。故其像由这些正特征向量张成，零点没有幂零块。这同时证明 $QP$ 的谱断言，并确定 (4) 是逐谱点的主根，即使 $K$ 或 $L$ 有核。

在复化二次空间取 $X$ 的实 Schmidt 基，
$X=\sum_{i\le r} s_i u_i v_i^{\mathsf T}$，$s_i>0$。盘内外各补任意正交基。定义反线性收缩 $J_R$ 在 $u_i v_j^{\mathsf T}$ 上交换 $i,j$，若 $i>r$ 或 $j>r$ 则置零。按实内积它自伴，且
$$
    \langle J_R V,V\rangle
       =\operatorname{tr}(V U_0^{\mathsf T}V U_0^{\mathsf T})
       =\operatorname{tr}(M E_* M E_*).
$$
记 $\mathcal R_R$ 为原格圆盘全矩阵图投影的第一块。按矩阵单位计算，在 $i,j\le r$ 时它在上述基上的值为 $s_j^2/(s_i^2+s_j^2)$。在 $i>r,j\le r$ 时值为一，在 $j>r$ 时值为零。故实自伴收缩 $J_R,2\mathcal R_R-1$ 反对易，在两侧补基上也成立。任意实线性组合的范数至多是两个系数的欧氏范数，直接取平方即可。以 $V/\|V\|$ 配对得 (1) 末式。由[单盘判据 (1)](site.md#原格定义)，$C_R\to1$ 足以得到完整 C。

## 固定切线的反向

若 C 成立，实际切线只有一枚，且有尺度律。沿任意实现列，原格圆盘的整份图投影强收敛到单位盘增广图投影，强收敛按[圆盘稿 (3)](disk.md#真实时间只作用于一枚点波)的共同面柱向量读取。确实按该稿[两侧图逼近](disk.md#原格图的两侧逼近)，极限图含单位盘图的所有强逼近，格图有界列的弱极限属于每个稍大盘的图。此时稍大盘的图投影随半径减至一强收敛到单位盘投影。因为尺度律给保真空的平面换元酉，搬运全部乘法及重采样投影，它在单位倍率强连续，先在光滑面磁窗的有界连续柱函数上检查，再用稠密性。故弱极限已在单位盘图中。对任意强收敛输入的投影取弱极限，用强逼近检验残差的正交性，再由投影模平方和输入的配对相等，得强收敛。这一论证也适用于格图列在共同面耦合中含额外变量的情形，弱极限只按极限面柱测试读取，模平方相等排除额外范数。

第一块因此强趋于单位盘的 $\mathcal R$。将图投影第二行第一块的共轭槽还原成反线性算子，按同一矩阵单位计算，原格为
$$
       J_R\sqrt{\mathcal R_R(1-\mathcal R_R)} ,
$$
极限为 $J\sqrt{\mathcal R(1-\mathcal R)}$，其中 $J$ 是连续单位盘的模共轭。后式由 Tomita 极分解，真空在该盘循环分离见[圆盘稿](disk.md#原格图的两侧逼近)。故对任意连续 $\chi$ 支在 $(0,1)$ 内，把输入先乘 $\chi(x)/\sqrt{x(1-x)}$ 的连续函数演算，得到 $J_R\chi(\mathcal R_R)\to J\chi(\mathcal R)$ 强收敛。$\mathcal R$ 在 $0,1$ 无特征值，故截去两端的误差在任意强收敛向量上可一致趋零，先取格极限再去截断。于是 $J_R$ 强趋于 $J$。

按[区间图 (3)](interval.md#两条半轴的图相交)平移到零中心，$J$ 在时间轴磁波上恰为 $(-1,1)$ 区间的参考模共轭。对 $h_z(E)=e^{izE}$，参考磁维数为 $\Delta$，以酉
$$
             h_z\longmapsto
           2^\Delta (1-z)^{-2\Delta}h_{(1+z)/(1-z)}
$$
把该区间图换到正半轴图，理由同[区间内积稿](interval.md#区间内积)。它将 $h_i=\psi_1$ 送到 $e^{i\pi\Delta/2} h_i$。正半轴模共轭为 $e^{i\pi\Delta}$ 乘系数复共轭，恰固定此向量。故 $J\psi_1=\psi_1$。原格 $V/\|V\|$ 强趋于 $\psi_1/\|\psi_1\|$，用 (4) 后的配对得 $C_R\to1$，证毕。
