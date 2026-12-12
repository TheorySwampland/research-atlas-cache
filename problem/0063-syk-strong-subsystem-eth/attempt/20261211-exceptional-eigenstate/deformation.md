# 用复源把单态异常换成谱计数

**结论**　这是对 [#63](../../problem.md) 所有固定偶阶的归约。可预先指定任意正的源强 $h_N$，例如 $N^{-3}$。若原题失败，则在某个固定坐标源上，正比例的复相角会把指数多个本征值推到距实轴至少 $c h_N$ 的地方。还可在实部长度 $O(h_N)$ 内计数，只要 $\log(1/h_N)=o(N)$。下文把必要条件进一步转为原 Hermitian 模型在离实轴 $c h_N$ 处的预解算符乘局部源的本征值计数。这里用的是本征值模。用奇异值直接替换会丢失源的信息。次指数上界仍待证。

## 确定样本的斜率比较

设 $H$ 为单谱 Hermitian 矩阵，本征对为 $(E_j,\psi_j)$。设 $A=A^\ast$、$\|A\|\le1$，写 $a_j=\langle\psi_j,A\psi_j\rangle$。复矩阵 $H+zA$ 的所有本征值均按代数重数计，记为 $\lambda_j(z)$，不要求在整个平面连续编号。每个本征值用一个右本征向量取期望便有

$$
 |\operatorname{Im}\lambda_j(z)|\le |\operatorname{Im}z| .
 \tag{1}
$$

对实向量 $v$ 记 $L_k(v)$ 为其最大 $k$ 个分量的均值。令 $F$ 是在实轴取实值的整函数。对任意 $h>0$，

$$
 \boxed{\quad
 L_k\big((F'(E_j)a_j)_j\big)
 \le \frac2\pi\int_0^\pi \sin^2\theta\
 L_k\left(\left(
 \frac{\operatorname{Im} F(\lambda_j(h e^{i\theta}))}
      {h\sin\theta}\right)_j\right)\,d\theta .
 \quad}
 \tag{2}
$$

**证明**　$u(z)=L_k((\operatorname{Im}F(\lambda_j(z)))_j)$ 连续且次调和。事实上在判别式零点以外，本征值局部可全纯编号，$u$ 是有限多个调和函数的最大值。判别式在原点非零，故在各孤立零点可由连续性延拓次调和性，亦可直接在该点用穿孔圆盘和趋零系数的对数屏障比较。实轴上 $u=0$。在原点本征值导数为 $a_j$，所以 $\lim_{y\downarrow0}u(iy)/y$ 等于 (2) 左侧。

以 $u$ 在上半圆弧上的值作奇反射，取整圆盘内的 Poisson 延拓 $v$。上半圆盘内 $u\le v$，因为实直径上两者都为零，且圆弧上相同。将 $v(iy)$ 在原点求右导数，圆盘 Poisson 核给出
$2(\pi h)^{-1}\int_0^\pi u(h e^{i\theta})\sin\theta\,d\theta$，即 (2)。同一比较还说明 (2) 的右侧随半径非减，只需在大半径的延拓和小半径的延拓之间再比较一次。

取 $F(x)=x$，则对每个递增凸函数 $\varphi$ 有

$$
 \sum_j\varphi(a_j)\le
 \frac2\pi\int_0^\pi\sin^2\theta
 \sum_j\varphi\left(\frac{\operatorname{Im}\lambda_j(h e^{i\theta})}{h\sin\theta}\right)d\theta.
 \tag{3}
$$

例如对 $(x-b)_+$，左侧等于 $0$ 与各 $k(L_k-b)$ 的最大值。由 (2) 将最大值移到积分内即得。再用递增凸折线逼近。因为取和的线性项由迹恒等式给出等号，(3) 也适用于任意连续凸函数。

## 指数多个偏移到同一复区域的根

若至少 $k$ 个指标满足 $a_j\ge\varepsilon>0$，则存在只依赖于 $\varepsilon$ 的常数 $c>0$，使对任意 $h>0$，

$$
 \left|\left\{\theta\in(0,\pi):
  \#\{j:\operatorname{Im}\lambda_j(h e^{i\theta})\ge c h\}\ge c k
 \right\}\right|\ \ge c .
 \tag{4}
$$

若这些指标还都满足 $|E_j-E|\le h$，则在计数中可同时要求 $|\operatorname{Re}\lambda_j(h e^{i\theta})-E|\le C_\varepsilon h$，$c$ 可缩小。负号用 $-A$ 处理。

为证无位置限制的版本，在 (2) 中用 $F(x)=x$。为证有位置限制的版本，取

$$
 F'(w)=\exp\big(-(w-E)^2/(2h^2)\big),\qquad F(E)=0 .
$$

此时左侧至少为 $\varepsilon e^{-1/2}$。记 $z=h e^{i\theta}$、$\lambda_j(z)=x+ib$。沿竖直线段积分，(1) 给出

$$
 \left|\frac{\operatorname{Im}F(x+ib)}{h\sin\theta}\right|
 \le \frac{|b|}{h\sin\theta}\exp(1/2-(x-E)^2/(2h^2)).
 \tag{5}
$$

当 $|x-E|\le h$ 时，这个比值的符号与 $b$ 相同，因为导数在竖直线上有因子 $\cos((x-E)y/h^2)$，$|y|\le h$。更一般地，若比值大于阈值 $\xi>0$，(5) 先给 $|x-E|\le C_\xi h$ 和 $|b|\ge e^{-1/2}\xi h\sin\theta$。为保证在整个相关区域符号都正确，可在一开始就把 $F'$ 中的 $h$ 换为 $Lh$，其中 $L$ 为只依赖 $\varepsilon$ 的大常数。下文给出取法。

两种测试的分量都至多为 $2$。记 $m=\varepsilon e^{-1/2}$，$\xi=m/4$。按概率密度 $2\sin^2\theta/\pi$，(2) 右侧的被平均量至少以 $m/4$ 的概率达到 $m/2$。在这些角度，至少 $m k/8$ 个分量大于等于 $\xi$。还可舍去 $\sin\theta$ 小于某个只依赖 $m$ 的正常数的两端，保留正测度。对第二种测试，改用 $Lh$ 后 (5) 给出 $|x-E|\le Lh\sqrt{1+2\log(1/\xi)}$。取 $L\ge 2\sqrt{1+2\log(1/\xi)}$，则在整个竖直线段上 $|(x-E)y|/(Lh)^2\le1/2$，故 $b$ 必为正。由此得到 (4) 的两个版本。所有常数与能隙、$k$ 和矩阵维数无关。

## 用原预解算符表示

设 $\zeta=x+iy$，$y>0$，令 $B_h(\zeta)=h(\zeta I-H)^{-1}A$。记 $\rho_j(B)$ 为矩阵 $B$ 的本征值。定义

$$
 U_h(\zeta)=\sum_j\log_+|\rho_j(B_h(\zeta))|,\qquad
 n_h(\zeta)=\#\{j:|\rho_j(B_h(\zeta))|>1\},
$$

其中 $\log_+0=0$。有恒等式

$$
 U_h(\zeta)
 =\int_0^{2\pi}
 \log\left|\frac{\det(\zeta I-H-h e^{i\theta}A)}
                  {\det(\zeta I-H)}\right|\frac{d\theta}{2\pi},
 \qquad
 \frac{\Delta_\zeta U_h}{2\pi}
 =\int_0^{2\pi}\sum_j\delta_{\lambda_j(h e^{i\theta})}
                         \frac{d\theta}{2\pi}
 \quad(y>0).
 \tag{6}
$$

第一式把行列式比写成 $\det(I-e^{i\theta} B_h)$ 并逐根用圆周对数平均。第二式在分布意义成立，由 $\Delta\log|\zeta-\lambda|=2\pi\delta_\lambda$ 得到。可以先与支撑在上半平面的光滑函数配对，所有根都在同一有界圆盘内，对数奇性在每个紧集上的绝对积分一致有界。故可交换积分。特别地

$$
 0\le U_h(x+i y)\le \log_+(h/y)\, n_h(x+i y).
 \tag{7}
$$

取 (4) 中有位置限制的版本。选非负光滑函数 $\chi$，在 $|\operatorname{Re}\zeta-E|\le C_\varepsilon h,\ c h\le y\le h$ 上等于一，支撑于 $|\operatorname{Re}\zeta-E|\le(C_\varepsilon+1)h,\ c h/2\le y\le 2h$ 内，且 $|\Delta\chi|\le C'_\varepsilon/h^2$。由 (4)、(6)、(7)，

$$
 \boxed{\quad
 \frac1{h^2}
 \int_{|x-E|\le(C_\varepsilon+1)h}
 \int_{c h/2}^{h} n_h(x+i y)\,dy\,dx
 \ge c'_\varepsilon k .
 \quad}
 \tag{8}
$$

这里只在 $y>0$ 上用原 Hermitian 矩阵的预解算符。若 $A$ 为对合，$n_h(x+i y)$ 也恰是 $A((x+i y)I-H)$ 在半径 $h$ 的开圆盘中的本征值数。用 $-A$ 不改变这一计数。

还有一个无需指定局部中心的水平线恒等式。令 $\lambda_j(\theta)=\lambda_j(h e^{i\theta})$，则

$$
 \int_{\mathbb R} U_h(x+i y)\,dx
 = 2\pi\int_0^{2\pi}\sum_j
       (\operatorname{Im}\lambda_j(\theta)-y)_+\,\frac{d\theta}{2\pi}.
 \tag{9}
$$

可将 (6) 第二式对 $x$ 积分，再从 $y>h$ 的零函数向下积分两次。因 $\operatorname{dist}(x,\sigma(H))>h$ 时 $U_h=0$，不产生横向边界项。对任意 $0<y<c h/2$，无位置限制的 (4) 给出 (9) 左侧至少为 $c''_\varepsilon hk$。

## 原题的充分条件和量词

取 $A$ 为任一固定偶数阶 $d$ 的一个确定坐标单项式。选确定序列 $0<h_N\le1$，满足 $\log(1/h_N)=o(N)$，取任意固定 $0<b<1$，定义

$$
 \mathcal C_N(b,h_N)=
 \frac1{h_N^2}\int_{-2}^2\int_{b h_N}^{h_N}
                 n_{h_N}(x+i y)\,dy\,dx.
$$

若 $h_N\to0$ 且对每个这样的 $b$ 有

$$
 \frac1N\log(1+\mathcal C_N(b,h_N))
                  \xrightarrow{\Pr}0 ,
 \tag{10}
$$

则该阶所有固定局部坐标在原带上的最大绝对期望趋零。证明是若失败，由[异常态多重性](multiplicity.md)在一条子列上以不趋零的概率有同号的 $e^{\beta N}$ 个见证，它们可取在一个长度 $e^{-\alpha N}$ 的区间内。在 (8) 取 $k=\lceil e^{\beta N}\rceil$，该区间的中心取为 $E$。充分大 $N$ 时 $e^{-\alpha N}\le h_N$ 且积分区间在 $[-2,2]$ 内，故 (10) 与 (8) 矛盾。各固定阶可分别选序列，根本不要求各阶共用源强。若改为 (9) 中整条水平线的积分除以 $h_N$，用无位置限制的 (4) 即可，$h_N$ 甚至可以指数小。

反过来，若固定坐标在**全谱**的最大绝对对角元小于 $b$，则对这个固定矩阵，充分小的 $h>0$ 使 $n_h(\zeta)$ 在 $\operatorname{Im}\zeta\ge b h$ 上恒零。因为在单谱处所有 $\lambda_j(z)=E_j+z a_j+O_H(|z|^2)$，当 $|z|\le h$ 时全部根均在直线下方。如果 $n_h(\zeta)>0$，就存在 $|z|<h$ 使 $\det(\zeta I-H-z A)=0$，矛盾。同样对中心带可只要求在稍大固定带上控制对角元并把积分实部相应缩小。这个反向论证的 $h$ 依赖矩阵的细节，不能据此要求 (10) 在某个给定的多项式尺度必要。

## 一个可检验的幂条件

对任意正整数 $p$，Schur 三角化给

$$
 n_h(\zeta)\le \sum_j|\rho_j(B_h(\zeta))|^{2p}
      \le \operatorname{Tr}\big[(B_h(\zeta)^p)^\ast B_h(\zeta)^p\big].
 \tag{11}
$$

因此可在 (10) 中把计数换成 (11) 的右侧，甚至对各 $\zeta$ 取所有 $p$ 的下确界。这里反复相乘的是同一个预解算符和同一个坐标单项式的有序乘积。对 $p=1$，若 $A^2=I$，右侧退化为 $h^2\sum_j|\zeta-E_j|^{-2}$，与 $A$ 无关。一般的 $\operatorname{Tr}(B_h^\ast B_h)^p$ 也有这个缺陷。已知的单次谱计数和初态平均转移尚不能控制所需的长乘积。
