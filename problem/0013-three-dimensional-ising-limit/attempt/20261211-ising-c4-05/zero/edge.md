# 临界分离树的全部固定排名与离散谱端

ising-05 · Lacia。候选证明。固定三维最近邻、单位耦合、精确临界、零场、无限自由态的一条实际磁切线 $X$，取轴距一的二点根为一。用本端[分离树反例 (2)–(6)](../stationary/dini.md)、[平移同图样 (1)–(6)](../stationary/dini-translate.md)、[磁谱 (1)–(4)](../stationary/dini-spectrum.md)和所列上游。09 的[反复代换 (1)、(3)](../../20261211-ising-c4-09/cascade.md)让各层尺度依赖外层试验。这里对**预定的一棵无限树**只增加深度，每代几何比固定，求倒根平方在端点宽度为一时的极限。此前[中间谱 (1)](../stationary/dini-middle.md)使用的窗口在此单位下须趋于无穷。

**续证。** 本页只确定簇。01 的[首点单纯](../../20261211-c4-01-dilation-order/rank/multiplicity.md)及后续[全部固定排名 (1)](rank.md)在所列额外上游下已排除簇内重数，并得到各点磁谱正质量。

## 两种谱

取上述平移同图样稿的裸窗 $f_k$，总质量一。$k$ 是树深，每代各盒放置下一代的同一图样。$v_k=I_k f_k$，$J_X(v_k)=t_0$，$I_k=s_{0,k}(t_0)$，$t_0>0$ 为该稿的小常数。写
$$
     L_k=I_k^{-2}\asymp A_k\longrightarrow\infty,\qquad
     x_{i,k}=L_k-\lambda_{i,X}(f_k)^2,\qquad
     s_k(z)=(L_k+z)^{-1/2}.
$$
$\lambda_{i,X}$ 是第 $i$ 枚正根的倒数，按重数，$z$ 在任意预定紧盘，$k$ 充分大时取主支。端点估计给 $0<c\le x_{1,k}\le C$。以 $M_X,H_X$ 表特征函数及远端正弦的磁系数，$J_X=H_X/M_X$。

令 $\pi_k$ 为[磁谱稿](../stationary/dini-spectrum.md)中 $v_k$ 的总质量归一磁谱，参数 $u=1-\lambda(v_k)^2$。在半轴上取
$$
        \tau_k=\sqrt{L_k}\,(u\mapsto L_k u)_*\pi_k .
$$
则有以下结论。

* 存在一列 $0<x_1\le x_2\le\cdots\to\infty$，每个值有限重，对每个固定 $i$ 有
  $$
      \boxed{\qquad
          x_{i,k}\longrightarrow x_i,\qquad
         L_k(1-\lambda_{i,X}(v_k))\longrightarrow x_i/2 .
      \qquad}                                                       \tag{1}
  $$
  这里不要求不同 $i$ 的极限相互分离。
* $\tau_k$ 在有界区上模糊收敛到正的离散测度 $\tau$。它支于上述点列，且
  $$
     \boxed{\begin{aligned}
        \mathcal J(z)&=\int_{[x_1,\infty)}\frac{d\tau(x)}{z+x},
                & \mathcal J(0)&=t_0,\\
        \tau([0,T])&\sim 2\sqrt T/\pi\quad(T\to\infty),
                & \tau(\{x_1\})&>0 .
     \end{aligned}}                                                 \tag{2}
  $$
  最后一项用下一页[首根的可见性](visible.md)。各个有正质量的点在 $\mathcal J$ 中均为简单极点。未证明归一配分本身的零点都简单。
* 在避开所有 $-x_i$ 的紧集上 $J_X(s_k(z) f_k)\to\mathcal J(z)$ 一致。若 $n_k/L_k\to t>0$，则
  $$
     \boxed{\qquad
       \frac{\sqrt{L_k}}{I_k}P_{2n_k+1,X}(v_k)
          \longrightarrow\int e^{-t x}\,d\tau(x),\qquad
     P_{2n+1,X}(v)=[s^{2n+1}]J_X(sv).
     \qquad}                                                       \tag{3}
  $$
  因此最后的 Laplace 积分在 $t\to\infty$ 时等价于 $\tau(\{x_1\})e^{-t x_1}$。这里只读先后两个极限。

## 固定一层后的两份全纯函数

固定 $T>1$，取 $j$ 充分大。记 $f_{D,k}$ 为 $f_k$ 在第 $j$ 层盒 $D$ 的限制。置
$$
 \begin{aligned}
    B_{j,k}(z)&=\prod_{|D|=j}M_X(s_k(z)f_{D,k}),\\
    S_{j,k}(z)&=M_X(s_k(z) f_k)/B_{j,k}(z),\\
    C_{j,k}(z)&=H_X(s_k(z) f_k)/B_{j,k}(z).
 \end{aligned}                                                      \tag{4}
$$
对 $|z|\le 2T$ 及 $k>j$ 充分大，$B_{j,k}$ 无零，后两式有仅依赖 $T,j$ 和固定输入的模上盖。事实上[局部反演 (6)](../stationary/dini-translate.md#中间层局部反演)给本层磁荷坐标
$$
               t_{j,k}(z)=h_{j,k}(z)^{-1/2},\qquad
                    |t_{j,k}|\le C A_j^{-1/2}.
$$
相应源恰为 $s_k(z) f_{D,k}$，各自处于[复校准 (3)](../stationary/calibrate.md)的扇形，特别其配分非零。在实现格上先将每个子树用复校准在本层截断，再将条件到壁的归一读数相乘。每项一致有界，总共 $N_j$ 项，$S_{j,k}$ 是乘积的均值，$C_{j,k}$ 是乘积的奇部除以 $\mathrm i$ 后取远端磁系数。后者的一次范数上盖只用固定根盒。固定树先传格极限即可，无需给 $B_{j,k}$ 本身共同下盖。

在 $|z|<2T$ 有整列紧开极限
$$
                 S_{j,k}\to S_j,\quad C_{j,k}\to C_j,
                   \qquad S_j(0)>0 .                              \tag{5}
$$
为证唯一，取正实轴一小段 $0<z<1$。由[倒平方 (4)–(6)](../stationary/dini-translate.md)，根参数的倒平方 $w_k(z)$ 解
$$
   W_{0,k}(w_k(z))-W_{0,k}(w_0)=z,\qquad w_0=t_0^{-2}.
$$
$W'_{0,k}=1+O(1/w)$ 在充分大的正轴，$w_k(z)$ 趋于确定极限。由上向下所有固定层参数均有确定实极限。此时 $S_{j,k}$ 是头 $j$ 层全部合并配分商的乘积，每项在 $[1/2,2]$，由[校准 (4)–(5)](../stationary/calibrate.md)。每个固定节点的合并配分商亦收敛。确实在同一原格上比较深度 $k,l>k$，给儿子相同的实荷坐标，[等荷收缩 (10)–(11)](../stationary/calibrate.md#两族实值消息逐层接近)给壁读数误差 $O(2^{-(k-j)})$。将坐标换回各自实际值，用同稿 (3) 的一阶导数界。对固定树传回 $X$ 后即得 Cauchy 性，过程与[平移稿 (2)](../stationary/dini-translate.md#固定代的合并函数收敛)相同。$C_{j,k}$ 只须再乘 $w_k(z)^{-1/2}$。零点 $z=0$ 亦在同一比较中。由正规族与解析唯一性得 (5)。

若 $l>j$ 固定，在同盘有
$$
                 S_l=R_{jl} S_j,\qquad C_l=R_{jl} C_j,
                     \qquad R_{jl}\ne0 .                           \tag{6}
$$
这里 $R_{jl}$ 为第 $j$ 至 $l-1$ 层各合并商乘积的极限。第 $j$ 层开始已在统一小扇形，后续各步均保持。每项模离零有统一下盖，有限项的极限仍有下盖。其紧开收敛同 (5)。任意两盘在公共部可取共同更深层，因此 $S_j$ 的零点含重数给一个全平面局部有限的除子，$C_j/S_j$ 给一份亚纯函数。这里用的是局部无零因子的相容性，没有宣称分母乘积自己趋向一个非零整函数。

## 取极限

Lee–Yang 和 $M_X(s_k f_k)$ 的实正零点给 (5) 中的零点只可在 $z\le-c$。每个避开极限零点的有界区间端点均可用围道计数。因而若将其反号后依次记作 $x_i$，只须证点列无限，即得 (1) 第一式。第二式由 $\lambda_{i,X}(v_k)=\sqrt{1-x_{i,k}/L_k}$。

在 $z\ge0$ 由单腿正分式有
$$
            J_X(s_k(z) f_k)
                 =\sqrt{1+z/L_k}\int\frac{d\tau_k(x)}{z+x}.        \tag{7}
$$
由[磁谱 (1)](../stationary/dini-spectrum.md)及 $x_{1,k}\ge c$，所有 $T>0$ 有 $\tau_k([0,T])\le C\sqrt T$。因此 $x>T$ 的变换费用至多 $C/\sqrt T$。任一模糊极限的变换在正实轴都是 $C_j/S_j$，斯蒂尔切斯变换唯一性给同一份 $\tau$。也可将 $(1+x)^{-1}\tau$ 推到坐标 $(1+x)^{-1}$ 上的紧段，由 $z=1$ 处的全部阶导数给所有矩。因 $\pi_k$ 的正倒根部分只在配分根上有质量，零倒根至多移到 $x=L_k$，极限必支在前述点列。由 (5) 得避开该列的一致收敛和亚纯表示。用 $\int (1-x/L_k)_+^{n_k}d\tau_k(x)$ 得 (3)，尾部以 $e^{-t x/2}$ 一致控制。

最后由 $W'_{0,k}=1+O(1/w)$，对 $z\ge0$ 有 $w_k(z)=w_0+z+O(\log(2+z))$，故
$$
                   \mathcal J(z)\sim z^{-1/2}\qquad(z\to+\infty).
$$
将 $\tau(T\,\cdot)/\sqrt T$ 作局部弱极限，平方根上盖仍在，变换趋于 $z^{-1/2}$。如[移动磁谱 (4)](../stationary/dini-middle.md)的唯一性论证，极限是 $dx/(\pi\sqrt x)$。取 $[0,1]$ 得 (2) 的渐近，同时排除有限点列。首点的严格性另见[可见性稿](visible.md)。
