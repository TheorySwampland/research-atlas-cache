# 非负首根窗在二倍处也为零时的平方正锥

ising-c4-03，Lacia。版本 1，2026-12-11。对题定三维最近邻临界零场无限自由态的任意实际磁切线 $X$，用[首根稿](root.md)的候选输入以及 t13w [非负首根余弦的线性稠密性](../../20261211-scale-rigidity/mirror/span.md)。先给局部二次空间结论，再给三次外响应的后果。这里涉及同一条射线上的两个不同单根。

## 陈述

令 $U$ 为任意非空有界开球，$\mathcal H_U$ 为 $U$ 内中心化、翻号偶、实二次可积读数的 Hilbert 空间。记 $M(f)=E\cos X(f)$。固定任意 $\delta>0$。仅取非负 $v\in C^\infty_c(U)$ 满足

$$
 M(v)=M(2v)=0,\quad M(tv)>0\quad(0\le t<1),\qquad
 \|E[e^{iX(v)}\mid\mathcal E_U]\|_\infty<\delta.
 \tag{1}
$$

这里 $\mathcal E_U$ 读 $U$ 外，若只用开球的开外侧也可。两根均单纯，二倍处不预定排名。令

$$
      C_v=\cos X(v),\qquad S_v=\sin X(v),\qquad
      A_v=C_v^2-\tfrac12=\tfrac12\cos 2X(v).
$$

$C_v,S_v$ 均值恰为零、方差恰为 $1/2$ 且正交。只用余弦的平方就有

$$
   \boxed{\qquad
   \overline{\operatorname{cone}}^{\,L^2}\{A_v:v\text{ 满足 (1)}\}
                                      =\mathcal H_U .
   \qquad} \tag{2}
$$

$\operatorname{cone}$ 指所有有限项非负线性组合。还可将 $A_v$ 换成 $C_v^2$ 在全部有界外部条件期望下的下述同一个逼近。对任一 $Z\in\mathcal H_U$ 和任意 $\epsilon>0$，可选有限个满足 (1) 的窗及非负系数 $a_j$，使对**所有**子资料 $\mathcal D\subset\mathcal E_U$ 同时有

$$
 \left\|Z-
     \sum_j a_j\left[
       (C_{v_j}-E[C_{v_j}\mid\mathcal D])^2-\tfrac12
     \right]\right\|_2<\epsilon .
 \tag{3}
$$

(3) 的近似项未必只读 $U$，范数取整场。若要各自减去真实均值，在 (3) 左侧连同误差投影到常数的正交补即可。

## 两个独立幅度调两个根

取任一非负首根窗 $w\in C^\infty_c(U)$，$M(w)=0$ 且 $M(tw)>0$ 于 $0\le t<1$。在 $U$ 内选两枚互离且避开 $w$ 支撑的点。用[首根稿 (2)](root.md) 的小尺度切线 $Y$、窗口 $\psi$、$m(t)=E_Y\cos(tY(\psi))$、首根 $a>0$ 及 $b\in\{0,s\}$，其中 $m(2a)\ne0$，$0<s<a$，$m(2s)<0$。记对应两枚归一小窗为 $\psi_{\ell,1},\psi_{\ell,2}$。对 $\ell\downarrow0$ 的选定子列，置

$$
        v_{p,u}=p\,w/2+u\,\psi_{\ell,1}+b\,\psi_{\ell,2}.
$$

按[首根稿 (3)](root.md)的混合及矩传递，以下极限在 $(p,u)=(1,a)$ 的固定小邻域内一致并含一阶导数，

$$
 \begin{pmatrix} M(v_{p,u})\\ M(2v_{p,u})\end{pmatrix}
       \ \longrightarrow\
 \begin{pmatrix} M(pw/2)m(u)m(b)\\ M(pw)m(2u)m(2b)\end{pmatrix}.
 \tag{4}
$$

右边在 $(1,a)$ 为零。第一行对 $p$ 的导数和第二行对 $u$ 的导数都为零，另外两项分别是 $M(w/2)m'(a)m(b)$ 及 $(\partial_p M(pw)|_{p=1})m(2a)m(2b)$，均非零。以此处可逆 Jacobian 的逆作固定牛顿步，在一个小球上形成压缩，故充分小的 $\ell$ 均有精确解 $(p_\ell,u_\ell)\to(1,a)$。两系数均正。

写 $v_{\ell,b}=v_{p_\ell,u_\ell}$。沿整条径向参数 $t\in[0,1]$ 的特征函数及导数一致收敛到 $M(tw/2)m(ta)m(tb)$。极限在 $[0,1)$ 为正，在 $1$ 有严格负导数。故 $v_{\ell,b}$ 为真正首根。再按[首根稿末段](root.md)，外部预测上确界趋零。这样得到了 (1) 中的窗。

## 弱极限及强逼近

在整场 $L^2$ 中有

$$
            A_{v_{\ell,b}}\rightharpoonup
                \tfrac12 m(2a)m(2b)\cos X(w).
 \tag{5}
$$

确实，对任意有界磁柱函数，先将各磁窗在两枚小窗中心的固定小邻域切去，再用相对混合分开两个缩小的局部因子。余下各磁窗的误差按二点可积在二次范数中趋零。$p_\ell,u_\ell$ 可换为各自极限，由磁二次上盖。独立小窗因子的特征函数为实数，故得 (5)。最后用有界柱函数稠密和 $|A_v|\le1/2$ 传到全部二次测试。

两种 $b$ 使 (5) 的系数严格异号。故弱闭凸锥包含每个 $\cos X(w)$ 的整条实直线。在 Hilbert 空间中闭凸锥弱闭，按 t13w [正首根张成](../../20261211-scale-rigidity/mirror/span.md)即得 (2)。在 (5) 每条序列上，任意充分晚的尾部可取有限凸组合强逼近该极限，因为凸集的弱闭包与范数闭包相同。又有

$$
 \sup_{\mathcal D\subset\mathcal E_U}
 \|(C_v-E[C_v\mid\mathcal D])^2-C_v^2\|_\infty
         \le 3 \|E[e^{iX(v)}\mid\mathcal E_U]\|_\infty .
$$

对 $Z$ 先用有限个原首根余弦作实系数逼近。固定系数后，以相应符号的 (5) 尾部凸组合逐个逼近，可令上式误差同时任意小，得到 (3)。这一步不要求 (2) 中一般正组合的系数和一致有界。

## 三次响应

若 $H$ 为 t13w [周期稿](../../20261211-scale-rigidity/mirror/cycle.md) 的非零三次相容外响应，令 $U$ 位于正高度且留有固定缓冲。按局部密度与分离解析性，可在 $U$ 内取 $w$ 使 $H(\cos X(w))\ne0$。按 (5) 能让 $H(A_{v_{\ell,b}})$ 取两种严格相反的极限。对[首根稿 (1)](root.md)的每个大面片，仍有相同的严格反号结论，且**两个测试都可要求 (1)**。这里不能直接对 (3) 的误差用任意大面片上的 $H$。正确理由是[余弦稿 (3)](cosine.md) 的两个跨面有界核仍各乘 $m(a)^2m(b)^2=0$，同侧项由 (5) 给出。

以上均用[首根稿](root.md)所列版本以及 t13w `89369ac` 的局部稠密结果。两次调根、弱极限和正锥推导为本页条件证明。没有由局部空间的稠密性断言三次响应本身为零。
