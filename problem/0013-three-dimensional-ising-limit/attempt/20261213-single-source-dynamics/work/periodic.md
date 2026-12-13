# 固定周期、保留大格镜面的真实临界压力

这是[磁源传递](probe.md)和[面斜键稿](diagonal.md)第 2–3 节的周期版本。这里只给区分临界和两侧非零热幅所需的输入，不预设新相界有导数。

## 设定

固定偶整数 $m$。在 $\mathbb Z^3$ 上取最近邻耦合 $J$，各边的无量纲强度在固定正常数区间，保持 $m\mathbb Z^3$ 平移和下列镜面对称
$$
          x_i=km/2,\qquad x_i\pm x_j=km,\qquad k\in\mathbb Z.
$$
只要求所列镜面对称，不要求在每个微观格点都能交换坐标轴。取射线 $\theta J$ 上的真实磁临界点，以下约定 $J$ 已含该临界倍数。由正下界与上界可统一夹住临界倍数。零场自由态二点写 $G_J(x,y)$，令
$$
 \chi_l^J(x)=\sum_{|y-x|_\infty\le l}G_J(x,y),\qquad
                 \chi_l^J=\chi_l^J(0).
$$
统一有
$$
 c_m L/l\le \chi_L^J/\chi_l^J\le C_m(L/l)^2,\qquad
 \chi_l^J(x)\asymp_m\chi_l^J,\qquad
 G_J(x,y)\le C_m\chi_l^J/l^3\quad(|y-x|_\infty\ge l).                \tag{1}
$$
常数还可依赖固定的耦合上下界，$1\le l\le L$。若 $s_0$ 亦为 $m$ 的倍数，$J$ 与题定最近邻的差满足[磁源传递 (1)](probe.md)，则对 $R=s_n$ 有
$$
 \frac1{(4N)^3}\log(1+c_m \tau^2 N^4)\le
        \Pi_{J,R}(\tau)\le C_m\tau^{6/5}
                    \quad (N\ge1,\ 0<\tau\le c_m).               \tag{2}
$$
因此若另有纯最近邻 $\beta_c+a_R$ 同时满足磁源传递条件、$0<c\le|a_R|\mathcal T_R\le C$，两者条件比不能在末层及各个固定过去层同时趋同。除下述有限图和射线事实外，前件与面斜键稿相同。

## 周期射线的临界点

为避免对非传递图直接套用传递图版本的尖锐性，说明所需的一小段推广。对射线参数 $\theta$，写
$$
 \varphi_\theta(x,S)=\sum_{u\in S,\ v\notin S}
         \tanh(\theta J_{uv})\,G_{S,\theta}(x,u)
$$
其中有限 $S\ni x$ 用诱导自由图。令 $\theta_0$ 是对每一个站型 $x\bmod m$ 都存在一份有限 $S_x$ 使 $\varphi_\theta(x,S_x)<1$ 的参数上确界。该条件随 $\theta$ 单调，有公共有限半径和严格小于一的公共代价，因为站型有限。由 Simon–Lieb 的有限集不等式沿途每一次用当前点自己的 $S_x$，可知 $\theta<\theta_0$ 时指数衰减且自发磁化为零。这里对正边界的版本可将外壁收成一枚自由鬼点，用从 $x$ 到鬼点的零场相关表示正边界磁化。每一步至少在距外壁超过公共半径时可用，得到同一几何收缩。

反过来若 $\theta>\theta_0$，取 $\theta_0<\theta'<\theta$，在 $\theta'$ 存在一枚 $x$ 对所有有限 $S\ni x$ 均有 $\varphi_{\theta'}(x,S)\ge1$，故在 $[\theta',\theta]$ 上仍如此。用 [Duminil-Copin–Tassion 的引理 2.6，式 (2.5)](https://arxiv.org/pdf/1502.03050)。具体地，在有限自由盒 $\Lambda$ 加均匀正场 $h$，写 $M_\Lambda(x)$ 为 $x$ 的磁化，$\Gamma_\Lambda$ 为截断二点。该引理的有限图换源证明固定起点 $x$，不要求各个起点的磁化相同，给
$$
 \frac d{d\theta}M_\Lambda(x)^2
 \ge 2 c_\Lambda
 \left[\frac{\inf_{S\ni x}\varphi_\theta(x,S)}{\theta}
       (1-M_\Lambda(x)^2)
    -\sum_{u\in\Lambda,v\notin\Lambda}J_{uv}\Gamma_\Lambda(x,u)\right],
 \qquad c_\Lambda=\frac{M_\Lambda(x)}{\max_{y\in\Lambda}M_\Lambda(y)}.
$$
原文随后用传递性的地方在这里作两处调整。第一，沿盒耗尽，$\liminf c_\Lambda\ge c_m>0$，因为有限盒分母不超过全格自由耗尽所得的各型磁化的最大值，而任一型可按周期平移到 $x$ 邻近的固定距离，通过有限路径 GKS 将其全格磁化上盖为 $C_m$ 倍的 $x$ 处磁化。常数在 $[\theta',\theta]$ 统一，也与 $h>0$ 无关。第二，边界和趋零。GHS 给
$$
 h\sum_{u\in\partial_{\rm int}\Lambda}\Gamma_\Lambda(x,u)
 \le M_\Lambda(x)-M_{\Lambda\setminus\partial_{\rm int}\Lambda}(x).
$$
先把内边层的场从零升到 $h$，用导数单调，再用 GKS 删除起始时的零场边层。右端由自由耗尽趋零。于是对 $[\theta',\theta]$ 积分，用导数非负及 Fatou，得终点全格磁化平方至少
$2c_m\log(\theta/\theta')$ 乘一减其自身。令 $h\downarrow0$，所得极限由零场全正态磁化上盖，故自发磁化严格正，沿有限路径可传给任何站。故 $\theta_0$ 等于真实临界点。若真实临界自由磁化率有限，由有限型和 GKS 路径比较，所有型的边界尾都趋零。因此这些型同时满足严格的有限集判据，在参数稍大时仍成立，矛盾。

## 粗格上的镜面和全格磁化率

对有界步长的移动 $x\mapsto x'$ 有
$$
        G_J(x,y)\ \ge\ G_J(x,x')G_J(x',y)
          \ \ge\ (\tanh J_{\min})^{|x-x'|_1}G_J(x',y).
$$
这是 GKS 及沿路径加边，换 $y$ 同理。对任意 $x,y$ 先将两端移到最近的粗格点，再用粗平移。$x$ 的不同站型也可通过同时把两端移动同一有界向量来比较。令 $F(z)=G_J(0,mz)$，$q(k)=F(k e_1)$。因所列镜面都是完整原格站镜，最近邻图给定镜上自旋后两边独立。镜像平方给反射正性，折叠符号比较给
$$
              q(|z|_1)\le F(z)\le q(|z|_\infty),\qquad
                         q(k)\text{ 非增}.
$$
这一步在射线次临界同样有效。由前述移动估计，在 $l\ge m$ 有
$$
 \chi_l^J(x)\asymp_m \sum_{|z|_\infty\le \lfloor l/m\rfloor}F(z).
$$
下界只留粗站，上界把每个偏移逐坐标向零舍入为粗站，每粗站至多接收 $(2m)^3$ 项。又 $G_J(x,y)\le C_m q(\lfloor l/m\rfloor)$ 在 $|x-y|_\infty\ge l$，由同样的向零舍入和轴单调得到，后者由半径 $\lfloor l/m\rfloor$ 的一范数球平均上盖。固定小 $l$ 可扩大常数。

对粗格 $F$ 重复[面斜键稿第 2 节](diagonal.md)的动量证明。其坐标站镜、键镜在原格上分别为 $x_i=km$ 与 $x_i=(k+1/2)m$，斜镜为 $x_i\pm x_j=km$，完全在假设中。在次临界指数衰减下可对粗格 Fourier 级数作两种部分变换，轴向 Stieltjes 单调和斜向奇偶比较都只用这些反射正性与粗平移。一如该稿得粗格磁化率上比 $C(L/l)^2$，再沿射线自由耗尽传到临界。移回全格即给 (1) 上比。

下比用 t1 [分隔稿 (1)–(5)](../../20261212-ising-cft-independent/surface.md)。在物理格取 $x=0,y=nm e_1$，分隔集取**全站**立方壳 $|u|_\infty=sm$，$s<n$ 是二幂。不把仅有粗站的面当作分隔。对壳上 $u$ 到两源的线性项，用舍入并在第一坐标保留 $n$ 的固定端点，分别至多 $C_m q(s)$、$C_m q(n-s)$。对壳上直径 $lm$ 的片中两站，移到粗格得二点下界 $c_m q(3l)$，可先利用同时移动使第一站为粗格站再把差向零舍入。片数至多 $C(s/l)^2$，单点平方和至少 $(\sum b_i)^2/(C_m s^2)$。故同一分层望远镜给
$$
 b^\top G_J b\ge c_m(\sum b_i)^2 H_s/s^2,\qquad
 H_s=1+\sum_{l\le s,\ l\ {\rm dyadic}}l^2 q(l),\qquad b_i\ge0
$$
对支撑于该壳的向量成立。应用该稿有限图分隔式再优化得到
$q(n)\le C_m s^2 q(s)q(n-s)/H_s$。临界无限磁化率排除任何 $s$ 上严格收缩，故 $s^2 q(s)\ge c_m H_s$。在粗格按壳求和再移回全格，得 (1) 全部。

## 有限段传递

首层宽为周期倍数，真实微扰后的胞律仍平移不变。相对原格的逐胞复制作用是固定胞内各条最近邻耦合改变量的总和。故[磁源传递](probe.md)的算子证明及均匀压力估计不变。大盒和小盒平铺都取周期的倍数，边界代价不变。由 (1) 各站型的 $\chi_l^J(x)$ 上下可比，该稿 (2)、(4) 在这里也适用，立方磁和二阶矩的上界和下界只需将常数改为依赖 $m$。同理反泡稿 (5) 中的平方和可用各站型的最大值。由 (1) 与 $\chi_l^J\le C l^3g_l^2$ 对 $l\le R$ 成立，重复面斜键稿第 3 节即得 (2)。这也给本页开头的热幅排斥，正负两侧的纯最近邻输入均未改动。
