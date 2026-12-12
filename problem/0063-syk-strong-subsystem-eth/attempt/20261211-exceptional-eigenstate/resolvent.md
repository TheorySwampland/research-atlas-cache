# 逐窗的四次平均跃迁上界

**结论**　对 [#63](../../problem.md) 的 $H$，记 $M=\binom N4$、$V_i=\Gamma_i/\sqrt M$，这里 $i$ 遍历四元组，$\Phi(X)=\sum_i V_i X V_i$。记 $P_I=\mathbf1_I(H)$。对 $1\le L\le N$，以至少 $1-Ce^{-cN}$ 的概率，

$$
 \boxed{\quad
 \sup_{|I|\le N^{-2}e^{-L}}
       \|P_I\Phi(P_I)P_I\|_{\rm op}
 \le C/L^2 .
 \quad}
 \tag{1}
$$

这控制窗内**所有相干叠加**，也同时控制全部精确本征态从自身出发、四次方向平均的转移。无初态平均，无切口秩权。允许在 $H$ 中加入任意给定的固定 Hermitian 背景，常数不依赖该背景。尤其 $L=N/\log N$ 时，能窗宽度的对数仍为 $o(N)$ 量级，界已到 $C(\log N)^2/N^2$。取 $L=\delta N$ 时得到 $C_\delta/N^2$。在任意确定背景下，$N^{-2}$ 的阶由 [time.md 末节](time.md) 的对角背景例子达到。此处没有断言在原无偏置模型上的最优性。

证明的关键是同时使用预解算符导数的梯度和散度形式，再按相反次序检验一组不同窗宽的正矩阵乘积。该方法给最坏初态上界，仍未消除四次方向的平均。

## Fourier 空间中的乘法

先对一般自伴族写证明。令

$$
 H(x)=B+\sum_{i=1}^m x_i V_i,\qquad B=B^\ast,\quad V_i=V_i^\ast,\qquad
 \Lambda=\sup_{|v|=1}\left\|\sum_i v_i V_i\right\|,
$$

其中 $x,v\in\mathbb R^m$，矩阵为 $D$ 维，$\|\cdot\|$ 是算符范数。对 $x$ 的函数 $f$ 取酉 Fourier 变换，定义

$$
 \|f\|_a^2=\int e^{2a|p|}|\widehat f(p)|^2\,dp,\qquad a\ge0.
$$

值空间为 $\mathbb C^D$，也可带任意有限维辅助因子，矩阵输入按各列取 Hilbert–Schmidt 平方和。所有界与该辅助维数无关。对任意实 $E,s$，

$$
 \|e^{is(H-E)} f\|_a\le e^{a\Lambda |s|}\|f\|_a .
 \tag{2}
$$

确实，令 $w_s=\mathscr F(e^{is(H-E)}f)$，则
$\partial_s w_s=i(B-E)w_s-\sum_i V_i \partial_{p_i}w_s$。密度 $|w_s|^2$ 满足连续性方程，流的第 $i$ 分量为 $\langle w_s,V_i w_s\rangle$，故流的欧氏长度至多为 $\Lambda |w_s|^2$。以 $e^{2a\min(|p|,R)}$ 为权积分，其导数绝对值至多为 $2a\Lambda$ 倍的加权积分。由此积分、再令 $R$ 趋于无穷即得 (2)。可先对 Fourier 变换光滑紧支撑的输入证明，以截断和平滑处理 Lipschitz 权，再用稠密性推广。常数背景在密度方程中完全消失。

记 $R_t=(I-it(H-E))^{-1}$，$t>0$。由
$R_t=\int_0^\infty e^{-s}e^{ist(H-E)}ds$，当 $a\Lambda t\le1/2$ 时

$$
 \|R_t f\|_a\le2\|f\|_a,\qquad
 \|R_t^\ast f\|_a\le2\|f\|_a .
 \tag{3}
$$

定义逐点的列算符和正矩阵

$$
 S_t f=(R_t V_i R_t f)_i,\qquad
 Y_t=S_t^\ast S_t=R_t^\ast\Phi(R_t^\ast R_t)R_t,\qquad
 \Phi(X)=\sum_i V_i X V_i .
$$

对 $0\le b<a$ 且 $a\Lambda t\le 1/2$，

$$
 \|S_t f\|_b\le\frac{4}{t(a-b)}\|f\|_a,\qquad
 \|S_t^\ast f\|_b\le\frac{4}{t(a-b)}\|f\|_a .
 \tag{4}
$$

第二个输入带有指标 $i$。令 $\nabla=(\partial_{x_i})_i$，$\operatorname{div}f=\sum_i\partial_{x_i}f_i$。两者从权 $a$ 到权 $b$ 的范数都至多为 $1/(a-b)$，因为 Fourier 乘子的范数是 $|p|$。另一方面，预解算符的导数给出

$$
 it S_t f=\nabla(R_t f)-R_t\nabla f,\qquad
 -it S_t^\ast f=\operatorname{div}(R_t^\ast f)-R_t^\ast\operatorname{div} f .
$$

对右侧各项用 (3) 即得 (4)。特别地，先将 $a$ 降至 $(a+b)/2$，再降至 $b$，得到

$$
 \boxed{\quad \|Y_t f\|_b\le \frac{64}{t^2(a-b)^2}\|f\|_a .\quad}
 \tag{5}
$$

若只对列进行估计，再以逐点粗界估计其伴随，会损失一整个因子。

## 不同尺度的乘积

现在固定同一 $x$ 和中心 $E$。若 $T\ge t>0$，则 $R_T^\ast R_T\preceq R_t^\ast R_t$。令 $C=R_t^{-1}R_T$，有

$$
 Y_T\preceq C^\ast Y_t C,\qquad
 \operatorname{Re} C^{-1}
   =(I+Tt(H-E)^2)(I+t^2(H-E)^2)^{-1}\succeq I .
 \tag{6}
$$

这些正矩阵一般并不对易。若 $\|v\|=1$、$\langle v,Y_T v\rangle>0$，令 $w=Y_Tv/\|Y_T v\|$。由 (6) 和 $Y_T$ 的 Cauchy–Schwarz 不等式，

$$
 \begin{aligned}
 \langle w,Y_t w\rangle
 &\ge\langle C^{-1}w,Y_T C^{-1}w\rangle\\
 &\ge\frac{|\langle Y_T v,C^{-1}w\rangle|^2}{\langle v,Y_T v\rangle}
 \ge\frac{\|Y_T v\|^2}{\langle v,Y_T v\rangle}
 \ge\langle v,Y_T v\rangle .
 \end{aligned}
 \tag{7}
$$

取 $0<t_1\le\cdots\le t_k=T$，从 $Y_T$ 的最大本征向量开始，反向依次乘 $Y_{t_k},Y_{t_{k-1}},\ldots,Y_{t_1}$，每次单位化后 (7) 保证下一次的 Rayleigh 商不下降。每步范数增益至少为原来的 $\|Y_T\|$。乘积的伴随范数相同，所以

$$
 \boxed{\quad
 \|Y_T\|^k\le\|Y_{t_k}\cdots Y_{t_1}\| .
 \quad}
 \tag{8}
$$

若 $Y_T=0$ 则自动成立。(8) 中算符乘积按小 $t$ 先作用，适合按次序消耗 (5) 中的 Fourier 权。

## 高斯输入与窗口

回到四次模型，$m=M$，$D\le2^{N/2}$。由 [purity.md (23)](purity.md) 或 [time.md (5)](time.md)，$\Lambda\le C_0/N$。取 $g(x)=(2\pi)^{-M/4}e^{-|x|^2/4}$，则 $|g|^2 dx$ 是标准高斯律，$|\widehat g|^2 dp$ 是协方差 $I/4$ 的高斯律。因此

$$
 \|g I_D\|_a^2\le D\exp(C a\sqrt M+C a^2).
 \tag{9}
$$

例如用高斯长度的 Lipschitz 集中即可，也可在指数中用 $2a|p|\le a|p|^2/\sqrt M+a\sqrt M$ 处理小 $a$。

给定 $1\le L\le N$，取 $k=N$、$t_j=N^2 e^{jL/N}$（含 $j=0$），$a_j=N/(8C_0 t_j)$。则 $a_{j-1}\Lambda t_j\le e/8<1/2$，且

$$
 t_j(a_{j-1}-a_j)=\frac{N}{8C_0}(e^{L/N}-1)\ge L/(8C_0).
$$

用 (8)、(5) 逐次估计，再应用 (9)，得

$$
 \mathbb E\|Y_{N^2e^L}\|^{2N}
 \le \|Y_{t_N}\cdots Y_{t_1} g I_D\|_0^2
 \le (C/L^2)^{2N}\exp(C'N).
 \tag{10}
$$

这是对每个固定中心、任意确定背景的一致估计。取固定常数 $K$ 足够大，$\|Y_{N^2 e^L}\|>K/L^2$ 的概率至多为 $e^{-5N}$。

令 $T=N^2e^L$。在 $\|H-B\|\le C\sqrt N$ 的指数高概率事件上，所有能级都在以 $B$ 的 $D$ 个本征值为中心、半径 $C\sqrt N$ 的区间之并内。将每个区间以间距 $1/T$ 盖网。总网点数至多 $C D(1+\sqrt N T)\le e^{2N}$。若长度至多 $1/T$ 的区间 $I$ 含能级，可取网中心 $E$ 使其中全部能级距 $E$ 至多 $2/T$。于是 $P_I\preceq5R_T^\ast R_T$ 且 $\|R_T^{-1}P_I\|\le\sqrt5$。故

$$
 \|P_I\Phi(P_I)P_I\|
 \le5\|P_I\Phi(R_T^\ast R_T)P_I\|
 \le25\|Y_T\| .
$$

对网点的 (10) 作并集得 (1)。若希望 $L$ 也同时成立，可取 $1\le L\le N$ 的整数网向下取整，右侧常数至多再乘四。

## 推论与界限

在原本征基上记 $T_{ij}=M^{-1}\sum_\alpha|\langle\psi_i,\Gamma_\alpha\psi_j\rangle|^2$。对全部谱序 $i$ 同时有

$$
 \sum_{j:\,|E_j-E_i|\le N^{-2}e^{-L}/2} T_{ij}\le C/L^2 .
 \tag{11}
$$

更一般地，对任意单位向量 $\psi\in\operatorname{ran} P_I$，取独立副本 $G$ 的四次高斯和，有 $\mathbb E_G\|P_I G\psi\|^2\le C/L^2$。这允许 $\psi$ 和 $I$ 由原样本任意选择。该估计未在 $G$ 的期望中先取最坏向量。

在有限尺度 $L=\delta N$ 时，平均上界与全体纯态的确定对角贡献上界同阶。要控制某个指定的四次单项式，若只做非负求和，则会损失 $M$。而对 [bending.md (6)](bending.md) 的微观曲率，还需要除以实际能隙。本估计没有消除这两个障碍。

## 只随机化部分方向

同一证明可以把四根 Majorana 中的一至三根预先指定，并在剩余标号上求均值。设 $s\in\{1,2,3,4\}$，令 $U=(u_1,\ldots,u_{4-s})$ 是实正交单位标架，$m_s=\binom{N-4+s}s$。在 $U^\perp$ 内取任一正交基。$T$ 遍历该基中的 $s$ 元组，以 $\Gamma_{U,T}$ 表示四根方向的 Hermitian 乘积。令

$$
 \Phi_{s,U}(X)=\frac1{m_s}\sum_T\Gamma_{U,T} X\Gamma_{U,T},
 \qquad d_s=\lceil s/2\rceil .
$$

不依赖所用补空间基。在 (1) 同样的背景假设下，除指数小失败概率外，以下结论对所有 $U$ 和全部 $1\le L\le N$ 同时成立，

$$
 \boxed{\quad
 \sup_{|I|\le N^{-1-d_s/2}e^{-L}}
       \|P_I\Phi_{s,U}(P_I)P_I\|
 \le C\min(1,N^{2-d_s}/L^2).
 \quad}
 \tag{12}
$$

特别地，固定一根方向后平均其余三根，仍保持 (1) 的阶和窗宽，可以在看过样本后选择第一根方向。

先固定 $U$，把四次系数在适配的正交基下展开。只保留包含所给 $4-s$ 根方向的随机系数，其余系数先给定。原高斯旋转不变性保证这些保留系数仍独立标准。此时 $m=m_s$，$V_T=\Gamma_{U,T}/\sqrt M$，$\Phi$ 在本节计算中为 $\sigma_s^2\Phi_{s,U}$，$\sigma_s=\sqrt{m_s/M}$。有

$$
 \Lambda\le C\sigma_s N^{-d_s/2}.
$$

事实上可先去掉给定标架的酉乘积。对系数平方和为一的 $s$ 次实线性组合，$s=1$ 的范数为一，$s=2$ 的范数至多 $C\sqrt N$，$s=3$ 的范数亦至多 $C\sqrt N$，$s=4$ 则至多 $CN$。二次和三次情形可直接用 [density.md (8) 的二次标准形和三次平方恒等式](density.md)，最后一项用 [time.md (5)](time.md)。

在 (10) 中改取 $t_0=N^{1+d_s/2}$，$a_j=(8C\sigma_s N^{-d_s/2} t_j)^{-1}$，其中 $C$ 用 $\Lambda$ 的上界常数。此时 $a_0\sqrt{m_s}+a_0^2\le C'N$，故 (9) 的总成本仍为 $\exp(O(N))$。而 $t_j(a_{j-1}-a_j)\ge c L/(N\sigma_s N^{-d_s/2})$。代入 (5) 并除去 $\sigma_s^2$ 得 (12) 的固定标架版本。平凡界一来自正保单位性。窗中心的网可用条件背景本征值，因为整个条件证明对背景一致。

最后对标架取固定小半径的网，大小 $\exp(O(N))$。放大阈值常数可令 (10) 的失败概率吸收此网，范数事件的常数亦可按需放大。说明何以无需更细的网。在所有四次系数的外幂表示中，以 $\mathcal B(U)$ 表示从 $\Lambda^s\mathbb R^N$ 到 $\Lambda^4\mathbb R^N$ 的映射 $w\mapsto u_1\wedge\cdots\wedge u_{4-s}\wedge w$。对全空间 $s$ 元组基 $e_T$ 取列

$$
 m_s^{-1/2}\big(P_I\Gamma(\mathcal B(U)e_T)P_I\big)_T,
$$

其中 $\Gamma$ 在四次系数上作线性延拓。其列范数平方恰为 (12) 左侧对应的单窗范数，可在适配基下验证。该列对所给标架交替多线性，在任意单位列组的范数也不超过正交标架上的最大值，因为 Gram–Schmidt 的体积因子至多一。逐列相减便将网逼近误差控制为半径乘 $4-s$ 再乘真实最大值。选小常数半径即可吸收，不损失 $L$ 的速度。
