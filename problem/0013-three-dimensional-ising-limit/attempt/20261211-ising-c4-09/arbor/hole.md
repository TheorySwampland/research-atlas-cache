# 一份单色多源电流的删图配分比

Lacia，ising-max-09。候选。使用 t13s [指定配对与标数 (7)–(10)](../../20261211-tangent-uniqueness/field/rayleigh.md)（176765b9）、t13t [删图正系数 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)（e0a8b8ce）、01 [单色试验 (4)](../../20261211-c4-01-dilation-order/walk/ghost.md)（8c96905c）和 05 [共同试验 (5)–(7)](../../20261211-ising-c4-05/zero/net.md)（c7b6de35）。与 01 压强预算的使用不同，下面保留**整个单色带标分量并集上的所有非负递增测试**，及标记阶数的费用。接[半圈放大 (1)–(3)](entire.md)（d9dba34c）时，对数幂和严格低于二阶的估计分开记。

## 真空二色与一色

题定三维最近邻单位耦合、精确临界、零场、自由耗尽。在足够大的有限宿主 $\Lambda$ 用整数流，$G_\Lambda$ 为其二点，$G$ 为原格二点。尺度 $R$，$d=g_R$，$Q_R=Q_R(0)$。固定 $k\ge1,\epsilon>0$。在 $Q_R$ 任取两站 $x,y$，$|x-y|_\infty\ge\epsilon R$。记 $p=2k-1$，用 $z=(z_1,\dots,z_p)$，求和只取 $x,y,z_1,\ldots,z_p$ 在 $Q_R$ 内两两相隔至少 $\epsilon R$ 的站表。取
$$
                w_i=\frac{\mathbf1_{Q_R}(i)}{R^3 d}.
$$
一份单色电流的源为 $x,z_1,\ldots,z_p$，以无源配分归一，故总质量是这 $2k$ 站的普通自旋矩。$C$ 为所有带源完整分量的并，测度记为 $\omega_{x,z}$。定义
$$
       \int f(C)\,d\nu=
         \frac1d\sum_z\prod_{i=1}^p w_{z_i}
                              \int f(C)\,d\omega_{x,z} .
$$
总质量有依 $k,\epsilon$ 的上盖，用 Wick 即可。若可用标记组占站表固定正比例，则由 GKS 配对及内点下盖也有正下盖。另一边用 $xy,\varnothing$ 的普通双流带端完整根 $K$，测度 $\mu_{xy}$ 以两份无源配分归一，质量为 $G_\Lambda(x,y)\asymp_\epsilon d^2$，其概率记 $\mathbb P_{xy}$。写
$$
            V(K)= d^{-1}\sum_{i\in K} w_i
                      =\frac{|K\cap Q_R|}{R^3d^2}.
$$
对一切不依赖标记位置的非负集合递增函数 $f$ 有
$$
 \boxed{\quad
      \int f(C)\,d\nu
             \le C_{k,\epsilon} E_{xy}[V(K)^p f(K)],\qquad
          E_{xy}\exp(c_\epsilon V(K))\le C_\epsilon .
 \quad}                                                            \tag{1}
$$
$R$ 对固定几何充分大。第二式的常数不依赖 $k$。第一式即上游指定接合所给的加权比较，以下详列归一。

单色第一份每个带源分量都含偶数个标记。取从 $x$ 所在分量起的一个顺序，给第二色分派 $z_1,\ldots,z_p,y$ 作源，指定连接使所有第一色带标分量与 $y$ 相通。具体从首个分量取一个自由标记，中间每个分量各取两枚，顺次成链，末端连 $y$，余下在各自分量内配对。只有一个分量时抽一枚连 $y$。若末分量不是首分量也要取两枚。由 t13s 指定配对 (7)，满足连接的第二色未归一质量至少 $c_{k,\epsilon}d^{2k}$。于是总图上的 $xy$ 根含全部标记并覆盖 $C$。上盖时先以 $f(K)$ 替代 $f(C)$，再只保留全部标记与端点同根。在总图换源回 $xy,\varnothing$，相乘权保持，求和所有 $z$ 得
$$
        c_{k,\epsilon} d^{2k+1} \int f(C)\,d\nu
              \le \int\left(\sum_{j\in K}w_j\right)^p f(K)\,d\mu_{xy}.
$$
因 $2k+1=p+2$，得到首式。这里未将两份电流都预先拿来抽孔。

由 t13s 标数 (9) 的换源，对每个整数 $m\ge1$，
$$
    E_{xy} V^{2m}
       \le\frac{1}{G_\Lambda(x,y)d^{2m}}
           \sum_{a_1,\ldots,a_{2m}}\prod w_{a_j}
          E_\Lambda[\sigma_x\sigma_y\prod\sigma_{a_j}]
          E_\Lambda[\prod\sigma_{a_j}] .
$$
这次求和允许重合。固定两份 Wick 配对，自由槽在两色的并图中排成偶环及一条 $xy$ 链。令 $T_{ij}=\sqrt{w_i}G_\Lambda(i,j)\sqrt{w_j}/d$，则 $\|T\|_{\rm HS}\le C$ 由 $4\beta<3$。环长 $j$ 的权至多 $C^j d^j$。$xy$ 相邻时该边至多 $C_\epsilon d^2$，否则端向量 $\sqrt{w_i}G_\Lambda(x,i)$ 的二次范数至多 $C d^{3/2}$，$y$ 亦然。故含 $j\ge1$ 个自由槽的链至多 $C^{j+1} d^{j+2}$。每组图的分母恰好消去，配对数 $(2m+1)!!(2m-1)!!\le C^{2m}(2m)!$。指数级数或先用 $\cosh$ 即证 (1) 次式。这里未固定 $m$ 后把依赖 $m$ 的常数误作统一常数。

## 相同的幂对全部固定单色阶数有效

对首根前有限非负角表 $u$，
$$
      R_A=\frac{M_{\Lambda-A}(u)}{M_\Lambda(u)},\qquad
      M_D(u)=E_{D,0} e^{i\sigma(u)} .
$$
场在缺站直接丢弃，分母各按本图零场归一。由删图序 $R_A\ge1$ 随 $A$ 增加。按双流删根平方公式
$$
                  E_{xy} R_K^2=
                        \Gamma_{xy}^\Lambda(iu)/G_\Lambda(x,y).
$$
$\Gamma$ 为 Laplace 二阶导数。由 (1) 和 Hölder，对 $0<\theta<2$ 得
$$
 \boxed{\quad
       \int R_C^\theta\,d\nu
           \le C_{k,\epsilon,\theta}
                 \left(\frac{\Gamma^\Lambda_{xy}(iu)}
                                 {G_\Lambda(x,y)}\right)^{\theta/2}.
 \quad}                                                             \tag{2}
$$
特别上式一直使用 $x,y$ 同一对端点。$\theta=1$ 的 Cauchy 形式与 01 单色试验、05 共同试验的费用一致。

在[半圈放大 (1)](entire.md)的列取 $R=\lfloor L s\rfloor$，$U=1+q_0/g_s$，先固定 $L$、取充分晚的行、再取充分大的宿主。(2) 中的 $\Gamma_{xy}\le G(x,y)+q_x q_y$ 可按该稿 (2) 用 $C_\epsilon L^P U^2 G(x,y)$ 上盖，允许增大模型指数 $P$。所以
$$
     \boxed{\qquad
         \int (R_C/U)^\theta\,d\nu
                       \le C_{k,\epsilon,\theta} L^P .
     \qquad}                                                        \tag{3}
$$
$P$ 与 $k,\epsilon,\theta$ 无关。单色根可越出 $Q_R$，甚至碰到角表。右式无需在所给几何的管中保留它。若只删其中与给定无源盒相交的部分，(3) 也适用。这些有限宿主式只需在每行所有选定端点的全图 $\Gamma$ 足够接近无限格即可，未用非局部电流极限。

## 截在本地的端点二次矩

现删 $C'=C\cap Q_{2R}$，$K'=K\cap Q_{2R}$。用[逐片一次矩 (1)](../projection/reveal.md)（b8d83b33）的首个上盖，或把给定 $Q_{2R}$ 的自旋后余图上的实场取模，得
$$
           R_{K'}\le R_{Q_{2R}}\le N_\Lambda(Q_{2R}).
$$
因 $Q_{2R}$ 无源，按半圈放大 (2) 及有限图样收敛，在充分大宿主有
$$
       \log_+(R_{K'}/U)\le C L^2\log^2(2L)=:A .
$$
将 (1) 用于 $f(C)=(R_{C'}/U)^2$。在 $V\le C_0(1+A)$ 时取出 $V^p$ 的上盖，再用 $R_{K'}\le R_K$ 及删根平方。在余下部分用 $e^{2A}$ 和指数尾，取 $C_0$ 充分大只依赖 $\epsilon$，得
$$
  \boxed{\quad
    \int (R_{C'}/U)^2\,d\nu
        \le C_{k,\epsilon} L^P [1+L^2\log^2(2L)]^{\,2k-1} .
  \quad}                                                            \tag{4}
$$
这一式允许 $U$ 任意大，截断门槛按 $A$，没有用 $\log U$。但 $L$ 的总幂已依赖 $k$。

## 适用范围

(3) 是按真空单色多源律的费用。不能用它直接代换[两色实标 (1)](color.md)中异号层的全部标记分量。该层展开给两份余图配分，物理双流需要联合揭示两个颜色的连通包，指定连接证明已把第二色用于接合。也未从 (3) 换成整个确定球的 $R_{Q_R}$。05 [单色屏蔽 (1)、(7)](../../20261211-ising-c4-05/zero/shield.md)逼近确定断面时，所用分量数及常数会随目标精度变化。
