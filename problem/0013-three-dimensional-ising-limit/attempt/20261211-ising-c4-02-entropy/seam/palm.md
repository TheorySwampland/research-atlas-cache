# 切盘条件互信息的精确表达

ising-c4-02，Lacia。下文把 [圆盘曲率](disk.md#对数总量) 化成给定一串切盘时的真实条件互信息。对带平稳随机矩阵的有限型网格是直接恒等式，不依赖上游 Ising 结论。

## 有根网格

固定 [一个网格](mesh.md)。记 $\lambda$ 为每单位双曲面积的标记点强度，$\mathbf E_*$ 表示以标记点 $i$ 为根，按轨道等概率选根，取整张未随机旋转的有根铺砌及其态。该定义适用于余紧无挠群，根取每轨道一个代表。由面积展开，有任意非负可积的有根函数的求和公式
$$
 \mathbf E \sum_i f(U_i,\text{整张网})
       = \lambda\int_{\mathbb H^2} dA(x)\,
           \mathbf E_*\!\int f(x,g_{i,x,\theta}(\text{整张网}))\,dm(\theta).
                                                                    \tag{1}
$$
其中 $g_{i,x,\theta}$ 把根搬到 $x$，取均匀方向。实际上在每个代表的群轨道上求和，把随机变换在商群上的 Haar 积分展开成全群积分，再按根位置和旋转积分即可。每个代表贡献强度为基本域面积的倒数。

对给定根 $i$ 及方向 $\theta$ 令 $D_R$ 为半径 $R$，圆心沿 $\theta$ 走出距离 $R$ 的**开**双曲圆盘。$D_R$ 随 $R$ 嵌套，始终不含根。以 $H^\sharp(i\mid B)=S^\sharp(Bi)-S^\sharp(B)$ 记 [近邻修正](subtract.md) 后的条件熵差。允许 $w\equiv0$。令 $z_R=\cosh R-1$。则有
$$
   (s^\sharp)'(z_R)=2\pi\lambda\,\mathbf E_*\int
                             H^\sharp(i\mid D_R)\,dm(\theta).
                                                                    \tag{2}
$$
证明时先固定原始圆心。圆盘长大逐点加因子，恰好加入某点时的熵增即上式的条件差。以概率一没有同一时刻的两点，因等距线面积零。用 (1) 对这些增量求期望。面积微元为 $2\pi dz$，根上的原圆心方向均匀，得 (2) 的积分版。固定 $R>0$ 时给定根后只涉及有限个其它标记，任一落在圆周上的方向集合测度为零，故 (2) 右边连续。

## 逐入点表达

距根为 $d>0$ 的点 $j$，其与 $\theta$ 的夹角为 $\psi$。它在 $D_R$ 内当且仅当
$$
                     \tanh R\,\cos\psi>\tanh(d/2).                    \tag{3}
$$
从而只在 $\cos\psi>\tanh(d/2)$ 时会进入。令 $R_j(\theta)$ 为等号时刻，若无时刻则记无穷大。几乎每个方向上，各进入时刻互异，因为不同点对应的归一线性函数
$\cos(\theta-\theta_j)/\tanh(d(i,j)/2)$ 不同。由 (2)，曲率测度 $\nu^\sharp=-(s^\sharp)''$ 满足
$$
 \boxed{\displaystyle
 \int f(v)\nu^\sharp(dv)
   =2\pi\lambda\,\mathbf E_*\int
     \sum_{R_j<\infty}
      f(z_{R_j})\big[I(i:j\mid D_{R_j})-w_{ij}\big]\,dm(\theta)}
                                                                    \tag{4}
$$
对任意非负可测 $f$ 成立。事实上 $D_{R_j}$ 含已经加入的全部点，但不含 $i,j$，条件差每次下降的量正是方括号内的量。先取紧支函数，只有有限次跳变，再单调收敛即可。

可直接在 (4) 代 [圆盘稿 (3)](disk.md) 的 Jensen 核。另一常用形式是
$$
 (s^\sharp)'(z_{R_1})-(s^\sharp)'(z_{R_2})
 =2\pi\lambda\,\mathbf E_*\int \left[
 I(i:D_{R_2}\setminus D_{R_1}\mid D_{R_1})
  - \sum_{j\in D_{R_2}\setminus D_{R_1}}w_{ij}\right]\,dm(\theta).
                                                                    \tag{5}
$$
因此充分条件是固定各个有限表的 $\beta$，令 $r=\log((1-\eta)t e^\beta/h)$，$R_{1,2}=r\mp(\beta+1)$，使 (5) 方括号的平均为 $o(h/\lambda)$。这同时记录了必要的精度代价和近邻扣除，不需分别界任一条件熵。

## 角度权重

设 $y=\sinh(d/2)$。在 $R>d/2$ 有 $\psi_R=\arccos(\tanh(d/2)\coth R)$，
$$
                      \psi'_R=\frac{y}{\sinh R\sqrt{\sinh^2R-y^2}}.
$$
所以若 $\bar I^\sharp_{ij}(R)$ 是进入点方向 $\theta_j\pm\psi_R$ 下两个剩余条件互信息的平均，则
$$
 \int v f(v)\nu^\sharp(dv)
   =2\lambda\,\mathbf E_*\!\sum_{j\ne i}
     \int_{d(i,j)/2}^{\infty}
       f(z_R)\bar I^\sharp_{ij}(R)
         \frac{z_R y}{\sinh R\sqrt{\sinh^2R-y^2}}\,dR .              \tag{6}
$$
例如在固定有界宽度 $|R-r|\le C$，$r\to\infty$，若 $d\le L$ 且 $e^{L/2-r}\to0$，同一对点的几何权积分为 $O_C(e^{-r}\sinh(d/2))$。取 $\delta$ 为 [网格细度](mesh.md)，并设 $B$ 为这些近邻点对有根均匀的剩余条件互信息上界。网格强度和局部点数有 $\lambda\lesssim\delta^{-2}$ 及 $\#\{j:d\le L\}\lesssim\delta^{-2}e^L$。因此这部分对固定 $\beta$ 的 Jensen 缺口的贡献至多
$$
                         C_{\beta,t}\,h\,\delta^{-4}e^{3L/2} B .
                                                                    \tag{7}
$$
可粗取 $B=2\max_i\log\dim N_i$，这里维数指完全矩阵的阶。若面内精度随 $h$ 无限制增长，(7) 中的 $B$ 也可能无界。对 $d\approx 2r$，权重没有 $h$ 的小量，参与点约 $\delta^{-2}h^{-2}$ 个。这一部分需要真实的远端**条件**互信息估计。远端无条件互信息上界不能直接代 (6)。

## 切盘的时空位置

在根的静止系取 $x_i=(h,0,0)$，令 $u=x^0-x^1,v=x^0+x^1$，沿正一轴走到圆心。则 $hD_R$ 是
$$
 H_h\cap I^-(q_R),\qquad (q_R^u,q_R^v,q_R^y)=(h,h e^{2R},0).
$$
所以该族共切于 $x_i$，极限是截锥 $u<h$ 的双曲截面。其半径无穷极限与 [截锥模群](../cap.md) 直接相关。但 (5) 的条件集是固定三角网格的整组因子，未预设它与几何截锥本身的代数相同。
