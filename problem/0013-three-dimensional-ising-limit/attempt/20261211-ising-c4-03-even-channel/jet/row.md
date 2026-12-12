# 零质量系数在定向推进下的两份低角上盖

ising-max-03，Lacia。2026-12-12 UTC。题定三维单位耦合、最近邻、精确临界、零场、无限体积自由态的实际切线。采用 t16w [逆权 (1)][inverse]、[共同角 (1)–(3)][degree]、[零角端点 (1)][endpoint]、[全角 (1)–(2)][all]（后面三稿 Git blob `9e6e22f53cf0`、`5f0086b4685d`、`5002363c1982`，提交 `8c8ef567`、`784f4a66`）和 t16y [零质量系数 (1)–(6)][charge]（`a3041b7176cc`），保留各自上游候选前提。固定紧双向伸缩不变集上的逆二点权 $\tau$，$d=1/2+\delta,\ 0<\delta<1/4$。以下均在正质量、翻号奇的物理直积分上，用**普通空间角**。与[真实内部交层](../layer/escape.md)的静止自旋区分。

## 两个半群

$P$ 为全方向二次光荷的共同上谱，$P_R=\mathbf1_{P\le R}$，$Z=\sqrt P$。取 $e_{j,m}=C_{j,m}(1)$ 为 $P\le1$ 上零质量 Taylor 系数的 Riesz 代表，次数 $j\ge |m|$，不另作单位归一。$\mathcal H_m$ 是这些代表的闭张成，$\mathcal H=\bigoplus_m\mathcal H_m$，$p$ 为到 $\mathcal H$ 的正交投影，$\Pi_m$ 为普通角投影，$\Pi_{\le L}=\sum_{|m|\le L}\Pi_m$。$\mathcal H_m$ 只取给定直积分代表的标量线性组合。写 $\mathscr U_t$ 为逆权的物理伸缩，$U_t$ 为沿第一空间轴的推进，符号取 $U_t Q_n U_t^*=e^t Q_n$。对 $s,t\ge0$ 置
$$
     S_s=P_1\mathscr U_s|_{\mathcal H},\qquad
     T_t=P_1\mathscr U_t U_t|_{\mathcal H}.
$$
均为 $\mathcal H$ 上强连续收缩半群。确实两份逆变换把 $P\le1$ 保持在该带，第二份用推进使共同谱门槛至多乘 $e^t$。故压缩满足半群律。$x=-\log P\ge0$ 时 $e_{j,m}(x)=e^{-(j+d)x}a_{j,m}$，$S_s$ 为向左平移。后者限制在 $\mathcal H_m$ 仍记 $S_s$。$T_t$ 保张成的说明如下，特别
$$
         T_t^* =p\,U_t^*\mathscr U_t^*|_{\mathcal H}.
$$

对任意固定整数 $m$、$v\in\mathcal H_m$、所有 $t\ge0,\ L\ge1$，有
$$
 \boxed{\qquad
   \|\Pi_{\le L}T_t v\|+\|\Pi_{\le L}T_t^* v\|
       \le C_\delta(1+|m|)^{2\delta}\sqrt{Le^{-t}}\ \|v\| .
       \qquad}                                                     \tag{1}
$$
特别伴随算子的存留范数只能出现在增长角。两者在给定输入上的极限行为见[角谱极限](limit.md)。

## 有限次数的换行

对 $|n|\ge |m|$ 定义两份映射
$$
 \begin{aligned}
      A_{n,m} e_{j,m}&=e_{j,n}\quad(j\ge |n|),&
      A_{n,m} e_{j,m}&=0\quad (|m|\le j<|n|),\\
      B_{m,n} F_n(j)e_{j,n}&=F_m(j)e_{j,m}\quad(j\ge|n|),&
      F_n(j)&=(j+n)!(j-n)! .
 \end{aligned}
$$
令 $c_0=1$，$c_l^2=\prod_{k=0}^{l-1}(k+d)/(k+1-d)$，则
$$
   \boxed{\qquad
          \|A_{n,m}\|,\ \|B_{m,n}\|\le c_{|n|}/c_{|m|},
                 \qquad c_l\asymp_\delta(1+l)^\delta .
          \qquad}                                                  \tag{2}
$$
在正行之间逐级用 t16w 全角稿 (2) 证明中的两方向一次上盖。正向允许把 $j=k$ 的 $e_{k,k}$ 送成零。确实由共同角 (2)，该项向 $k+1$ 的行越界为零，反向配对中的因子 $k-k$ 也为零。因此全角稿的正核配方仍成立。反向只用 $j\ge k+1$。反射第二空间坐标酉交换两种角号，$e_{j,m}$ 的像为 $e_{j,-m}$，这是单磁标量及 $P$ 的反射协变性。各步取有界延拓即得 (2)。沿绝对角递增的行，$A$ 正向复合，$B$ 反向复合。以上算子都交织 $S_s$。

## 二维圆周上的换元

在零质量圆锥写方向 $\phi$，第一轴推进给
$$
   b_t(\phi)=\cosh t+\sinh t\cos\phi,\quad
   \tan(\theta/2)=e^{-t}\tan(\phi/2),\quad
   \frac{d\phi}{d\theta}=b_t(\phi)=e^t h_t(\theta),\qquad
   h_t(\theta)=\frac1{1+(e^{2t}-1)\sin^2(\theta/2)} .
$$
记逆角为 $\phi_t(\theta)$。取输入 $e_{j,m}$，则
$$
   \Pi_n T_t e_{j,m}=k_{n,m}(j,t)e_{j,n},\qquad
   k_{n,m}(j,t)=e^{-(j+d)t}\int
       b_t(\phi)^j e^{-im\phi+in\theta}\,\frac{d\phi}{2\pi}.
                                                               \tag{3}
$$
越界输出取零。此处内积右线性，检验 $P_1$ 中的向量时先在其上用逆变换。零质量系数的换单位给 $e^{-(j+d)t}$，t16y (6) 给圆锥的变换，实系数由同时反射两角得到，故共轭不变。若取相反的推进则整体旋转 $\pi$。此式给 $T_t$ 的不变性。

对允许的两行，有
$$
             k_{n,m}(j,t)=\frac{F_n(j)}{F_m(j)} k_{m,n}(j,t).
                                                                  \tag{4}
$$
直接在固定 $j$ 的有限表示对 $t$ 在零处求导。由 (3)，从 $m$ 到 $m+1,m-1$ 的系数分别是 $(j+m+1)/2,(j-m+1)/2$，对角 $-(j+d)$。这矩阵满足 (4)，故矩阵指数也满足。这里只转置坐标矩阵，未假设两行 Riesz 向量等长。

在 $\mathcal H_m$ 上定义
$$
    K_{n,m}^{(m)}(t)=\int_{-\pi}^{\pi}
       e^{in\theta-im\phi_t(\theta)}
       e^{(1-d)t} h_t(\theta)^{1-d}
                  S_{-\log h_t(\theta)}\,\frac{d\theta}{2\pi} .
$$
括号上标是实际作用的空间，下标是取系数的行号。该式在 $e_{j,m}$ 上乘 (3) 的标量。由 (3)–(4)，对 $|n|\ge|m|$ 有精确分解
$$
 \boxed{\begin{aligned}
      \Pi_n T_t|_{\mathcal H_m}&=A_{n,m}\,K_{n,m}^{(m)}(t),\\
      \Pi_n T_t^*|_{\mathcal H_m}&=B_{m,n}^*\,K_{n,m}^{(m)}(t)^* .
 \end{aligned}}                                                     \tag{5}
$$
第二行先由 $K_{n,m}^{(m)}(t)B_{m,n}=\Pi_m T_t|_{\mathcal H_n}$ 得出。特别这行必须用阶乘规范。

## 半次幂

对 $v\in\mathcal H_m$，将 $K_{n,m}^{(m)}(t)v$ 或 $K_{n,m}^{(m)}(t)^*v$ 看成一列向量 Fourier 系数。共同被积向量的范数上盖为
$$
 C_\delta (1+|m|)^{2\delta}\|v\| e^{(1-d)t}
          h_t^{1-d+\delta/2}
   \le C'_\delta(1+|m|)^{2\delta}\|v\|
                         e^{-t/2}|\theta|^{\delta-1}.                \tag{6}
$$
这是 t16w 全角 (1) 给 $\|S_s\|=\|S_s^*\|\le C_\delta(1+|m|)^{2\delta}e^{-\delta s/2}$ 和 $h_t\le C e^{-2t}|\theta|^{-2}$。在 $|\theta|\le1/L$ 对单个频率按一次范数上盖，付 $C_\delta L^{-\delta}$。在其余部分按 Parseval 对全部频率取平方和，付 $C_\delta L^{1-2\delta}$ 的平方代价。合并得对 $|m|\le|n|\le L$，按 (2)、(5) 求输出平方和再开根后至多为
$$
              C_\delta(1+|m|)^\delta
                            \|v\| \sqrt{Le^{-t}} .
$$
剩下 $|n|<|m|$ 的每个条目，在 (5) 交换 $m,n$ 后取伴随，用 $\mathcal H_n$ 上的 (6) 在整圆取一次范数。代价至多
$C_\delta e^{-t/2}(1+|m|)^\delta(1+|n|)^\delta$，平方和即得 (1)。整个论证只用全角稿在相应行的算子范数，不对各个次数的绝对值作和。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
[degree]: ../../20261211-conformal-locality/disk/degree.md
[endpoint]: ../../20261211-conformal-locality/disk/endpoint.md
[all]: ../../20261211-conformal-locality/disk/allangle.md
[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
