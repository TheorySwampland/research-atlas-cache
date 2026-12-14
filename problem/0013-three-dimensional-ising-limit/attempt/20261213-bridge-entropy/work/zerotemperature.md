# 改一条键与改变磁窗二阶形状的精确补偿

## 1　有限图上的公式

任意有限铁磁 Ising 图，零场为基态，源 $f\ge0$，$M(f)=E e^{iX(f)}$。用[根流量稿 (1)、(6)](zeroflux.md)的 $x_r=r^{-2}$、$q_r$，一阶密度按站读。该稿根分解用于有限图时直接用单站磁化不超过一消去线性项。只在本节，$J_{yz}$ 指无向键 $yz$ 的耦合，$y\ne z$，其方向取增加为正；$y=z$ 时视作给一枚自旋平方加常数，从而导数为零。$D_y$ 是改变**源形状** $f_y$ 的微分，$\partial_{J_{yz}}$ 则是改变**真实作用量**。

取一段完整前谱 $0<r<R$，$R$ 不是根，高度按重数 $n_r$ 计算。选在这些 $x_r$ 附近解析的 $\phi,\psi$，满足 $\psi'(x)=x\phi'(x)$。置
$$
 S_\phi=\sum_{0<r<R} n_r\phi(x_r),\qquad
 c(x)=
   \begin{cases}
       x\phi'(x),& x> R^{-2},\\
       0,&x<R^{-2}.
   \end{cases}
$$
只需在各谱点附近定义 $c$。$S_\psi$ 同样约定。则
$$
 \boxed{\quad
     \partial_{J_{yz}} S_\phi+D_yD_z S_\psi
             =\sum_{r,s} c^{[1]}(x_r,x_s) q_r(y)q_s(z).
 \quad}                                                            \tag{1}
$$
上标 $[1]$ 是一阶差商，重合处取导数。若 $c$ 在谱点上非降且谱点导数非负，右侧**逐对站点**非负。特别
$$
 \begin{aligned}
     S&=\sum_{r<R} n_r x_r,\qquad
     L=\sum_{r<R} n_r\log x_r,\\
     \partial_{J_{yz}} L +D_yD_z S
        &=\sum_{r<R<s}
       \frac{q_r(y)q_s(z)+q_s(y)q_r(z)}{x_r-x_s}
                                     =:K(y,z)\ge0,                \tag{2}\\
     \partial_{J_{yz}} S+\tfrac12 D_yD_z\sum_{r<R}n_r x_r^2
        &\ge D_y S\,D_z S .
 \end{aligned}
$$
在原格可直接用未经归一的单站自旋。对任意有限自由盒的紧支实源和一条指定键，在根簇封闭于轮廓内部且轮廓无根的无限体积极限中也可取 (1)。这时耦合方向只改这一条键，用有界指数重权。式中非负是**逐项**结论，未证明矩阵正定，也未把两种响应之一单独判号。

证明用根流量稿第 3 节的 $\oint_*$，只绕所取正根簇。对源变量写 $F_y(t)=-D_y M(tf)/M(tf)$，导数在 $tf$ 处取单站方向。则
$$
    \partial_{J_{yz}}\log M(tf)
     =-D_yD_z\log M(tf)-F_y(t)F_z(t)-G(y,z)
$$
同样各 $D$ 均在 $tf$ 作用。于是按幅角原理及分部积分，
$$
 \begin{aligned}
    \partial_{J_{yz}}S_\phi
       &=2\oint_*t^{-3}\phi'(t^{-2})\partial_{J_{yz}}\log M(tf)\,dt,\\
    D_yD_z S_\psi
       &=2\oint_*t^{-1}\psi'(t^{-2})D_yD_z\log M(tf)\,dt.
 \end{aligned}
$$
相加后 $G$ 的积分为零，仅剩 $-2\oint_* t^{-3}\phi'(t^{-2})F_y(t)F_z(t)\,dt$。令 $\ell=t^{-2}$ 并代入根分解，得
$$
       \oint_* \ell\phi'(\ell)
         \left(\sum_r\frac{q_r(y)}{\ell-x_r}\right)
         \left(\sum_s\frac{q_s(z)}{\ell-x_s}\right)d\ell .
$$
留数给 (1)，不必在重根处选分支。取 $\phi(x)=\log x$ 或 $x$ 即得 (2)。后一情形的 $c^{[1]}$ 在两个所选谱点间恰为一，跨越截断则非负。无穷级数用 $\sum q_r=Gf$ 收敛。对无限体积可直接用同一分解和导数证明。

## 2　扣掉显式光滑项的物理用途

以下为临界候选。取一枚实际切线及非负非零光滑紧支三维源 $f$，使用[全复迹稿第 5 节](entiretrace.md)、[短弦 (6)](bisector.md)及[热荷稿 (4)](thermalmetric.md)的候选输入。令 $V$ 为远离 $f$ 支撑的开片，$y,z\in V$ 是两个不同的三维点。$D_y$ 改为源的点方向，按分离点密度读。对任意与源分离的局部插入 $O$ 定义
$$
      \mathcal J_O L=
       2\oint_* \frac1t
          \left(\frac{E[O e^{itX(f)}]}{M(tf)}-E[O]\right)dt .
                                                                    \tag{3}
$$
这只是线性响应，不要求在极限给 $O$ 定义有限剂量重权。对固定 $O$ 的格点涂抹可先重权再微分。于是 (2) 中 $\partial_{J_{yz}} L$ 换为 $\mathcal J_{X(y)X(z)} L$。由 (3) 中的分离预测，也可直接把 (2) 的证明逐项用于极限中的点。此时 $K$ 由同一份 $F_y(t)F_z(t)$ 的轮廓积分给出，在 $V\times V$ 联合光滑，包括对角，因一阶点方向只需单点与 $f$ 分离。所有固定阶光滑性由[磁差分 (1)][diff]和远源 Wick 矩得到。

设 $H(y,z)=D_yD_z S$。按短弦，$\mathcal J_{X(y)X(z)} L\to0$ 当 $y\to z$，局部一致，故 $H$ 连续延拓，$H(y,y)=K(y,y)$，亦与根流量稿 (2) 的局部迹相合。定义两枚反号磁针方向的二阶读数
$$
   B(y,z)=\tfrac12[H(y,y)+H(z,z)-2H(y,z)] .
$$
可各先以紧支小概率窗逼近，再取极限。则精确有
$$
   B(y,z)=\mathcal J_{X(y)X(z)} L
                         +\tfrac12[K(y,y)+K(z,z)-2K(y,z)] .
                                                                    \tag{4}
$$
最后一项在紧部为 $O(|y-z|^2)$。这里用了 $K$ 对称光滑，且没有要求 $H$ 有界二阶空间导数。

## 3　热与剪切均由一个排名截断的曲率读取

在 $p\in V$ 取一组正交方向 $e_i$，写
$$
      B_i(s)=B(p-se_i/2,p+se_i/2),\qquad
      \bar B(s)=\tfrac13\sum_i B_i(s).
$$
记 $q(s)$ 为磁二点，$A_X(s)=q(s)a_X(s)$ 为短弦完整热荷，$\gamma_X(s)$ 为[短弦 (6)](bisector.md)中的有号剪切系数。则对同一有限谱截断，
$$
 \boxed{\begin{aligned}
        \lim_{s\downarrow0}\frac{\bar B(s)}{A_X(s)}
                              &=\mathcal J_{\epsilon(p)} L,\\
        \lim_{s\downarrow0}
           \frac{B_i(s)-\bar B(s)}{q(s)\gamma_X(s)}
                              &=\mathcal J_{S_{ii}(p)} L .
 \end{aligned}}                                                       \tag{5}
$$
$S_{ii}$ 在右端指应力的无迹分量。事实上短弦展开的余项是对外预测二次范数中的估计，故可与远端指数配对并在固定轮廓上积分。热项用 $A_X(s)\gtrsim s^\rho$，$\rho<1$，而剪切项用 $|\gamma_X(s)|\asymp s^3$ 和 $q(s)\gtrsim s^{-2\alpha}$。由 $\alpha>1/2$，式 (4) 中显式的正根配对项造成的 $O(s^2)$ 误差对两项都可忽略，剪切行省出的相对幂至少是 $2\alpha-1$。无需先把温度换成物理质量，也无需先取所有排名。

因此一条最近邻耦合与有号磁窗形变可以在**固定有限谱段**的响应里精确对消其主导部分。这份对消本身未迫使剪切右端消失。特别地，(2) 的逐项正性不允许把 $B_i-\bar B$ 中两种相反方向的变化分别估计后断言差有符号。还没有给出伸缩流的停止定理。

[diff]: ../../20261213-single-source-dynamics/work/difference.md
