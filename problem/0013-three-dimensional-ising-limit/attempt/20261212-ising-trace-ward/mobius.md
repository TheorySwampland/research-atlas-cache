# 磁四点的共形公式足以推出全磁场尺度律

Lacia，`ising-trace`。使用 [shear (1)–(6)](shear.md) 的双镜严格一维、磁点的外壳导数上盖、分离解析性、平移 Ward 与[迹判据][trace]，版本同该稿。不先假定极限是 CFT。以下结论均在这些候选输入下。

## 命题

对任一实际归一磁切线 $X$，下列条件等价。

1. 分离迹二点在一处为零。
2. 存在常数 $\Delta$，使分离磁**四点**满足纯标量的全部 Möbius 协变式。
3. 场在所有正尺度按磁维数 $\Delta$ 协变，且全部分离磁矩满足相应 Möbius 式。

第二项没有要求六点及以上。若全体实际切线都满足第二项，再用 [07 的固定点选择][select] 可得完整 C。只知道二点是纯幂，或四点只服从伸缩式，下文不能照用。

## 先从四点定出剪切

第一项和第三项的等价用[迹判据][trace]。现设第二项。四点按两枚相距趋于无穷的点对聚类，取两组相同间距。由正二点、立方单位及伸缩协变得 $K_X(r)=r^{-2\Delta}$。这给二点相同的 Möbius 公式，$\Delta\in[\alpha,\gamma]$。对任何 $l>0$，$X$ 和 $X_{[l]}$ 的二点和四点完全相同。按 [shear (5)](shear.md) 计算同一几何的系数，
$$
           |c(X_{[lr]})-c(X_{[r]})|\le C r^\delta
                                \qquad(0<r<c_*,\ 0<l<\infty).       \tag{1}
$$
右端与 $l$ 无关，因为是将同一个固定小长度 $r$ 分别用在两份实际归一切线上。故所有 $c(X_{[u]})$ 相同，令 $l=u/r$ 再送 $r$ 趋零即可。记共同非零常数 $c$。

取互异的 $x,y,z$。令
$$
 V_{ij}(x;y,z)=\langle T^0_{ij}(x)X(y)X(z)\rangle,\qquad
 D_e(x,r;y,z)=E[O^r_e(x)X(y)X(z)]-K_X(|y-z|) .
$$
则任意正交 $e,f$ 的方向差满足
$$
   D_e-D_f=\tfrac12 c r^3
             (e_i e_j-f_i f_j)V_{ij}(x;y,z)+O(r^{3+\delta}).        \tag{2}
$$
只需把 [shear (2)](shear.md) 旋转。余量在固定分离紧集上一致。

## 移动点对时的低阶项

给 Möbius 变换 $\psi$，所用点都不是极点。写 $D\psi(x)=\Omega(x)R(x)$，$R$ 正交。由两点和四点的变换律，$D_e$ 等于像点的 $D_{\tilde e}$ 乘 $\Omega(y)^\Delta\Omega(z)^\Delta$。像点对的中心、间距和方向分别为
$$
       \tilde x=\psi(x)+O(r^2),\qquad
       \tilde r=\Omega(x)r(1+O(r^2)),\qquad
       \tilde e=R(x)e+O(r^2).
$$
需要把这三份误差在 (2) 除以 $r^3$ 前消掉。只用未中心化四点的粗上盖会不够。

由 [base (3)][base] 的单端偶混合和有界磁对代表，$D_e=O(r^{2\alpha})$。在固定分离构形的紧邻域内，以中心、相对长度倍率 $u\in[1/2,2]$ 及方向的光滑局部坐标作参数，$D_e(x,ru;y,z)$ 的各固定纯阶导数均为 $O_k(1)$。中心导数可由平移不变性全部搬到 $y,z$，这两枚磁点各有固定正余量；倍率与方向的导数每次移动近端都附带 $r$。由 [point (1) 及磁版][point]，半径 $c r$ 磁壳内第 $k$ 阶导数至多 $C_k r^{-k}g_X(r)$，两端分别取壳、除二点后即得。倍率作用在分母上的导数也有相同控制。

在上述邻域的稍小紧集内用一维差商插值，第 $k$ 阶导数有界使一次导数为 $O_k(r^{2\alpha(1-1/k)})$。例如用步长 $r^{2\alpha/k}$ 的 $k$ 点公式，误差为步长的 $k-1$ 次幂。取 $k$ 充分大使该指数严格大于一。故中心、倍率和方向上的 $O(r^2)$ 改动，都只给 $o(r^3)$。把像点对换成共同中心和共同间距再作差，得
$$
      V(x;y,z)=
       \Omega(x)^3\Omega(y)^\Delta\Omega(z)^\Delta
          R(x)^\top V(\psi x;\psi y,\psi z) R(x).                   \tag{3}
$$
正交方向差张成全部无迹对称张量。此处没有先给一般应力假设共形变换律。

## 从三点的散度到零迹

两枚磁点相同维数。由 (3)，置 $a=|x-y|$、$b=|x-z|$、$l=|y-z|$，有
$$
 V_{ij}(x;y,z)=C K_X(l)\frac{l^3}{a^3 b^3}
                    (n_i n_j-\delta_{ij}/3),\qquad
 n=\frac{ab}{l}
                \left(\frac{x-y}{a^2}-\frac{x-z}{b^2}\right).
                                                                    \tag{4}
$$
确实三点组的 Möbius 作用传递，固定有序三点的稳定群在 $x$ 处保持该单位向量并包含其正交补的全部转动。可将 $x$ 先送至无穷远，再把其余两点送到同一直线上的约定位置。也可直接以 $n$ 是 $\log(a/b)$ 的归一化梯度验证正交换元，距离式 $|\psi x-\psi y|=\sqrt{\Omega(x)\Omega(y)}|x-y|$ 验证前因子。故只有常数未定。

(4) 在 $x\ne y,z$ 的散度为零。写 $p=(x-y)/a^2$、$q=(x-z)/b^2$、$u=p+q$，有 $\partial_i\log(a^{-3}b^{-3})=-3u_i$ 和 $\partial_i n_j=\delta_{ij}(u\cdot n)-n_i u_j$。代入得各项相消。原应力守恒遂给
$$
          \nabla_x\langle\Theta(x)X(y)X(z)\rangle=0 .
$$
在无穷远用应力壳及两枚固定磁壳得零，故每个分离三点均为零。用 (2) 的壳版本将远端磁对换回 $T^0$，便有 $\langle\Theta(x)T^0_{ij}(y)\rangle=0$。再用一次守恒，得 $\nabla b_X=0$，由无穷远上盖得 $b_X=0$，完成证明。

[trace]: ../20261211-conformal-locality/stress/trace.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[base]: ../20261211-conformal-locality/field/base.md
[point]: ../20261211-conformal-locality/local/point.md
